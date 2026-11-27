# -*- coding: utf-8 -*-
"""
WW2 GRAND STRATEGY — single-file Bale bot
Python 3.10+
Install: pip install requests
Run: python bot.py

This is a persistent, turn-based strategy-game foundation for Bale.
All military outcomes are abstract game calculations; no real-world
weapon construction or operational instructions are represented.
"""

# ============================================================
# 1) BOT TOKEN — paste your Bale bot token between the quotes
# ============================================================
BOT_TOKEN = "152004939:-yVJrAHZWHVeopSTZUUltAAIkdjE3f7qNm8"

# ============================================================
# 2) GAME CONFIGURATION
# ============================================================
import json
import math
import random
import sqlite3
import time
import traceback
import threading
from datetime import datetime, timezone
from typing import Any, Dict, Optional, List, Tuple

import requests

BALE_API = f"https://tapi.bale.ai/bot{BOT_TOKEN}"
DB_FILE = "ww2_game.sqlite3"

TURN_SECONDS = 30 * 60
GAME_DAYS_PER_TURN = 3
START_YEAR = 1939
START_MONTH = 9
START_DAY = 1

NEWS_CHANNEL = "@WORLDWAR21250"
SUPPORT_CHANNELS = ("@Hitlerss1", "@WORLDWAR21250")

# Put the numeric Telegram/Bale user IDs of the two administrators here.
ADMIN_IDS = {111111111, 222222222}

# Set True only if you have verified getChatMember works for your bot.
REQUIRE_CHANNEL_MEMBERSHIP = False

MAX_MESSAGE = 3900
POLL_TIMEOUT = 25

COUNTRIES = {
    "germany":  {"name": "آلمان", "flag": "🇩🇪", "capital": "برلین", "population": 80000000,
                 "money": 9000, "food": 900, "water": 900, "steel": 700, "oil": 350,
                 "coal": 800, "manpower": 700, "equipment": 500, "industry": 75,
                 "agriculture": 60, "infrastructure": 65, "health": 55, "education": 55,
                 "security": 55, "government": "دیکتاتوری نظامی", "tax": 20},
    "britain":  {"name": "بریتانیا", "flag": "🇬🇧", "capital": "لندن", "population": 47000000,
                 "money": 11000, "food": 850, "water": 1000, "steel": 650, "oil": 500,
                 "coal": 900, "manpower": 600, "equipment": 650, "industry": 78,
                 "agriculture": 55, "infrastructure": 78, "health": 70, "education": 72,
                 "security": 65, "government": "دموکراسی پارلمانی", "tax": 20},
    "usa":      {"name": "آمریکا", "flag": "🇺🇸", "capital": "واشنگتن", "population": 130000000,
                 "money": 16000, "food": 1500, "water": 1500, "steel": 1200, "oil": 1300,
                 "coal": 1200, "manpower": 1000, "equipment": 900, "industry": 95,
                 "agriculture": 95, "infrastructure": 85, "health": 75, "education": 75,
                 "security": 65, "government": "جمهوری ریاستی", "tax": 18},
    "ussr":     {"name": "شوروی", "flag": "🇷🇺", "capital": "مسکو", "population": 170000000,
                 "money": 8000, "food": 1300, "water": 1400, "steel": 1000, "oil": 700,
                 "coal": 1200, "manpower": 1400, "equipment": 700, "industry": 80,
                 "agriculture": 75, "infrastructure": 55, "health": 50, "education": 65,
                 "security": 60, "government": "تک‌حزبی", "tax": 22},
    "france":   {"name": "فرانسه", "flag": "🇫🇷", "capital": "پاریس", "population": 41000000,
                 "money": 8000, "food": 800, "water": 850, "steel": 550, "oil": 250,
                 "coal": 600, "manpower": 500, "equipment": 550, "industry": 65,
                 "agriculture": 75, "infrastructure": 70, "health": 70, "education": 68,
                 "security": 60, "government": "جمهوری پارلمانی", "tax": 20},
    "japan":    {"name": "ژاپن", "flag": "🇯🇵", "capital": "توکیو", "population": 71000000,
                 "money": 8500, "food": 800, "water": 950, "steel": 600, "oil": 180,
                 "coal": 700, "manpower": 650, "equipment": 600, "industry": 72,
                 "agriculture": 65, "infrastructure": 72, "health": 65, "education": 68,
                 "security": 60, "government": "پادشاهی", "tax": 20},
    "italy":    {"name": "ایتالیا", "flag": "🇮🇹", "capital": "رم", "population": 44000000,
                 "money": 6500, "food": 650, "water": 750, "steel": 400, "oil": 180,
                 "coal": 400, "manpower": 500, "equipment": 420, "industry": 58,
                 "agriculture": 65, "infrastructure": 58, "health": 60, "education": 58,
                 "security": 55, "government": "تک‌حزبی", "tax": 21},
    "china":    {"name": "چین", "flag": "🇨🇳", "capital": "چونگ‌کینگ", "population": 500000000,
                 "money": 4000, "food": 1600, "water": 1700, "steel": 250, "oil": 120,
                 "coal": 500, "manpower": 1800, "equipment": 250, "industry": 35,
                 "agriculture": 80, "infrastructure": 30, "health": 35, "education": 30,
                 "security": 35, "government": "جمهوری", "tax": 18},
    "poland":   {"name": "لهستان", "flag": "🇵🇱", "capital": "ورشو", "population": 35000000,
                 "money": 3500, "food": 600, "water": 650, "steel": 250, "oil": 100,
                 "coal": 500, "manpower": 400, "equipment": 300, "industry": 42,
                 "agriculture": 65, "infrastructure": 48, "health": 55, "education": 50,
                 "security": 45, "government": "جمهوری", "tax": 18},
    "canada":   {"name": "کانادا", "flag": "🇨🇦", "capital": "اتاوا", "population": 11000000,
                 "money": 7000, "food": 700, "water": 900, "steel": 450, "oil": 450,
                 "coal": 400, "manpower": 300, "equipment": 400, "industry": 62,
                 "agriculture": 70, "infrastructure": 65, "health": 72, "education": 70,
                 "security": 65, "government": "دموکراسی پارلمانی", "tax": 17},
    "australia":{"name": "استرالیا", "flag": "🇦🇺", "capital": "کانبرا", "population": 7000000,
                 "money": 6000, "food": 750, "water": 650, "steel": 300, "oil": 180,
                 "coal": 500, "manpower": 250, "equipment": 300, "industry": 50,
                 "agriculture": 75, "infrastructure": 55, "health": 68, "education": 65,
                 "security": 60, "government": "دموکراسی پارلمانی", "tax": 17},
    "brazil":   {"name": "برزیل", "flag": "🇧🇷", "capital": "ریو دو ژانیرو", "population": 41000000,
                 "money": 5000, "food": 1000, "water": 1100, "steel": 250, "oil": 200,
                 "coal": 250, "manpower": 450, "equipment": 250, "industry": 40,
                 "agriculture": 85, "infrastructure": 38, "health": 48, "education": 42,
                 "security": 45, "government": "جمهوری", "tax": 15},
}

RESOURCES = ("money", "food", "water", "steel", "oil", "coal", "manpower", "equipment")
RESOURCE_NAMES = {
    "money": "پول", "food": "غذا", "water": "آب", "steel": "فولاد",
    "oil": "نفت", "coal": "زغال‌سنگ", "manpower": "نیروی انسانی",
    "equipment": "تجهیزات"
}

# Abstract game projects. Their effects feed into the shared country model.
PROJECTS = {
    "factory": {"name": "کارخانه عمومی", "cost": {"money": 700, "steel": 45, "coal": 30},
                "turns": 5, "effects": {"industry": 4}},
    "farm": {"name": "توسعه کشاورزی", "cost": {"money": 450, "steel": 10},
             "turns": 4, "effects": {"agriculture": 5}},
    "hospital": {"name": "بیمارستان", "cost": {"money": 550, "steel": 25},
                 "turns": 5, "effects": {"health": 6}},
    "school": {"name": "مرکز آموزشی", "cost": {"money": 500, "steel": 20},
               "turns": 5, "effects": {"education": 5}},
    "rail": {"name": "زیرساخت حمل‌ونقل", "cost": {"money": 600, "steel": 35},
             "turns": 5, "effects": {"infrastructure": 6}},
    "waterworks": {"name": "سامانه آبرسانی", "cost": {"money": 500, "steel": 25},
                   "turns": 4, "effects": {"health": 2, "infrastructure": 3}},
    "welfare": {"name": "برنامه رفاه عمومی", "cost": {"money": 650},
                "turns": 3, "effects": {"welfare": 5}},
}

RESEARCH = {
    "industry": {"name": "بهره‌وری صنعتی", "cost": {"money": 500, "steel": 20}, "turns": 8},
    "agriculture": {"name": "کشاورزی پیشرفته", "cost": {"money": 400}, "turns": 7},
    "logistics": {"name": "مدیریت لجستیک", "cost": {"money": 550, "equipment": 15}, "turns": 8},
    "medicine": {"name": "پیشرفت پزشکی", "cost": {"money": 500}, "turns": 8},
    "communications": {"name": "ارتباطات", "cost": {"money": 600, "steel": 15}, "turns": 9},
    "atomic_program": {"name": "پژوهش اتمی (انتزاعی)", "cost": {"money": 1800, "steel": 80}, "turns": 20,
                       "unlock_turn": 359, "countries": ("germany", "usa", "britain", "ussr", "france",
                                                        "japan", "canada")},
}

ABSTRACT_UNITS = {
    "infantry": {"name": "یگان زمینی", "cost": {"money": 120, "equipment": 12, "food": 8},
                 "turns": 2, "power": 10, "upkeep": {"food": 2, "money": 2}},
    "armor": {"name": "یگان زرهی", "cost": {"money": 260, "steel": 15, "oil": 12, "equipment": 20},
              "turns": 4, "power": 24, "upkeep": {"oil": 4, "money": 4}},
    "air": {"name": "یگان هوایی", "cost": {"money": 300, "steel": 10, "oil": 15, "equipment": 18},
            "turns": 4, "power": 22, "upkeep": {"oil": 5, "money": 4}},
    "naval": {"name": "یگان دریایی", "cost": {"money": 420, "steel": 30, "oil": 18, "equipment": 25},
              "turns": 6, "power": 28, "upkeep": {"oil": 6, "money": 5}},
}

GOVERNMENTS = {
    "دموکراسی پارلمانی": {"liberty": 8, "stability": 4, "admin": 1.0},
    "جمهوری ریاستی": {"liberty": 5, "stability": 5, "admin": 1.02},
    "جمهوری": {"liberty": 4, "stability": 3, "admin": 0.98},
    "پادشاهی": {"liberty": 1, "stability": 4, "admin": 1.0},
    "دیکتاتوری نظامی": {"liberty": -8, "stability": 7, "admin": 1.08},
    "تک‌حزبی": {"liberty": -6, "stability": 5, "admin": 1.05},
    "حکومت دینی": {"liberty": -2, "stability": 3, "admin": 0.98},
}

# ============================================================
# 3) BALE API
# ============================================================
session = requests.Session()
session.headers.update({"User-Agent": "WW2-Bale-Strategy/1.0"})
api_lock = threading.Lock()

def api(method: str, payload: Optional[dict] = None, timeout: int = 40) -> dict:
    if not BOT_TOKEN or BOT_TOKEN.startswith("PASTE_"):
        raise RuntimeError("توکن بله را در ابتدای فایل وارد کن.")
    url = f"{BALE_API}/{method}"
    with api_lock:
        response = session.post(url, json=payload or {}, timeout=timeout)
    response.raise_for_status()
    data = response.json()
    if not data.get("ok", False):
        raise RuntimeError(f"Bale API error: {data}")
    return data

def send_message(chat_id: int, text: str, keyboard: Optional[dict] = None,
                 reply_to: Optional[int] = None) -> None:
    text = str(text)
    chunks = [text[i:i + MAX_MESSAGE] for i in range(0, len(text), MAX_MESSAGE)] or [""]
    for index, chunk in enumerate(chunks):
        payload = {"chat_id": chat_id, "text": chunk}
        if keyboard and index == 0:
            payload["reply_markup"] = keyboard
        if reply_to and index == 0:
            payload["reply_to_message_id"] = reply_to
        api("sendMessage", payload)

def reply_keyboard(rows: List[List[str]]) -> dict:
    return {"keyboard": [[{"text": item} for item in row] for row in rows],
            "resize_keyboard": True, "one_time_keyboard": False}

MAIN_KEYBOARD = reply_keyboard([
    ["💰 اقتصاد", "⚔️ ارتش", "🔬 تحقیقات"],
    ["🏗️ پروژه‌ها", "🤝 دیپلماسی", "📦 تجارت"],
    ["🎯 جنگ", "🕵️ جاسوسی", "💵 مالیات"],
    ["🏛️ امور کشور", "📊 آمار کامل", "👁️ نظارت"],
    ["📰 اخبار", "❓ راهنما", "🏠 منوی اصلی"],
])

def send_news(text: str) -> None:
    try:
        api("sendMessage", {"chat_id": NEWS_CHANNEL, "text": text[:MAX_MESSAGE]})
    except Exception as exc:
        print("NEWS ERROR:", exc)

# ============================================================
# 4) DATABASE
# ============================================================
db_lock = threading.RLock()

def connect_db():
    conn = sqlite3.connect(DB_FILE, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn

def init_db():
    with connect_db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS meta (
            key TEXT PRIMARY KEY, value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS players (
            user_id INTEGER PRIMARY KEY, username TEXT, first_name TEXT,
            country_id TEXT UNIQUE, joined_at INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS countries (
            id TEXT PRIMARY KEY, name TEXT NOT NULL, flag TEXT NOT NULL,
            capital TEXT NOT NULL, population INTEGER NOT NULL,
            money REAL NOT NULL, food REAL NOT NULL, water REAL NOT NULL,
            steel REAL NOT NULL, oil REAL NOT NULL, coal REAL NOT NULL,
            manpower REAL NOT NULL, equipment REAL NOT NULL,
            industry REAL NOT NULL, agriculture REAL NOT NULL,
            infrastructure REAL NOT NULL, health REAL NOT NULL,
            education REAL NOT NULL, security REAL NOT NULL,
            satisfaction REAL NOT NULL, tax REAL NOT NULL,
            government TEXT NOT NULL, welfare REAL NOT NULL DEFAULT 50,
            surveillance REAL NOT NULL DEFAULT 30,
            corruption REAL NOT NULL DEFAULT 20,
            unemployment REAL NOT NULL DEFAULT 8,
            war_exhaustion REAL NOT NULL DEFAULT 0,
            stability REAL NOT NULL DEFAULT 60,
            prestige REAL NOT NULL DEFAULT 50,
            occupied_cost REAL NOT NULL DEFAULT 0,
            at_war INTEGER NOT NULL DEFAULT 0,
            last_attention_turn INTEGER NOT NULL DEFAULT 0,
            vip INTEGER NOT NULL DEFAULT 0,
            created_at INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS units (
            country_id TEXT NOT NULL, unit_type TEXT NOT NULL,
            amount INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY(country_id, unit_type)
        );
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT, country_id TEXT NOT NULL,
            project_key TEXT NOT NULL, remaining INTEGER NOT NULL,
            total INTEGER NOT NULL, created_turn INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS research (
            country_id TEXT NOT NULL, research_key TEXT NOT NULL,
            progress INTEGER NOT NULL DEFAULT 0, completed INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY(country_id, research_key)
        );
        CREATE TABLE IF NOT EXISTS queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT, country_id TEXT NOT NULL,
            kind TEXT NOT NULL, item_key TEXT NOT NULL, amount INTEGER NOT NULL,
            remaining INTEGER NOT NULL, payload TEXT NOT NULL DEFAULT '{}',
            created_turn INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'active'
        );
        CREATE TABLE IF NOT EXISTS offers (
            id INTEGER PRIMARY KEY AUTOINCREMENT, sender TEXT NOT NULL,
            receiver TEXT NOT NULL, kind TEXT NOT NULL, payload TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending', created_turn INTEGER NOT NULL,
            expires_turn INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS wars (
            id INTEGER PRIMARY KEY AUTOINCREMENT, attacker TEXT NOT NULL,
            defender TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'active',
            front_progress REAL NOT NULL DEFAULT 0,
            created_turn INTEGER NOT NULL, last_battle_turn INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS agreements (
            id INTEGER PRIMARY KEY AUTOINCREMENT, country_a TEXT NOT NULL,
            country_b TEXT NOT NULL, kind TEXT NOT NULL,
            created_turn INTEGER NOT NULL, expires_turn INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'active'
        );
        CREATE TABLE IF NOT EXISTS spy_missions (
            id INTEGER PRIMARY KEY AUTOINCREMENT, sender TEXT NOT NULL,
            target TEXT NOT NULL, mission TEXT NOT NULL, remaining INTEGER NOT NULL,
            created_turn INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'active'
        );
        CREATE TABLE IF NOT EXISTS protests (
            id INTEGER PRIMARY KEY AUTOINCREMENT, country_id TEXT NOT NULL,
            status TEXT NOT NULL, intensity REAL NOT NULL,
            created_turn INTEGER NOT NULL, speech_done INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT, event_key TEXT UNIQUE NOT NULL,
            turn_no INTEGER NOT NULL, description TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT, turn_no INTEGER NOT NULL,
            text TEXT NOT NULL, created_at INTEGER NOT NULL
        );
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT, country_id TEXT,
            turn_no INTEGER NOT NULL, category TEXT NOT NULL, text TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS processed_updates (
            update_id INTEGER PRIMARY KEY
        );
        """)
        defaults = {
            "turn_no": "0", "last_turn_at": str(int(time.time())),
            "game_started_at": str(int(time.time())), "offset": "0"
        }
        for k, v in defaults.items():
            c.execute("INSERT OR IGNORE INTO meta(key,value) VALUES(?,?)", (k, v))
        count = c.execute("SELECT COUNT(*) FROM countries").fetchone()[0]
        if count == 0:
            now = int(time.time())
            for cid, data in COUNTRIES.items():
                satisfaction = max(35, min(85, 48 + data["health"] * .15 +
                                           data["education"] * .10 +
                                           data["infrastructure"] * .08 -
                                           data["tax"] * .35))
                fields = ["id", "name", "flag", "capital", "population"] + list(RESOURCES)
                values = [cid, data["name"], data["flag"], data["capital"], data["population"]]
                values += [data[k] for k in RESOURCES]
                extra = [data["industry"], data["agriculture"], data["infrastructure"],
                         data["health"], data["education"], data["security"],
                         satisfaction, data["tax"], data["government"], 50, 30, 20, 8,
                         0, 60, 50, 0, 0, 0, 0, now]
                c.execute("""INSERT INTO countries
                    (id,name,flag,capital,population,money,food,water,steel,oil,coal,
                     manpower,equipment,industry,agriculture,infrastructure,health,
                     education,security,satisfaction,tax,government,welfare,surveillance,
                     corruption,unemployment,war_exhaustion,stability,prestige,
                     occupied_cost,at_war,last_attention_turn,vip,created_at)
                     VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                     values + extra)
                for unit_type in ABSTRACT_UNITS:
                    c.execute("INSERT INTO units(country_id,unit_type,amount) VALUES(?,?,?)",
                              (cid, unit_type, 0))
        c.commit()

def get_meta(key: str, default: str = "0") -> str:
    with connect_db() as c:
        row = c.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
        return row["value"] if row else default

def set_meta(key: str, value: Any):
    with connect_db() as c:
        c.execute("INSERT INTO meta(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                  (key, str(value)))
        c.commit()

def current_turn() -> int:
    return int(get_meta("turn_no", "0"))

def country_row(country_id: str):
    with connect_db() as c:
        return c.execute("SELECT * FROM countries WHERE id=?", (country_id,)).fetchone()

def player_row(user_id: int):
    with connect_db() as c:
        return c.execute("SELECT * FROM players WHERE user_id=?", (user_id,)).fetchone()

def country_owner(country_id: str):
    with connect_db() as c:
        return c.execute("SELECT * FROM players WHERE country_id=?", (country_id,)).fetchone()

def log_event(country_id: Optional[str], category: str, text: str):
    with connect_db() as c:
        c.execute("INSERT INTO logs(country_id,turn_no,category,text) VALUES(?,?,?,?)",
                  (country_id, current_turn(), category, text))
        c.commit()

def add_news(text: str):
    with connect_db() as c:
        c.execute("INSERT INTO news(turn_no,text,created_at) VALUES(?,?,?)",
                  (current_turn(), text, int(time.time())))
        c.commit()
    send_news(text)

# ============================================================
# 5) CORE MODEL — shared effects, no isolated static indicators
# ============================================================
def clamp(value: float, low: float = 0, high: float = 100) -> float:
    return max(low, min(high, value))

def vip_factor(country) -> float:
    return 0.5 if country["vip"] else 1.0

def effective_cost(country, cost: dict) -> dict:
    factor = vip_factor(country)
    return {k: max(0, math.ceil(v * factor)) for k, v in cost.items()}

def can_afford(country, cost: dict) -> Tuple[bool, str]:
    for resource, amount in cost.items():
        if float(country[resource]) < amount:
            return False, f"منبع «{RESOURCE_NAMES.get(resource, resource)}» کافی نیست. نیاز: {amount}، موجودی: {country[resource]:.1f}"
    return True, ""

def pay_cost(country_id: str, cost: dict) -> bool:
    row = country_row(country_id)
    if not row:
        return False
    actual = effective_cost(row, cost)
    ok, _ = can_afford(row, actual)
    if not ok:
        return False
    with connect_db() as c:
        for resource, amount in actual.items():
            c.execute(f"UPDATE countries SET {resource}={resource}-? WHERE id=?",
                      (amount, country_id))
        c.commit()
    return True

def adjust_resource(country_id: str, resource: str, amount: float):
    if resource not in RESOURCES:
        return
    with connect_db() as c:
        c.execute(f"UPDATE countries SET {resource}=MAX(0,{resource}+?) WHERE id=?",
                  (amount, country_id))
        c.commit()

def country_model(country_id: str) -> dict:
    row = country_row(country_id)
    if not row:
        return {}
    d = dict(row)
    # Derived variables are recalculated from the underlying state.
    d["food_security"] = clamp((d["food"] / max(1, d["population"] / 1000000 * 12)) * 50, 0, 100)
    d["water_security"] = clamp((d["water"] / max(1, d["population"] / 1000000 * 10)) * 50, 0, 100)
    d["service_index"] = clamp(d["health"] * .35 + d["education"] * .25 +
                               d["infrastructure"] * .25 + d["welfare"] * .15)
    d["economic_index"] = clamp(d["industry"] * .35 + d["agriculture"] * .20 +
                                d["infrastructure"] * .25 + d["education"] * .10 +
                                d["health"] * .10)
    d["social_pressure"] = clamp((100 - d["satisfaction"]) * .48 +
                                 d["unemployment"] * .8 + d["corruption"] * .25 +
                                 d["war_exhaustion"] * .35 + d["surveillance"] * .12 -
                                 d["security"] * .20)
    d["effective_industry"] = max(0, d["industry"] *
                                  (0.55 + d["satisfaction"] / 220) *
                                  (0.65 + d["food_security"] / 250) *
                                  (1 - d["unemployment"] / 250))
    return d

def update_satisfaction(country_id: str, changes: dict):
    row = country_model(country_id)
    if not row:
        return
    # Every component contributes; no single stat dictates public satisfaction.
    food_gap = max(0, 55 - row["food_security"])
    water_gap = max(0, 55 - row["water_security"])
    service_gap = max(0, 55 - row["service_index"])
    economic_gap = max(0, 55 - row["economic_index"])
    pressure = (food_gap * .035 + water_gap * .03 + service_gap * .018 +
                economic_gap * .018 + row["unemployment"] * .012 +
                row["corruption"] * .009 + row["war_exhaustion"] * .014 +
                row["surveillance"] * .006)
    positive = (max(0, row["service_index"] - 60) * .012 +
                max(0, row["economic_index"] - 60) * .012 +
                max(0, row["welfare"] - 50) * .012 +
                max(0, row["security"] - 60) * .006)
    delta = positive - pressure + changes.get("extra", 0)
    # Taxes affect household purchasing power, while tax revenue funds services.
    delta -= max(0, row["tax"] - 15) * .018
    delta += max(0, 15 - row["tax"]) * .008
    delta -= row["occupied_cost"] * .01
    delta -= row["war_exhaustion"] * .006
    delta += changes.get("event", 0)
    new_value = clamp(row["satisfaction"] + delta)
    with connect_db() as c:
        c.execute("UPDATE countries SET satisfaction=?,stability=? WHERE id=?",
                  (new_value, clamp(row["security"] * .45 + new_value * .55), country_id))
        c.commit()

def calculate_economy(country_id: str):
    d = country_model(country_id)
    if not d:
        return
    # Production depends on industrial/agricultural capacity, services, labor,
    # satisfaction, infrastructure and available energy.
    labor_factor = clamp(100 - d["unemployment"], 20, 100) / 100
    satisfaction_factor = .55 + d["satisfaction"] / 220
    infrastructure_factor = .5 + d["infrastructure"] / 200
    energy_factor = clamp(45 + d["coal"] / 30 + d["oil"] / 40, 30, 125) / 100
    industrial = d["effective_industry"] / 100 * labor_factor * infrastructure_factor * energy_factor
    agricultural = d["agriculture"] / 100 * labor_factor * satisfaction_factor
    population_m = d["population"] / 1_000_000

    production = {
        "money": (d["industry"] * .22 + d["education"] * .04) * satisfaction_factor,
        "food": agricultural * (10 + population_m * .08),
        "water": (d["infrastructure"] * .06 + d["health"] * .025) * population_m,
        "steel": industrial * 3.2,
        "oil": max(0, (d["industry"] * .015 + d["infrastructure"] * .008) *
                   (1 if d["oil"] > 0 else .5)),
        "coal": industrial * 2.1,
        "equipment": industrial * 1.35,
    }
    consumption = {
        "food": population_m * .42,
        "water": population_m * .38,
        "money": 8 + d["industry"] * .04 + d["occupied_cost"] + d["war_exhaustion"] * .03,
        "oil": sum((d.get("unit_" + k, 0) * v["upkeep"].get("oil", 0))
                   for k, v in ABSTRACT_UNITS.items()) * .02,
    }
    tax_income = d["population"] / 1_000_000 * d["tax"] * .035
    production["money"] += tax_income
    with connect_db() as c:
        for key, value in production.items():
            c.execute(f"UPDATE countries SET {key}={key}+? WHERE id=?",
                      (max(0, value), country_id))
        for key, value in consumption.items():
            c.execute(f"UPDATE countries SET {key}=MAX(0,{key}-?) WHERE id=?",
                      (max(0, value), country_id))
        # Shortages feed back into unemployment, services and satisfaction.
        food_short = d["food"] < consumption["food"] * 1.2
        water_short = d["water"] < consumption["water"] * 1.2
        if food_short or water_short:
            c.execute("UPDATE countries SET health=MAX(0,health-0.25), unemployment=MIN(60,unemployment+0.15) WHERE id=?",
                      (country_id,))
        else:
            c.execute("UPDATE countries SET health=MIN(100,health+0.04) WHERE id=?",
                      (country_id,))
        # High corruption wastes part of public revenue and project capacity.
        if d["corruption"] > 35:
            c.execute("UPDATE countries SET money=MAX(0,money-?) WHERE id=?",
                      ((d["corruption"] - 35) * .08, country_id))
        c.commit()
    update_satisfaction(country_id, {})
    # Stability, satisfaction and unemployment influence one another.
    d2 = country_model(country_id)
    with connect_db() as c:
        if d2["satisfaction"] < 35:
            c.execute("UPDATE countries SET unemployment=MIN(70,unemployment+0.12), security=MAX(0,security-0.08) WHERE id=?",
                      (country_id,))
        elif d2["satisfaction"] > 70:
            c.execute("UPDATE countries SET unemployment=MAX(1,unemployment-0.08) WHERE id=?",
                      (country_id,))
        c.commit()

def apply_tax(country_id: str, rate: float) -> Tuple[bool, str]:
    if not 0 <= rate <= 60:
        return False, "نرخ مالیات باید عددی بین ۰ تا ۶۰ درصد باشد."
    with connect_db() as c:
        c.execute("UPDATE countries SET tax=? WHERE id=?", (rate, country_id))
        c.commit()
    return True, f"نرخ مالیات روی {rate:g}٪ تنظیم شد. اثر آن در نوبت‌های بعد از مسیر درآمد دولت و فشار خانوار محاسبه می‌شود."

def set_surveillance(country_id: str, value: float) -> Tuple[bool, str]:
    if not 0 <= value <= 100:
        return False, "میزان نظارت باید بین صفر تا صد باشد."
    with connect_db() as c:
        c.execute("UPDATE countries SET surveillance=? WHERE id=?", (value, country_id))
        c.commit()
    return True, "سطح نظارت ثبت شد. نظارت بیشتر در کوتاه‌مدت امنیت اطلاعات را تقویت می‌کند، اما فشار اجتماعی و نارضایتی بلندمدت را بالا می‌برد."

# ============================================================
# 6) REGISTRATION AND COUNTRY OWNERSHIP
# ============================================================
def register_player(user_id: int, username: str, first_name: str, country_id: str):
    with connect_db() as c:
        c.execute("""INSERT INTO players(user_id,username,first_name,country_id,joined_at)
                     VALUES(?,?,?,?,?)""",
                  (user_id, username, first_name, country_id, int(time.time())))
        c.execute("UPDATE countries SET last_attention_turn=? WHERE id=?",
                  (current_turn(), country_id))
        c.commit()

def available_countries() -> List[Tuple[str, str, str]]:
    result = []
    with connect_db() as c:
        for cid, d in COUNTRIES.items():
            owner = c.execute("SELECT user_id FROM players WHERE country_id=?", (cid,)).fetchone()
            if not owner:
                result.append((cid, d["name"], d["flag"]))
    return result

def country_picker_keyboard():
    rows, row = [], []
    for cid, name, flag in available_countries():
        row.append(f"{flag} {name}")
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append(["لغو"])
    return reply_keyboard(rows)

def all_countries_keyboard():
    rows, row = [], []
    for cid, data in COUNTRIES.items():
        row.append(f"{data['flag']} {data['name']}")
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append(["لغو"])
    return reply_keyboard(rows)

def find_country_by_button(text: str) -> Optional[str]:
    text = text.strip()
    for cid, d in COUNTRIES.items():
        if text == f'{d["flag"]} {d["name"]}' or text == d["name"]:
            return cid
    return None

def country_for_user(user_id: int) -> Optional[str]:
    p = player_row(user_id)
    return p["country_id"] if p else None

# ============================================================
# 7) QUEUES: projects, research, unit production and actions
# ============================================================
def enqueue(country_id: str, kind: str, item_key: str, amount: int,
            turns: int, payload: Optional[dict] = None):
    d = country_row(country_id)
    duration = max(1, math.ceil(turns * vip_factor(d)))
    with connect_db() as c:
        c.execute("""INSERT INTO queue(country_id,kind,item_key,amount,remaining,payload,created_turn)
                     VALUES(?,?,?,?,?,?,?)""",
                  (country_id, kind, item_key, amount, duration,
                   json.dumps(payload or {}, ensure_ascii=False), current_turn()))
        c.commit()

def start_project(country_id: str, project_key: str) -> Tuple[bool, str]:
    if project_key not in PROJECTS:
        return False, "این پروژه شناخته‌شده نیست."
    p = PROJECTS[project_key]
    d = country_row(country_id)
    cost = effective_cost(d, p["cost"])
    ok, reason = can_afford(d, cost)
    if not ok:
        return False, reason
    if not pay_cost(country_id, p["cost"]):
        return False, "پرداخت هزینه ناموفق بود."
    enqueue(country_id, "project", project_key, 1, p["turns"])
    return True, f"پروژه «{p['name']}» وارد صف شد."

def start_research(country_id: str, research_key: str) -> Tuple[bool, str]:
    if research_key not in RESEARCH:
        return False, "این فناوری در فهرست نیست."
    r = RESEARCH[research_key]
    turn = current_turn()
    if turn < r.get("unlock_turn", 0):
        return False, f"این پژوهش از نوبت {r['unlock_turn']} باز می‌شود."
    if "countries" in r and country_id not in r["countries"]:
        return False, "این مسیر پژوهشی برای کشور شما تعریف نشده است."
    with connect_db() as c:
        existing = c.execute("SELECT completed FROM research WHERE country_id=? AND research_key=?",
                              (country_id, research_key)).fetchone()
        active = c.execute("SELECT id FROM queue WHERE country_id=? AND kind='research' AND item_key=? AND status='active'",
                           (country_id, research_key)).fetchone()
        if existing and existing["completed"]:
            return False, "این پژوهش قبلاً تکمیل شده است."
        if active:
            return False, "این پژوهش هم‌اکنون در صف است."
    if not pay_cost(country_id, r["cost"]):
        d = country_row(country_id)
        _, reason = can_afford(d, effective_cost(d, r["cost"]))
        return False, reason
    enqueue(country_id, "research", research_key, 1, r["turns"])
    return True, f"پژوهش «{r['name']}» آغاز شد."

def start_unit_production(country_id: str, unit_key: str, amount: int) -> Tuple[bool, str]:
    if unit_key not in ABSTRACT_UNITS:
        return False, "نوع یگان نامعتبر است."
    if not 1 <= amount <= 100:
        return False, "تعداد باید بین ۱ تا ۱۰۰ باشد."
    unit = ABSTRACT_UNITS[unit_key]
    cost = {k: v * amount for k, v in unit["cost"].items()}
    d = country_row(country_id)
    actual = effective_cost(d, cost)
    ok, reason = can_afford(d, actual)
    if not ok:
        return False, reason
    if not pay_cost(country_id, cost):
        return False, "پرداخت منابع ناموفق بود."
    enqueue(country_id, "unit", unit_key, amount, unit["turns"] * amount,
            {"unit_name": unit["name"]})
    return True, f"تولید {amount} واحد «{unit['name']}» وارد صف شد."

def process_queues():
    with connect_db() as c:
        rows = c.execute("SELECT * FROM queue WHERE status='active' AND remaining>0").fetchall()
        for q in rows:
            c.execute("UPDATE queue SET remaining=remaining-1 WHERE id=?", (q["id"],))
        c.commit()
    with connect_db() as c:
        done = c.execute("SELECT * FROM queue WHERE status='active' AND remaining<=0").fetchall()
        for q in done:
            cid, key = q["country_id"], q["item_key"]
            if q["kind"] == "project":
                effects = PROJECTS[key]["effects"]
                for stat, value in effects.items():
                    c.execute(f"UPDATE countries SET {stat}=MIN(100,{stat}+?) WHERE id=?",
                              (value, cid))
                c.execute("UPDATE queue SET status='completed' WHERE id=?", (q["id"],))
                log_event(cid, "پروژه", f"پروژه {PROJECTS[key]['name']} تکمیل شد.")
            elif q["kind"] == "research":
                c.execute("""INSERT INTO research(country_id,research_key,progress,completed)
                             VALUES(?,?,?,1)
                             ON CONFLICT(country_id,research_key)
                             DO UPDATE SET progress=excluded.progress,completed=1""",
                          (cid, key, RESEARCH[key]["turns"]))
                # Research improvements affect the country's actual capabilities.
                effect_map = {
                    "industry": ("industry", 2.5),
                    "agriculture": ("agriculture", 3),
                    "logistics": ("infrastructure", 2),
                    "medicine": ("health", 3),
                    "communications": ("education", 2),
                    "atomic_program": ("prestige", 1),
                }
                if key in effect_map:
                    stat, val = effect_map[key]
                    c.execute(f"UPDATE countries SET {stat}=MIN(100,{stat}+?) WHERE id=?",
                              (val, cid))
                c.execute("UPDATE queue SET status='completed' WHERE id=?", (q["id"],))
                log_event(cid, "تحقیق", f"پژوهش {RESEARCH[key]['name']} تکمیل شد.")
            elif q["kind"] == "unit":
                c.execute("""INSERT INTO units(country_id,unit_type,amount) VALUES(?,?,?)
                             ON CONFLICT(country_id,unit_type)
                             DO UPDATE SET amount=amount+excluded.amount""",
                          (cid, key, q["amount"]))
                c.execute("UPDATE queue SET status='completed' WHERE id=?", (q["id"],))
                log_event(cid, "ارتش", f"{q['amount']} واحد جدید به نیروی {ABSTRACT_UNITS[key]['name']} اضافه شد.")
            elif q["kind"] == "action":
                action_payload = json.loads(q["payload"] or "{}")
                if q["item_key"] == "government_change":
                    new_government = action_payload.get("government")
                    if new_government in GOVERNMENTS:
                        c.execute("UPDATE countries SET government=?, satisfaction=MAX(0,satisfaction-0.8), stability=MAX(0,stability-0.5) WHERE id=?",
                                  (new_government, cid))
                        c.execute("INSERT INTO logs(country_id,turn_no,category,text) VALUES(?,?,?,?)",
                                  (cid, current_turn(), "حکومت", f"ساختار حکومت به {new_government} تغییر کرد."))
                c.execute("UPDATE queue SET status='completed' WHERE id=?", (q["id"],))
        c.commit()

# ============================================================
# 8) INTERNAL AFFAIRS, PROTESTS AND SURVEILLANCE
# ============================================================
def check_protests():
    with connect_db() as c:
        countries = c.execute("SELECT id,satisfaction FROM countries").fetchall()
        for row in countries:
            cid, sat = row["id"], row["satisfaction"]
            active = c.execute("SELECT id FROM protests WHERE country_id=? AND status='active'",
                               (cid,)).fetchone()
            if sat < 15 and not active:
                chance = min(.65, (15 - sat) * .035 + .08)
                if random.random() < chance:
                    intensity = clamp((25 - sat) * 2 + random.uniform(5, 15), 10, 90)
                    c.execute("""INSERT INTO protests(country_id,status,intensity,created_turn)
                                 VALUES(?,'active',?,?)""", (cid, intensity, current_turn()))
                    country = c.execute("SELECT name,flag FROM countries WHERE id=?", (cid,)).fetchone()
                    text = f"📢 اعتراضات در {country['name']} {country['flag']} آغاز شد."
                    c.execute("INSERT INTO news(turn_no,text,created_at) VALUES(?,?,?)",
                              (current_turn(), text, int(time.time())))
                    c.execute("INSERT INTO logs(country_id,turn_no,category,text) VALUES(?,?,?,?)",
                              (cid, current_turn(), "اعتراض", text))
                    # One-time speech/event record for this protest.
                    c.execute("UPDATE protests SET speech_done=1 WHERE country_id=? AND status='active'",
                              (cid,))
                    c.execute("INSERT INTO news(turn_no,text,created_at) VALUES(?,?,?)",
                              (current_turn(), f"🎙️ سخنرانی رسمی دولت {country['name']} درباره اعتراضات منتشر شد.", int(time.time())))
            elif active:
                c.execute("UPDATE protests SET intensity=MIN(100,intensity+1.5) WHERE id=?",
                          (active["id"],))
        c.commit()

def suppress_protest(country_id: str) -> Tuple[bool, str]:
    d = country_row(country_id)
    with connect_db() as c:
        protest = c.execute("SELECT * FROM protests WHERE country_id=? AND status='active'",
                             (country_id,)).fetchone()
        if not protest:
            return False, "در حال حاضر اعتراض فعالی برای مدیریت وجود ندارد."
        cost = {"money": 250}
        if not pay_cost(country_id, cost):
            return False, "بودجه کافی برای اجرای این تصمیم وجود ندارد."
        c.execute("UPDATE protests SET status='suppressed' WHERE id=?", (protest["id"],))
        c.execute("UPDATE countries SET security=MIN(100,security+4), satisfaction=MAX(0,satisfaction-2), corruption=MIN(100,corruption+1.5) WHERE id=?",
                  (country_id,))
        c.commit()
    add_news(f"📢 دولت {d['name']} اعلام کرد اعتراضات را تحت کنترل درآورده است.")
    return True, "اعتراض فعلی متوقف شد؛ اما فشار اجتماعی و هزینه سیاسی آن در شاخص‌های کشور باقی می‌ماند."

def attention_decay():
    turn = current_turn()
    with connect_db() as c:
        rows = c.execute("SELECT id,last_attention_turn FROM countries").fetchall()
        for row in rows:
            if turn - row["last_attention_turn"] >= 4:
                c.execute("UPDATE countries SET satisfaction=MAX(0,satisfaction-0.35),security=MAX(0,security-0.15) WHERE id=?",
                          (row["id"],))
        c.commit()

# ============================================================
# 9) DIPLOMACY, TRADE AND WAR — abstract strategic resolution
# ============================================================
def create_offer(sender: str, receiver: str, kind: str, payload: dict,
                 duration: int = 10) -> int:
    if sender == receiver:
        raise ValueError("نمی‌توانی به کشور خودت درخواست بفرستی.")
    if not country_owner(receiver):
        raise ValueError("کشور مقصد هنوز بازیکن ندارد.")
    with connect_db() as c:
        cur = c.execute("""INSERT INTO offers(sender,receiver,kind,payload,created_turn,expires_turn)
                           VALUES(?,?,?,?,?,?)""",
                        (sender, receiver, kind, json.dumps(payload, ensure_ascii=False),
                         current_turn(), current_turn() + duration))
        c.commit()
        return cur.lastrowid

def pending_offers(country_id: str) -> List[dict]:
    with connect_db() as c:
        rows = c.execute("SELECT * FROM offers WHERE receiver=? AND status='pending' AND expires_turn>=?",
                         (country_id, current_turn())).fetchall()
        return [dict(r) for r in rows]

def answer_offer(offer_id: int, country_id: str, accept: bool) -> Tuple[bool, str]:
    with connect_db() as c:
        offer = c.execute("SELECT * FROM offers WHERE id=? AND receiver=? AND status='pending'",
                          (offer_id, country_id)).fetchone()
        if not offer:
            return False, "درخواست پیدا نشد یا قبلاً پاسخ داده شده است."
        payload = json.loads(offer["payload"])
        if offer["kind"] == "trade" and accept:
            sender = country_row(offer["sender"])
            receiver = country_row(offer["receiver"])
            give_resource, give_amount = payload["give_resource"], float(payload["give_amount"])
            get_resource, get_amount = payload["get_resource"], float(payload["get_amount"])
            if sender[give_resource] < give_amount or receiver[get_resource] < get_amount:
                return False, "موجودی فعلی یکی از دو کشور برای اجرای معامله کافی نیست."
            c.execute(f"UPDATE countries SET {give_resource}={give_resource}-? WHERE id=?",
                      (give_amount, offer["sender"]))
            c.execute(f"UPDATE countries SET {give_resource}={give_resource}+? WHERE id=?",
                      (give_amount, offer["receiver"]))
            c.execute(f"UPDATE countries SET {get_resource}={get_resource}-? WHERE id=?",
                      (get_amount, offer["receiver"]))
            c.execute(f"UPDATE countries SET {get_resource}={get_resource}+? WHERE id=?",
                      (get_amount, offer["sender"]))
        elif accept and offer["kind"] in ("alliance", "nap"):
            duration = int(payload.get("duration", 10))
            c.execute("INSERT INTO agreements(country_a,country_b,kind,created_turn,expires_turn) VALUES(?,?,?,?,?)",
                      (offer["sender"], offer["receiver"], offer["kind"], current_turn(), current_turn() + duration))
        elif accept and offer["kind"] == "peace":
            c.execute("UPDATE wars SET status='ended' WHERE status='active' AND ((attacker=? AND defender=?) OR (attacker=? AND defender=?))",
                      (offer["sender"], offer["receiver"], offer["receiver"], offer["sender"]))
            c.execute("UPDATE countries SET at_war=0,war_exhaustion=MAX(0,war_exhaustion-3) WHERE id IN (?,?)",
                      (offer["sender"], offer["receiver"]))
        c.execute("UPDATE offers SET status=? WHERE id=?",
                  ("accepted" if accept else "rejected", offer_id))
        c.commit()
    if accept and offer["kind"] == "alliance":
        add_news(f"🤝 اتحاد میان {country_row(offer['sender'])['name']} و {country_row(country_id)['name']} پذیرفته شد.")
    return True, "درخواست پذیرفته شد." if accept else "درخواست رد شد."

def unit_power(country_id: str) -> float:
    with connect_db() as c:
        rows = c.execute("SELECT unit_type,amount FROM units WHERE country_id=?",
                         (country_id,)).fetchall()
    total = 0
    for row in rows:
        total += row["amount"] * ABSTRACT_UNITS[row["unit_type"]]["power"]
    d = country_model(country_id)
    supply = clamp(min(d["food_security"], d["water_security"], d["equipment"] / 8), 15, 100) / 100
    morale = .55 + d["satisfaction"] / 220
    logistics = .6 + d["infrastructure"] / 250
    return total * supply * morale * logistics

def declare_war(attacker: str, defender: str) -> Tuple[bool, str]:
    if attacker == defender:
        return False, "نمی‌توانی به کشور خودت اعلان جنگ کنی."
    if not country_owner(defender):
        return False, "کشور هدف بازیکن ندارد و در این نسخه هدف جنگ قابل‌بازی نیست."
    with connect_db() as c:
        nap = c.execute("""SELECT id FROM agreements WHERE kind='nap' AND status='active'
                         AND expires_turn>=? AND ((country_a=? AND country_b=?) OR (country_a=? AND country_b=?))""",
                        (current_turn(), attacker, defender, defender, attacker)).fetchone()
        if nap:
            return False, "پیمان عدم تجاوز میان این دو کشور هنوز معتبر است."
        active = c.execute("""SELECT id FROM wars WHERE status='active'
                              AND ((attacker=? AND defender=?) OR (attacker=? AND defender=?))""",
                           (attacker, defender, defender, attacker)).fetchone()
        if active:
            return False, "میان این دو کشور جنگ فعالی وجود دارد."
        c.execute("INSERT INTO wars(attacker,defender,created_turn) VALUES(?,?,?)",
                  (attacker, defender, current_turn()))
        c.execute("UPDATE countries SET at_war=1 WHERE id IN (?,?)", (attacker, defender))
        c.execute("UPDATE countries SET war_exhaustion=MIN(100,war_exhaustion+2) WHERE id IN (?,?)",
                  (attacker, defender))
        c.commit()
    a, b = country_row(attacker), country_row(defender)
    add_news(f"⚔️ جنگ آغاز شد: {a['name']} {a['flag']} و {b['name']} {b['flag']}.")
    return True, "وضعیت جنگ ثبت شد. نتیجه فوری تعیین نمی‌شود؛ وضعیت دو طرف در نوبت‌های بعد بررسی خواهد شد."

def process_wars():
    with connect_db() as c:
        wars = c.execute("SELECT * FROM wars WHERE status='active'").fetchall()
        for war in wars:
            if current_turn() - war["last_battle_turn"] < 1:
                continue
            a, b = war["attacker"], war["defender"]
            pa, pb = unit_power(a), unit_power(b)
            if pa <= 0 and pb <= 0:
                continue
            # Abstract contest; no tactical or real-world operational detail.
            score_a = pa * random.uniform(.82, 1.18)
            score_b = pb * random.uniform(.82, 1.18)
            if score_a > score_b:
                progress = min(100, war["front_progress"] + random.uniform(3, 9))
                loser = b
                winner = a
            else:
                progress = max(-100, war["front_progress"] - random.uniform(3, 9))
                loser = a
                winner = b
            # Abstract readiness losses; no unit-specific injury detail.
            c.execute("UPDATE countries SET war_exhaustion=MIN(100,war_exhaustion+2.2), satisfaction=MAX(0,satisfaction-0.6) WHERE id IN (?,?)",
                      (a, b))
            c.execute("UPDATE wars SET front_progress=?,last_battle_turn=? WHERE id=?",
                      (progress, current_turn(), war["id"]))
            if abs(progress) >= 100:
                c.execute("UPDATE wars SET status='ended' WHERE id=?", (war["id"],))
                c.execute("UPDATE countries SET at_war=0,prestige=MIN(100,prestige+4) WHERE id=?",
                          (winner,))
                c.execute("UPDATE countries SET at_war=0,prestige=MAX(0,prestige-4) WHERE id=?",
                          (loser,))
                result_text = f"🏁 جنگ میان {country_row(a)['name']} و {country_row(b)['name']} پایان یافت. برتری نهایی با {country_row(winner)['name']} بود."
                c.execute("INSERT INTO news(turn_no,text,created_at) VALUES(?,?,?)",
                          (current_turn(), result_text, int(time.time())))
                send_news(result_text)
            else:
                result_text = f"🗞️ گزارش جبهه: {country_row(winner)['name']} در این نوبت برتری محدودی به دست آورد."
                c.execute("INSERT INTO news(turn_no,text,created_at) VALUES(?,?,?)",
                          (current_turn(), result_text, int(time.time())))
                send_news(result_text)
        c.commit()

# ============================================================
# 10) SPYING — private, delayed, abstract information missions
# ============================================================
def start_spy_mission(sender: str, target: str, mission: str) -> Tuple[bool, str]:
    if sender == target:
        return False, "کشور هدف باید متفاوت باشد."
    if not country_owner(target):
        return False, "کشور هدف بازیکن ندارد."
    if mission not in ("economy", "army", "diplomacy"):
        return False, "نوع مأموریت معتبر نیست."
    if not pay_cost(sender, {"money": 180}):
        return False, "بودجه کافی نیست."
    with connect_db() as c:
        c.execute("""INSERT INTO spy_missions(sender,target,mission,remaining,created_turn)
                     VALUES(?,?,?,?,?)""",
                  (sender, target, mission, 2, current_turn()))
        c.commit()
    return True, "مأموریت اطلاعاتی ثبت شد و نتیجه پس از دو نوبت فقط به کشور شما تحویل می‌شود."

def process_spy_missions():
    with connect_db() as c:
        rows = c.execute("SELECT * FROM spy_missions WHERE status='active'").fetchall()
        for mission in rows:
            remaining = mission["remaining"] - 1
            if remaining > 0:
                c.execute("UPDATE spy_missions SET remaining=? WHERE id=?",
                          (remaining, mission["id"]))
                continue
            target = country_model(mission["target"])
            sender = mission["sender"]
            chance = clamp(75 - target["surveillance"] * .35 - target["security"] * .15, 10, 85)
            success = random.uniform(0, 100) < chance
            if success:
                if mission["mission"] == "economy":
                    result = (f"گزارش محرمانه اقتصادی: شاخص صنعت {target['industry']:.1f}، "
                              f"کشاورزی {target['agriculture']:.1f}، رضایت {target['satisfaction']:.1f}")
                elif mission["mission"] == "army":
                    result = f"گزارش محرمانه آمادگی: قدرت انتزاعی نیروها {unit_power(mission['target']):.1f}"
                else:
                    result = f"گزارش دیپلماتیک عمومی: وضعیت جنگی {'درگیر جنگ' if target['at_war'] else 'صلح'}"
            else:
                result = "مأموریت به نتیجه نرسید؛ احتمال شناسایی فعالیت افزایش یافت."
                with connect_db() as c:
                    c.execute("UPDATE countries SET surveillance=MIN(100,surveillance+1) WHERE id=?",
                              (mission["target"],))
            c.execute("UPDATE spy_missions SET status='completed' WHERE id=?", (mission["id"],))
            c.execute("INSERT INTO logs(country_id,turn_no,category,text) VALUES(?,?,?,?)",
                      (sender, current_turn(), "جاسوسی", result))
            owner = country_owner(sender)
            if owner:
                # Private report: direct message to the owner only.
                try:
                    send_message(owner["user_id"], "🕵️ گزارش محرمانه\n" + result, MAIN_KEYBOARD)
                except Exception as exc:
                    print("PRIVATE SPY REPORT ERROR:", exc)
        c.commit()

# ============================================================
# 11) TURN ENGINE — idempotent, persisted, restart-safe
# ============================================================
turn_lock = threading.Lock()

def historical_events(turn_no: int):
    # The only deliberately scripted historical unlock in this design:
    # abstract atomic research becomes available at turn 359 (13 Aug 1942).
    if turn_no == 359:
        text = "📜 رویداد تاریخی: مسیر پژوهش اتمی برای کشورهای تعریف‌شده در بازی باز شد."
        with connect_db() as c:
            inserted = c.execute("INSERT OR IGNORE INTO events(event_key,turn_no,description) VALUES(?,?,?)",
                                 ("atomic_research_unlock", turn_no, text)).rowcount
            c.commit()
        if inserted:
            add_news(text)

def run_turn():
    if not turn_lock.acquire(blocking=False):
        return
    try:
        turn = current_turn() + 1
        set_meta("turn_no", turn)
        set_meta("last_turn_at", int(time.time()))
        with connect_db() as c:
            ids = [r["id"] for r in c.execute("SELECT id FROM countries").fetchall()]
        for cid in ids:
            calculate_economy(cid)
        process_queues()
        process_wars()
        process_spy_missions()
        check_protests()
        attention_decay()
        historical_events(turn)
        # Expire old diplomacy offers.
        with connect_db() as c:
            c.execute("UPDATE offers SET status='expired' WHERE status='pending' AND expires_turn<?",
                      (turn,))
            c.execute("UPDATE agreements SET status='expired' WHERE status='active' AND expires_turn<?",
                      (turn,))
            c.commit()
        turn_date = datetime(START_YEAR, START_MONTH, START_DAY, tzinfo=timezone.utc)
        from datetime import timedelta
        simulated = turn_date + timedelta(days=GAME_DAYS_PER_TURN * turn)
        add_news(f"🕰️ نوبت {turn} آغاز شد | تاریخ شبیه‌سازی‌شده: {simulated.strftime('%Y-%m-%d')}")
        print(f"Turn {turn} completed.")
    except Exception:
        traceback.print_exc()
    finally:
        turn_lock.release()

def turn_scheduler():
    while True:
        try:
            last = int(get_meta("last_turn_at", str(int(time.time()))))
            now = int(time.time())
            if now - last >= TURN_SECONDS:
                run_turn()
        except Exception:
            traceback.print_exc()
        time.sleep(5)

# ============================================================
# 12) DISPLAY HELPERS
# ============================================================
def fmt(value: float) -> str:
    return f"{value:,.1f}"

def country_summary(cid: str) -> str:
    d = country_model(cid)
    if not d:
        return "کشور پیدا نشد."
    with connect_db() as c:
        units = c.execute("SELECT unit_type,amount FROM units WHERE country_id=?", (cid,)).fetchall()
        queue_count = c.execute("SELECT COUNT(*) FROM queue WHERE country_id=? AND status='active'",
                                (cid,)).fetchone()[0]
    unit_text = "\n".join(f"• {ABSTRACT_UNITS[u['unit_type']]['name']}: {u['amount']}" for u in units)
    return (
        f"{d['flag']} **{d['name']}**\n"
        f"پایتخت: {d['capital']}\n"
        f"جمعیت: {d['population']:,}\n"
        f"حکومت: {d['government']}\n"
        f"رضایت عمومی: {d['satisfaction']:.1f}/100\n"
        f"ثبات: {d['stability']:.1f}/100 | امنیت: {d['security']:.1f}/100\n"
        f"صنعت: {d['industry']:.1f} | کشاورزی: {d['agriculture']:.1f}\n"
        f"زیرساخت: {d['infrastructure']:.1f} | سلامت: {d['health']:.1f}\n"
        f"آموزش: {d['education']:.1f} | رفاه: {d['welfare']:.1f}\n"
        f"بیکاری: {d['unemployment']:.1f}% | فساد: {d['corruption']:.1f}\n"
        f"مالیات: {d['tax']:.1f}% | نظارت: {d['surveillance']:.1f}\n"
        f"شاخص اقتصادی: {d['economic_index']:.1f} | فشار اجتماعی: {d['social_pressure']:.1f}\n"
        f"درآمد/هزینه در هر نوبت پویا و وابسته به شرایط کشور است.\n\n"
        f"**منابع**\n" + "\n".join(f"• {RESOURCE_NAMES[k]}: {fmt(d[k])}" for k in RESOURCES) +
        f"\n\n**نیروها**\n{unit_text}\nصف عملیات فعال: {queue_count}\n"
        f"نوبت: {current_turn()}"
    )

def economy_text(cid: str) -> str:
    d = country_model(cid)
    return ("💰 **اقتصاد کشور**\n"
            f"شاخص اقتصادی: {d['economic_index']:.1f}\n"
            f"تولید مؤثر صنعت: {d['effective_industry']:.1f}\n"
            f"امنیت غذایی: {d['food_security']:.1f}\n"
            f"امنیت آبی: {d['water_security']:.1f}\n"
            f"مالیات: {d['tax']:.1f}%\n"
            f"رضایت: {d['satisfaction']:.1f}\n\n"
            + "\n".join(f"{RESOURCE_NAMES[k]}: {fmt(d[k])}" for k in RESOURCES))

def queue_text(cid: str) -> str:
    with connect_db() as c:
        rows = c.execute("SELECT * FROM queue WHERE country_id=? AND status='active' ORDER BY id",
                         (cid,)).fetchall()
    if not rows:
        return "صف عملیات خالی است."
    lines = []
    for q in rows:
        name = q["item_key"]
        if q["kind"] == "project":
            name = PROJECTS[name]["name"]
        elif q["kind"] == "research":
            name = RESEARCH[name]["name"]
        elif q["kind"] == "unit":
            name = ABSTRACT_UNITS[name]["name"]
        lines.append(f"• {q['kind']} | {name} | باقی‌مانده: {q['remaining']} نوبت | تعداد: {q['amount']}")
    return "📋 **صف عملیات**\n" + "\n".join(lines)

def diplomacy_text(cid: str) -> str:
    offers = pending_offers(cid)
    if not offers:
        return "🤝 درخواست دیپلماتیک در انتظار نداری."
    lines = []
    for o in offers:
        sender = country_row(o["sender"])
        lines.append(f"درخواست #{o['id']} از {sender['name']} | نوع: {o['kind']} | پاسخ: قبول #{o['id']} یا رد #{o['id']}")
    return "🤝 **درخواست‌های دریافتی**\n" + "\n".join(lines)

def recent_news() -> str:
    with connect_db() as c:
        rows = c.execute("SELECT turn_no,text FROM news ORDER BY id DESC LIMIT 12").fetchall()
    if not rows:
        return "هنوز خبری ثبت نشده است."
    return "📰 **آخرین اخبار بازی**\n" + "\n\n".join(
        f"نوبت {r['turn_no']}: {r['text']}" for r in rows)

# ============================================================
# 13) INPUT STATE
# ============================================================
user_states: Dict[int, dict] = {}
state_lock = threading.Lock()

def set_state(user_id: int, state: str, data: Optional[dict] = None):
    with state_lock:
        user_states[user_id] = {"state": state, "data": data or {}}

def pop_state(user_id: int):
    with state_lock:
        return user_states.pop(user_id, None)

def get_state(user_id: int):
    with state_lock:
        return user_states.get(user_id)

def parse_number(text: str) -> Optional[float]:
    cleaned = text.strip().replace(",", "").replace("٬", "").replace("%", "").replace("٪", "")
    try:
        value = float(cleaned)
        if not math.isfinite(value):
            return None
        return value
    except ValueError:
        return None

# ============================================================
# 14) COMMAND HANDLERS
# ============================================================
def help_text():
    return (
        "❓ راهنمای بازی\n\n"
        "هر ۳۰ دقیقه یک نوبت می‌گذرد و هر نوبت معادل سه روز بازی است.\n"
        "کشورها فقط به بازیکنان واقعی واگذار می‌شوند.\n"
        "منابع، تولید، رضایت، خدمات، مالیات و ثبات به هم وابسته‌اند.\n\n"
        "فرمان‌های متنی:\n"
        "• /start ثبت‌نام\n"
        "• /status آمار کشور\n"
        "• /queue صف عملیات\n"
        "• /cancel لغو ورود اطلاعات\n\n"
        "برای تغییر مالیات: دکمه مالیات و سپس عددی بین ۰ تا ۶۰.\n"
        "برای ساخت پروژه/تحقیق/یگان، گزینه را انتخاب کن و ورودی خواسته‌شده را بده."
    )

def show_project_menu(chat_id: int):
    rows = [[p["name"]] for p in PROJECTS.values()]
    rows += [["📋 صف عملیات"], ["بازگشت"]]
    send_message(chat_id, "🏗️ یک پروژه انتخاب کن:", reply_keyboard(rows))

def show_research_menu(chat_id: int, cid: str):
    rows = []
    for key, r in RESEARCH.items():
        if key == "atomic_program" and current_turn() < r.get("unlock_turn", 0):
            continue
        rows.append([r["name"]])
    rows += [["📋 صف عملیات"], ["بازگشت"]]
    send_message(chat_id, "🔬 پژوهش موردنظر را انتخاب کن:", reply_keyboard(rows))

def show_army_menu(chat_id: int):
    rows = [[v["name"]] for v in ABSTRACT_UNITS.values()]
    rows += [["📋 صف عملیات"], ["بازگشت"]]
    send_message(chat_id, "⚔️ نوع یگان را انتخاب کن:", reply_keyboard(rows))

def show_internal_menu(chat_id: int):
    send_message(chat_id, "🏛️ امور کشور:", reply_keyboard([
        ["📈 وضعیت اجتماعی", "🛡️ تنظیم نظارت"],
        ["🚩 مدیریت اعتراض", "🏛️ تغییر حکومت"],
        ["📋 صف عملیات", "بازگشت"]
    ]))

def show_diplomacy_menu(chat_id: int):
    send_message(chat_id, "🤝 دیپلماسی:", reply_keyboard([
        ["پیشنهاد اتحاد", "پیشنهاد صلح"],
        ["پیمان عدم تجاوز", "بیانیه رسمی"],
        ["درخواست‌های دریافتی", "بازگشت"]
    ]))

def handle_state(user_id: int, chat_id: int, text: str, cid: str):
    state_obj = get_state(user_id)
    if not state_obj:
        return False
    state, data = state_obj["state"], state_obj["data"]

    if text in ("لغو", "بازگشت", "/cancel"):
        pop_state(user_id)
        send_message(chat_id, "عملیات لغو شد.", MAIN_KEYBOARD)
        return True

    if state == "tax":
        value = parse_number(text)
        if value is None:
            send_message(chat_id, "ورودی معتبر نیست. نمونه: ۲۰ یا ۲۰٪")
            return True
        ok, message = apply_tax(cid, value)
        pop_state(user_id)
        send_message(chat_id, message, MAIN_KEYBOARD)
        return True

    if state == "surveillance":
        value = parse_number(text)
        if value is None or not 0 <= value <= 100:
            send_message(chat_id, "عدد باید بین صفر تا صد باشد.")
            return True
        ok, message = set_surveillance(cid, value)
        pop_state(user_id)
        send_message(chat_id, message, MAIN_KEYBOARD)
        return True

    if state == "project":
        key = data["key"]
        ok, message = start_project(cid, key)
        pop_state(user_id)
        send_message(chat_id, message, MAIN_KEYBOARD)
        return True

    if state == "research":
        key = data["key"]
        ok, message = start_research(cid, key)
        pop_state(user_id)
        send_message(chat_id, message, MAIN_KEYBOARD)
        return True

    if state == "unit_amount":
        amount = parse_number(text)
        if amount is None or int(amount) != amount:
            send_message(chat_id, "تعداد باید یک عدد صحیح باشد.")
            return True
        ok, message = start_unit_production(cid, data["key"], int(amount))
        pop_state(user_id)
        send_message(chat_id, message, MAIN_KEYBOARD)
        return True

    if state == "target_country":
        target = find_country_by_button(text)
        if not target:
            send_message(chat_id, "کشور را از فهرست انتخاب کن.")
            return True
        if target == cid:
            send_message(chat_id, "کشور خودت را انتخاب نکن.")
            return True
        data["target"] = target
        if data["action"] == "war":
            ok, message = declare_war(cid, target)
            pop_state(user_id)
            send_message(chat_id, message, MAIN_KEYBOARD)
        elif data["action"] == "spy":
            set_state(user_id, "spy_type", data)
            send_message(chat_id, "نوع گزارش را انتخاب کن:", reply_keyboard([
                ["اقتصاد", "ارتش", "دیپلماسی"], ["لغو"]
            ]))
        elif data["action"] == "offer":
            set_state(user_id, "offer_type", data)
            send_message(chat_id, "نوع درخواست:", reply_keyboard([
                ["اتحاد", "صلح", "عدم تجاوز"], ["لغو"]
            ]))
        return True

    if state == "spy_type":
        mapping = {"اقتصاد": "economy", "ارتش": "army", "دیپلماسی": "diplomacy"}
        if text not in mapping:
            send_message(chat_id, "یکی از گزینه‌ها را انتخاب کن.")
            return True
        ok, message = start_spy_mission(cid, data["target"], mapping[text])
        pop_state(user_id)
        send_message(chat_id, message, MAIN_KEYBOARD)
        return True

    if state == "offer_type":
        mapping = {"اتحاد": "alliance", "صلح": "peace", "عدم تجاوز": "nap"}
        if text not in mapping:
            send_message(chat_id, "یکی از گزینه‌ها را انتخاب کن.")
            return True
        try:
            oid = create_offer(cid, data["target"], mapping[text], {"duration": 10}, 10)
            receiver = country_owner(data["target"])
            send_message(receiver["user_id"],
                         f"🤝 درخواست {text} از {country_row(cid)['name']} دریافت شد.\nبرای پاسخ: قبول {oid} یا رد {oid}")
            pop_state(user_id)
            send_message(chat_id, f"درخواست شماره {oid} ارسال شد.", MAIN_KEYBOARD)
        except Exception as exc:
            pop_state(user_id)
            send_message(chat_id, str(exc), MAIN_KEYBOARD)
        return True

    if state == "offer_answer":
        parts = text.split()
        if len(parts) != 2 or not parts[1].isdigit() or parts[0] not in ("قبول", "رد"):
            send_message(chat_id, "فرمت پاسخ: قبول ۱۲ یا رد ۱۲")
            return True
        ok, message = answer_offer(int(parts[1]), cid, parts[0] == "قبول")
        send_message(chat_id, message, MAIN_KEYBOARD)
        return True

    if state == "trade_give_resource":
        resource_map = {v: k for k, v in RESOURCE_NAMES.items()}
        key = resource_map.get(text)
        if not key:
            send_message(chat_id, "منبع را دقیقاً از فهرست انتخاب کن.")
            return True
        data["give_resource"] = key
        set_state(user_id, "trade_give_amount", data)
        send_message(chat_id, "چه مقدار می‌دهی؟")
        return True

    if state == "trade_give_amount":
        value = parse_number(text)
        if value is None or value <= 0:
            send_message(chat_id, "مقدار باید عددی مثبت باشد.")
            return True
        data["give_amount"] = value
        set_state(user_id, "trade_get_resource", data)
        send_message(chat_id, "در عوض چه منبعی می‌خواهی؟",
                     reply_keyboard([[v] for v in RESOURCE_NAMES.values()] + [["لغو"]]))
        return True

    if state == "trade_get_resource":
        resource_map = {v: k for k, v in RESOURCE_NAMES.items()}
        key = resource_map.get(text)
        if not key:
            send_message(chat_id, "منبع را از فهرست انتخاب کن.")
            return True
        data["get_resource"] = key
        set_state(user_id, "trade_get_amount", data)
        send_message(chat_id, "چه مقدار از آن می‌خواهی؟")
        return True

    if state == "trade_get_amount":
        value = parse_number(text)
        if value is None or value <= 0:
            send_message(chat_id, "مقدار باید عددی مثبت باشد.")
            return True
        data["get_amount"] = value
        set_state(user_id, "trade_target", data)
        send_message(chat_id, "کشور مقصد معامله را انتخاب کن:", country_picker_keyboard())
        return True

    if state == "trade_target":
        target = find_country_by_button(text)
        if not target or target == cid:
            send_message(chat_id, "کشور مقصد معتبر نیست.")
            return True
        payload = {k: data[k] for k in ("give_resource", "give_amount", "get_resource", "get_amount")}
        try:
            oid = create_offer(cid, target, "trade", payload, 5)
            receiver = country_owner(target)
            send_message(receiver["user_id"],
                         f"📦 پیشنهاد تجاری شماره {oid} از {country_row(cid)['name']}:\n"
                         f"پرداخت: {payload['give_amount']} {RESOURCE_NAMES[payload['give_resource']]}\n"
                         f"دریافت: {payload['get_amount']} {RESOURCE_NAMES[payload['get_resource']]}\n"
                         f"پاسخ: قبول {oid} یا رد {oid}")
            pop_state(user_id)
            send_message(chat_id, f"پیشنهاد تجارت #{oid} ارسال شد.", MAIN_KEYBOARD)
        except Exception as exc:
            pop_state(user_id)
            send_message(chat_id, str(exc), MAIN_KEYBOARD)
        return True

    if state == "statement":
        if len(text) < 5 or len(text) > 1500:
            send_message(chat_id, "متن بیانیه باید بین ۵ تا ۱۵۰۰ نویسه باشد.")
            return True
        country = country_row(cid)
        add_news(f"📢 بیانیه رسمی کشور: {country['name']} {country['flag']}\n\n{text}\n\nبیانیه رسمی در چارچوب بازی")
        pop_state(user_id)
        send_message(chat_id, "بیانیه برای کانال اخبار ارسال شد.", MAIN_KEYBOARD)
        return True

    if state == "government":
        if text not in GOVERNMENTS:
            send_message(chat_id, "نوع حکومت از فهرست انتخاب نشده است.")
            return True
        d = country_row(cid)
        cost = {"money": 500}
        if not pay_cost(cid, cost):
            send_message(chat_id, "بودجه کافی نیست.")
            return True
        enqueue(cid, "action", "government_change", 1, 3, {"government": text})
        # Store pending government in queue payload; completion is handled below.
        pop_state(user_id)
        send_message(chat_id, f"فرایند تغییر ساختار به «{text}» برای سه نوبت ثبت شد.", MAIN_KEYBOARD)
        return True

    return False

def handle_message(message: dict):
    chat = message.get("chat", {})
    user = message.get("from", {})
    if not chat or not user:
        return
    chat_id = chat["id"]
    user_id = user["id"]
    text = (message.get("text") or "").strip()
    if not text:
        return

    if text == "/start":
        existing = player_row(user_id)
        if existing:
            send_message(chat_id, "کشورت از قبل ثبت شده است.\n\n" + country_summary(existing["country_id"]),
                         MAIN_KEYBOARD)
            return
        send_message(chat_id,
                     "🌍 به شبیه‌ساز جنگ جهانی دوم خوش آمدی.\n"
                     "هر بازیکن فقط یک کشور می‌تواند انتخاب کند.\n"
                     "قوانین را مطالعه کن و کشور آزاد خودت را انتخاب کن.",
                     reply_keyboard([["انتخاب کشور"], ["❓ راهنما"]]))
        return

    if text == "انتخاب کشور":
        send_message(chat_id, "کشور آزاد را انتخاب کن:", country_picker_keyboard())
        return

    cid = country_for_user(user_id)
    if not cid:
        chosen = find_country_by_button(text)
        if chosen:
            if country_owner(chosen):
                send_message(chat_id, "این کشور همین حالا صاحب دارد.")
                return
            try:
                register_player(user_id, user.get("username", ""),
                                user.get("first_name", ""), chosen)
                country = country_row(chosen)
                add_news(f"🌍 {country['name']} {country['flag']} وارد بازی شد و توسط بازیکن جدید اداره می‌شود.")
                send_message(chat_id, f"تبریک! اداره کشور {country['name']} به تو واگذار شد.\n\n"
                             + country_summary(chosen), MAIN_KEYBOARD)
            except sqlite3.IntegrityError:
                send_message(chat_id, "تو یا بازیکن دیگری قبلاً کشوری انتخاب کرده‌اید.")
            return
        if text in ("❓ راهنما", "/help"):
            send_message(chat_id, help_text())
        else:
            send_message(chat_id, "ابتدا /start را بزن و یک کشور آزاد انتخاب کن.")
        return

    if handle_state(user_id, chat_id, text, cid):
        return

    with connect_db() as c:
        c.execute("UPDATE countries SET last_attention_turn=? WHERE id=?", (current_turn(), cid))
        c.commit()

    if text in ("/cancel", "لغو"):
        pop_state(user_id)
        send_message(chat_id, "عملیات لغو شد.", MAIN_KEYBOARD)
    elif text in ("/status", "📊 آمار کامل"):
        send_message(chat_id, country_summary(cid), MAIN_KEYBOARD)
    elif text == "/queue" or text == "📋 صف عملیات":
        send_message(chat_id, queue_text(cid), MAIN_KEYBOARD)
    elif text in ("💰 اقتصاد",):
        send_message(chat_id, economy_text(cid), MAIN_KEYBOARD)
    elif text in ("⚔️ ارتش",):
        show_army_menu(chat_id)
    elif text in ("🔬 تحقیقات",):
        show_research_menu(chat_id, cid)
    elif text in ("🏗️ پروژه‌ها",):
        show_project_menu(chat_id)
    elif text in ("💵 مالیات",):
        set_state(user_id, "tax")
        send_message(chat_id, "نرخ مالیات جدید را وارد کن (۰ تا ۶۰). مثال: ۲۰٪", reply_keyboard([["لغو"]]))
    elif text in ("👁️ نظارت", "🛡️ تنظیم نظارت"):
        set_state(user_id, "surveillance")
        send_message(chat_id, "میزان نظارت جدید را بین ۰ تا ۱۰۰ وارد کن.", reply_keyboard([["لغو"]]))
    elif text in ("🏛️ امور کشور",):
        show_internal_menu(chat_id)
    elif text == "📈 وضعیت اجتماعی":
        d = country_model(cid)
        send_message(chat_id, f"رضایت: {d['satisfaction']:.1f}\nفشار اجتماعی: {d['social_pressure']:.1f}\n"
                     f"سلامت: {d['health']:.1f}\nآموزش: {d['education']:.1f}\n"
                     f"رفاه: {d['welfare']:.1f}\nبیکاری: {d['unemployment']:.1f}%\n"
                     f"فساد: {d['corruption']:.1f}", MAIN_KEYBOARD)
    elif text == "🚩 مدیریت اعتراض":
        with connect_db() as c:
            p = c.execute("SELECT * FROM protests WHERE country_id=? AND status='active'", (cid,)).fetchone()
        if p:
            send_message(chat_id, f"اعتراض فعال است. شدت: {p['intensity']:.1f}\nبرای مدیریت، «سرکوب اعتراض» را بفرست.",
                         reply_keyboard([["سرکوب اعتراض"], ["بازگشت"]]))
        else:
            send_message(chat_id, "در حال حاضر اعتراض فعالی وجود ندارد.", MAIN_KEYBOARD)
    elif text == "سرکوب اعتراض":
        ok, message_text = suppress_protest(cid)
        send_message(chat_id, message_text, MAIN_KEYBOARD)
    elif text == "🏛️ تغییر حکومت":
        set_state(user_id, "government")
        send_message(chat_id, "ساختار جدید را انتخاب کن:",
                     reply_keyboard([[g] for g in GOVERNMENTS] + [["لغو"]]))
    elif text == "🤝 دیپلماسی":
        show_diplomacy_menu(chat_id)
    elif text in ("پیشنهاد اتحاد", "پیشنهاد صلح", "پیمان عدم تجاوز"):
        set_state(user_id, "target_country", {"action": "offer"})
        send_message(chat_id, "کشور مقصد را انتخاب کن:", all_countries_keyboard())
    elif text == "درخواست‌های دریافتی":
        set_state(user_id, "offer_answer")
        send_message(chat_id, diplomacy_text(cid) + "\n\nبرای پاسخ بنویس: قبول ۱۲ یا رد ۱۲",
                     reply_keyboard([["بازگشت"]]))
    elif text == "بیانیه رسمی":
        set_state(user_id, "statement")
        send_message(chat_id, "متن بیانیه را بفرست (۵ تا ۱۵۰۰ نویسه).", reply_keyboard([["لغو"]]))
    elif text == "📦 تجارت":
        set_state(user_id, "trade_give_resource")
        send_message(chat_id, "چه منبعی می‌دهی؟",
                     reply_keyboard([[v] for v in RESOURCE_NAMES.values()] + [["لغو"]]))
    elif text in ("🎯 جنگ",):
        set_state(user_id, "target_country", {"action": "war"})
        send_message(chat_id, "هدف را انتخاب کن:", all_countries_keyboard())
    elif text == "🕵️ جاسوسی":
        set_state(user_id, "target_country", {"action": "spy"})
        send_message(chat_id, "کشور هدف را انتخاب کن:", all_countries_keyboard())
    elif text == "📰 اخبار":
        send_message(chat_id, recent_news(), MAIN_KEYBOARD)
    elif text == "❓ راهنما":
        send_message(chat_id, help_text(), MAIN_KEYBOARD)
    elif text in ("🏠 منوی اصلی", "بازگشت"):
        send_message(chat_id, "منوی اصلی:", MAIN_KEYBOARD)
    else:
        # Dynamic item selection
        project_key = next((k for k, v in PROJECTS.items() if text == v["name"]), None)
        research_key = next((k for k, v in RESEARCH.items() if text == v["name"]), None)
        unit_key = next((k for k, v in ABSTRACT_UNITS.items() if text == v["name"]), None)
        if project_key:
            ok, msg = start_project(cid, project_key)
            send_message(chat_id, msg, MAIN_KEYBOARD)
        elif research_key:
            ok, msg = start_research(cid, research_key)
            send_message(chat_id, msg, MAIN_KEYBOARD)
        elif unit_key:
            set_state(user_id, "unit_amount", {"key": unit_key})
            send_message(chat_id, "تعداد موردنظر را وارد کن (۱ تا ۱۰۰):", reply_keyboard([["لغو"]]))
        elif text.startswith("قبول ") or text.startswith("رد "):
            set_state(user_id, "offer_answer")
            handle_state(user_id, chat_id, text, cid)
        elif text == "آمار":
            send_message(chat_id, country_summary(cid), MAIN_KEYBOARD)
        else:
            send_message(chat_id, "این گزینه شناخته نشد. از منوی اصلی استفاده کن.", MAIN_KEYBOARD)

# ============================================================
# 15) ADMIN COMMANDS
# ============================================================
def handle_admin(message: dict) -> bool:
    user_id = message.get("from", {}).get("id")
    text = (message.get("text") or "").strip()
    chat_id = message.get("chat", {}).get("id")
    if user_id not in ADMIN_IDS:
        return False
    if text.startswith("/vip "):
        parts = text.split()
        if len(parts) != 2:
            send_message(chat_id, "فرمت: /vip germany")
            return True
        key = parts[1].lower()
        if key not in COUNTRIES:
            send_message(chat_id, "شناسه کشور نامعتبر است.")
            return True
        with connect_db() as c:
            c.execute("UPDATE countries SET vip=1 WHERE id=?", (key,))
            c.commit()
        send_message(chat_id, f"VIP برای {COUNTRIES[key]['name']} فعال شد.")
        return True
    if text.startswith("/unvip "):
        key = text.split(maxsplit=1)[1].lower()
        if key not in COUNTRIES:
            send_message(chat_id, "شناسه کشور نامعتبر است.")
            return True
        with connect_db() as c:
            c.execute("UPDATE countries SET vip=0 WHERE id=?", (key,))
            c.commit()
        send_message(chat_id, f"VIP برای {COUNTRIES[key]['name']} غیرفعال شد.")
        return True
    if text == "/force_turn":
        run_turn()
        send_message(chat_id, "یک نوبت پردازش شد.")
        return True
    if text == "/players":
        with connect_db() as c:
            rows = c.execute("""SELECT p.user_id,c.name FROM players p
                                JOIN countries c ON c.id=p.country_id""").fetchall()
        send_message(chat_id, "بازیکنان:\n" + ("\n".join(f"{r['name']}: {r['user_id']}" for r in rows) or "هیچ‌کس"))
        return True
    return False

# ============================================================
# 16) UPDATE LOOP — duplicate-update protection
# ============================================================
def process_update(update: dict):
    update_id = update.get("update_id")
    if update_id is None:
        return
    with connect_db() as c:
        exists = c.execute("SELECT 1 FROM processed_updates WHERE update_id=?",
                           (update_id,)).fetchone()
        if exists:
            return
        c.execute("INSERT INTO processed_updates(update_id) VALUES(?)", (update_id,))
        c.commit()
    message = update.get("message") or update.get("edited_message")
    if not message:
        return
    try:
        if handle_admin(message):
            return
        handle_message(message)
    except Exception as exc:
        traceback.print_exc()
        try:
            send_message(message["chat"]["id"],
                         "یک خطای داخلی رخ داد. اطلاعات بازی ذخیره شده؛ دوباره تلاش کن.")
        except Exception:
            pass

def polling_loop():
    offset = int(get_meta("offset", "0"))
    while True:
        try:
            data = api("getUpdates", {"offset": offset, "timeout": POLL_TIMEOUT}, timeout=POLL_TIMEOUT + 15)
            for update in data.get("result", []):
                offset = max(offset, update["update_id"] + 1)
                set_meta("offset", offset)
                process_update(update)
        except requests.RequestException as exc:
            print("NETWORK ERROR:", exc)
            time.sleep(4)
        except Exception as exc:
            print("POLL ERROR:", exc)
            time.sleep(4)

# ============================================================
# 17) STARTUP
# ============================================================
def main():
    if BOT_TOKEN.startswith("PASTE_"):
        print("توکن بله را در ابتدای فایل وارد کن.")
        return
    init_db()
    print("WW2 Bale bot started.")
    # Keep turn scheduler separate from message polling.
    threading.Thread(target=turn_scheduler, daemon=True).start()
    polling_loop

if __name__ == "__main__":
    init_db()
    main()
