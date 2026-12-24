===============================================================
FILE: ww2bot/README.md
=================================================================
# بات جنگ جهانی برای بله (نسخه‌ی کامل)

## خلاصه‌ی بازی
بازی از ۱ سپتامبر ۱۹۳۹ شروع می‌شه و تا وقتی ادمین بخواد ادامه داره. هر سال بازی برابر نیم ساعت واقعیه. کشورهای ۱۹۳۹ (حدود ۴۷ کشور مستقل) آماده‌ن و هرکس می‌تونه کشور خالی رو از منو بگیره.

بخش‌ها:
- **کشورها و منابع:** منابع خام و فرآوری‌شده، جمعیت، نیروی کار، بیکاری، رضایت، غذا، بودجه
- **کارخونه و معدن:** ساخت با زمان واقعی، تولید، نیروی کار، ورودی، نگهداری، معدن با ذخیره‌ی محدود
- **تبادل و قرارداد:** درخواست تبادل با تأیید یا رد طرف مقابل، قراردادهای عدم تعرض، عبور نظامی و صادرات از مرز
- **جغرافیا:** مسیرهای زمینی، دریایی و هوایی، زمستان در کشورهای سرد، کشورهای میانی برای عبور باید اجازه بدن
- **ارتش:** پیاده‌نظام، تانک، جنگنده، ناو و زیردریایی. جنگ با قدرت و روحیه و مدافع، و تدارکات
- **اشغال و فتح:** گارنیزون، مقاومت و شورش، سیاست‌ها، تعیین تکلیف (استقلال، دست‌نشانده، مستعمره، الحاق)
- **علم و جاسوسی:** دانشگاه و دانشمند، درخت فناوری، اکتشاف معدن، جاسوسی با احتمال دستگیری
- **داخلی و حکومت:** مالیات، دستمزد، نظام اقتصادی، سربازی، مهاجرت، اعتراض، حکومت (نه نوع)
- **اتحادیه:** رهبر، عضویت، قوانین (دفاع جمعی، سهم فتح، برداشت از خزانه، وام)

## نصب روی سرور
```
pip install -r requirements.txt
export BALE_BOT_TOKEN="توکن_بات"
export WW2_DB="game.db"
export WW2_ADMINS="آیدی_ادمین"
python main.py
```
برای اجرای دائمی، فایل `ww2bot.service` رو کپی کن به `/etc/systemd/system/`، مقدارها رو پر کن و بزن:
```
systemctl daemon-reload
systemctl enable --now ww2bot
```

## دستورهای ادمین
فقط برای آیدی‌های داخل `WW2_ADMINS`:
- `/admin_help`
- `/admin_stats`
- `/admin_give KOD RESOURCE AMOUNT` مثلاً `/admin_give GER steel 100`
- `/admin_free KOD` برای آزاد کردن کشور از بازیکن

## تست
```
pip install pytest
pytest tests/
```
۳۶ تست شامل زمان، تبادل، جنگ، اشغال، علم، داخلی، اتحادیه و شبیه‌سازی ده ساله‌ست.

## محدودیت‌های شناخته‌شده (صادقانه)
- عددهای همه‌ی کشورها، نیروها، فناوری‌ها و شانس‌ها تقریبی‌ان. بدون تست با بازیکن واقعی، تعادل بازی قطعی نیست.
- کشورهای غیر از ۶ کشور اصلی با الگوی کلی ساخته شدن؛ جمعیت و منابعشون باید با داده‌ی دقیق‌تر کامل بشه.
- حالت گفتگو (مثلاً مرحله‌ی ساخت تبادل) در حافظه‌ست و با ری‌استارت بات پاک می‌شه.
- دفاع جمعی اتحادیه فعلاً هشدار و مجوز جنگ می‌سازه؛ اعزام خودکار متحدین نیست.
- شکستن قرارداد عدم تعرض هنوز اتفاق نمی‌افته؛ قرارداد فقط جلوی حمله رو می‌گیره.
- اجرای همزمان روی یک سرور و یک پروسه. برای بازی‌های خیلی شلوغ باید صف و دیتابیس بهینه بشه.
- آدرس API بله در `bale.py` هست؛ اگه داکیومنت فعلی فرق داشت، همون یه خط رو عوض کن.
- بعد از تغییر ساختار دیتابیس، `game.db` قبلی رو پاک کن.

## ساختار پروژه
- `main.py` بات و منوها
- `engine.py` موتور مرکزی جهان
- `economy.py` کشورها، منابع، کارخونه‌ها
- `military.py`, `military_ui.py` ارتش
- `occupation.py`, `occupation_ui` (داخل military_ui) اشغال
- `trade.py`, `logistics.py`, `diplomacy.py`, `geography.py` تبادل و جغرافیا
- `research.py`, `mining.py`, `espionage.py`, `science_ui.py` علم و جاسوسی
- `domestic.py`, `domestic_ui.py` داخلی
- `alliance.py`, `alliance_ui.py` اتحادیه
- `admin.py` ابزار ادمین
- `gen_countries.py` ساخت لیست کشورها و مسیرها
- `data/` همه‌ی عددها و داده‌ها (قابل ویرایش بدون دست زدن به کد)
- `tests/` تست‌ها


=================================================================
FILE: ww2bot/admin.py
=================================================================
"""
ابزار ادمین. فقط برای آیدی‌های داخل WW2_ADMINS.
دستورها:
  /admin_help
  /admin_stats
  /admin_give KOD RESOURCE AMOUNT   مثال: /admin_give GER steel 100
  /admin_free KOD                    آزاد کردن کشور از بازیکن
"""
from economy import COUNTRIES, RESOURCES, add_stock

HELP = (
    "دستورهای ادمین:\n"
    "/admin_stats\n"
    "/admin_give KOD RESOURCE AMOUNT\n"
    "/admin_free KOD\n"
    "کدها: " + ", ".join(COUNTRIES.keys())
)


def handle(con, text):
    parts = text.split()
    cmd = parts[0]

    if cmd == "/admin_help":
        return HELP

    if cmd == "/admin_stats":
        owned = con.execute("SELECT COUNT(*) FROM countries WHERE owner_id IS NOT NULL").fetchone()[0]
        units = con.execute("SELECT COUNT(*) FROM units WHERE status!='dead'").fetchone()[0]
        factories = con.execute("SELECT COUNT(*) FROM factories").fetchone()[0]
        return f"کشورهای دارای بازیکن: {owned} از {len(COUNTRIES)}\nنیروهای زنده: {units}\nکارخونه‌ها: {factories}"

    if cmd == "/admin_give" and len(parts) == 4:
        _, code, res, amount = parts
        if code not in COUNTRIES or res not in RESOURCES:
            return "کد کشور یا منبع اشتباهه. /admin_help رو بزن."
        try:
            value = float(amount)
        except ValueError:
            return "مقدار باید عدد باشه."
        add_stock(con, code, res, value)
        con.commit()
        return f"{value:g} {RESOURCES[res]} به {COUNTRIES[code]['name']} اضافه شد."

    if cmd == "/admin_free" and len(parts) == 2:
        code = parts[1]
        if code not in COUNTRIES:
            return "کد کشور اشتباهه."
        con.execute("UPDATE countries SET owner_id=NULL, mode='free', controller=NULL, resistance=0 WHERE code=?",
                    (code,))
        con.commit()
        return f"{COUNTRIES[code]['name']} آزاد شد و حالا خالیه."

    return "دستور ناشناخته. /admin_help رو بزن."


=================================================================
FILE: ww2bot/alliance.py
=================================================================
from economy import add_stock, owner_of  # noqa: F401  (owner_of برای هماهنگی با بقیه‌ی ماژول‌ها)
from economy import COUNTRIES

DEFAULT_RULES = {
    "collective_defense": True,   # حمله به یک عضو = حمله به همه
    "conquest_share": True,       # ۱۰٪ از سود فتح به خزانه
    "treasury_open": True,        # برداشت از خزانه برای همه‌ی اعضا
    "loans": True,                # وام گرفتن از خزانه
}
RULE_LABELS = {
    "collective_defense": "دفاع جمعی",
    "conquest_share": "سهم ۱۰٪ از سود فتح",
    "treasury_open": "برداشت آزاد از خزانه",
    "loans": "وام از خزانه",
}
CONQUEST_SHARE = 0.10
VALUE_PER_UNIT = 0.05        # ارزش پولی هر واحد مواد خام استخراج‌شده
LOAN_DEFAULT_SAT_HIT = 10.0
MIN_LOAN_DAYS, MAX_LOAN_DAYS = 30, 1095
MAX_RATE = 50.0


def alliance_of(con, code):
    row = con.execute("SELECT alliance_id FROM alliance_members WHERE country=?", (code,)).fetchone()
    return row["alliance_id"] if row else None


def _alliance(con, aid):
    return con.execute("SELECT * FROM alliances WHERE id=?", (aid,)).fetchone()


def rule_on(con, aid, key):
    row = con.execute("SELECT enabled FROM alliance_rules WHERE alliance_id=? AND key=?", (aid, key)).fetchone()
    return bool(row["enabled"]) if row else DEFAULT_RULES.get(key, False)


def members(con, aid):
    return [r["country"] for r in con.execute(
        "SELECT country FROM alliance_members WHERE alliance_id=? ORDER BY country", (aid,)).fetchall()]


def create(con, user_id, name, country):
    if owner_of(con, country) != user_id:
        return False, "این کشور مال تو نیست", None
    if alliance_of(con, country):
        return False, "این کشور الان عضو یه اتحادیه‌ست", None
    name = (name or "").strip()
    if not 3 <= len(name) <= 30:
        return False, "اسم اتحادیه باید بین ۳ تا ۳۰ حرف باشه", None
    cur = con.execute("INSERT INTO alliances (name, leader_user, treasury) VALUES (?, ?, 0)", (name, user_id))
    aid = cur.lastrowid
    con.execute("INSERT INTO alliance_members (alliance_id, country) VALUES (?, ?)", (aid, country))
    for key, val in DEFAULT_RULES.items():
        con.execute("INSERT INTO alliance_rules (alliance_id, key, enabled) VALUES (?, ?, ?)", (aid, key, int(val)))
    con.commit()
    return True, f"اتحادیه «{name}» ساخته شد. تو رهبری.", aid


def request_join(con, user_id, aid, country):
    a = _alliance(con, aid)
    if a is None:
        return False, "این اتحادیه وجود نداره", None
    if owner_of(con, country) != user_id:
        return False, "این کشور مال تو نیست", None
    if alliance_of(con, country):
        return False, "این کشور الان عضو یه اتحادیه‌ست", None
    cur = con.execute("INSERT INTO join_requests (alliance_id, country, status) VALUES (?, ?, 'pending')",
                      (aid, country))
    con.commit()
    return True, f"درخواست عضویت فرستاده شد (#{cur.lastrowid})", a["leader_user"]


def decide_join(con, leader_user, req_id, accept):
    req = con.execute("SELECT * FROM join_requests WHERE id=?", (req_id,)).fetchone()
    if req is None or req["status"] != "pending":
        return False, "این درخواست دیگه معتبر نیست", None
    a = _alliance(con, req["alliance_id"])
    if a["leader_user"] != leader_user:
        return False, "فقط رهبر اتحادیه می‌تونه تصمیم بگیره", None
    if accept and alliance_of(con, req["country"]):
        con.execute("UPDATE join_requests SET status='rejected' WHERE id=?", (req_id,))
        con.commit()
        return False, "این کشور الان عضو یه اتحادیه‌ست", None
    if accept:
        con.execute("INSERT INTO alliance_members (alliance_id, country) VALUES (?, ?)", (a["id"], req["country"]))
    con.execute("UPDATE join_requests SET status=? WHERE id=?", ("accepted" if accept else "rejected", req_id))
    con.commit()
    member_owner = owner_of(con, req["country"])
    text = f"عضویت {COUNTRIES[req['country']]['name']} در «{a['name']}» {'تأیید شد' if accept else 'رد شد'}."
    return True, text, member_owner


def set_rule(con, leader_user, aid, key, enabled):
    a = _alliance(con, aid)
    if a is None or a["leader_user"] != leader_user:
        return False, "فقط رهبر اتحادیه می‌تونه قانون رو تغییر بده"
    if key not in DEFAULT_RULES:
        return False, "این قانون وجود نداره"
    con.execute("INSERT INTO alliance_rules (alliance_id, key, enabled) VALUES (?, ?, ?)"
                " ON CONFLICT(alliance_id, key) DO UPDATE SET enabled=?", (aid, key, int(enabled), int(enabled)))
    con.commit()
    return True, f"قانون «{RULE_LABELS[key]}» {'روشن' if enabled else 'خاموش'} شد"


def withdraw(con, user_id, country, amount):
    aid = alliance_of(con, country)
    if aid is None or owner_of(con, country) != user_id:
        return False, "این کشور عضو اتحادیه نیست یا مال تو نیست"
    a = _alliance(con, aid)
    if not rule_on(con, aid, "treasury_open") and a["leader_user"] != user_id:
        return False, "برداشت از خزانه فقط برای رهبره"
    if amount <= 0 or amount > a["treasury"]:
        return False, "مقدار برداشت معتبر نیست یا خزانه کافی نیست"
    con.execute("UPDATE alliances SET treasury=treasury-? WHERE id=?", (amount, aid))
    con.execute("UPDATE countries SET budget=budget+? WHERE code=?", (amount, country))
    con.commit()
    return True, f"{amount:g} واحد از خزانه برداشت شد"


def request_loan(con, user_id, country, amount, rate, days):
    aid = alliance_of(con, country)
    if aid is None or owner_of(con, country) != user_id:
        return False, "این کشور عضو اتحادیه نیست یا مال تو نیست", None
    if not rule_on(con, aid, "loans"):
        return False, "قانون وام در این اتحادیه خاموشه", None
    a = _alliance(con, aid)
    if amount <= 0 or amount > a["treasury"]:
        return False, "مقدار وام معتبر نیست یا خزانه کافی نیست", None
    if not 0 <= rate <= MAX_RATE:
        return False, f"سود باید بین ۰ تا {MAX_RATE:g}٪ باشه", None
    if not MIN_LOAN_DAYS <= days <= MAX_LOAN_DAYS:
        return False, f"مهلت بازپرداخت باید بین {MIN_LOAN_DAYS} تا {MAX_LOAN_DAYS} روز بازی باشه", None
    cur = con.execute(
        "INSERT INTO loans (alliance_id, borrower, amount, rate, days, remaining, total, status)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, 'requested')",
        (aid, country, amount, rate, days, days, amount * (1 + rate / 100)),
    )
    con.commit()
    return True, f"درخواست وام #{cur.lastrowid} فرستاده شد", a["leader_user"]


def decide_loan(con, leader_user, loan_id, accept):
    loan = con.execute("SELECT * FROM loans WHERE id=?", (loan_id,)).fetchone()
    if loan is None or loan["status"] != "requested":
        return False, "این درخواست وام دیگه معتبر نیست", None
    a = _alliance(con, loan["alliance_id"])
    if a["leader_user"] != leader_user:
        return False, "فقط رهبر اتحادیه می‌تونه تصمیم بگیره", None
    borrower_owner = owner_of(con, loan["borrower"])
    if not accept:
        con.execute("UPDATE loans SET status='rejected' WHERE id=?", (loan_id,))
        con.commit()
        return True, "وام رد شد", borrower_owner
    if a["treasury"] < loan["amount"]:
        return False, "خزانه برای این وام کافی نیست", None
    con.execute("UPDATE alliances SET treasury=treasury-? WHERE id=?", (loan["amount"], a["id"]))
    con.execute("UPDATE countries SET budget=budget+? WHERE code=?", (loan["amount"], loan["borrower"]))
    con.execute("UPDATE loans SET status='active' WHERE id=?", (loan_id,))
    con.commit()
    return True, "وام تأیید شد", borrower_owner


def take_conquest_share(con, controller, amount):
    """از استخراج هر منطقه، سهم خزانه رو جدا می‌کنه. خروجی: مقداری که به کشور کنترل‌کننده می‌رسه"""
    aid = alliance_of(con, controller)
    if aid is None or not rule_on(con, aid, "conquest_share"):
        return amount
    con.execute("UPDATE alliances SET treasury=treasury+? WHERE id=?",
                (amount * CONQUEST_SHARE * VALUE_PER_UNIT, aid))
    return amount * (1 - CONQUEST_SHARE)


def record_attack(con, defender_country, attacker_country):
    """حمله به یه عضو: همه‌ی اعضا وارد جنگ با مهاجم میشن. خروجی: پیام‌ها"""
    aid = alliance_of(con, defender_country)
    if aid is None or not rule_on(con, aid, "collective_defense"):
        return []
    if alliance_of(con, attacker_country) == aid:
        return []
    con.execute("INSERT OR IGNORE INTO alliance_wars (alliance_id, enemy) VALUES (?, ?)", (aid, attacker_country))
    con.commit()
    msgs = []
    for m in members(con, aid):
        owner = owner_of(con, m)
        if owner:
            msgs.append((owner, f"{COUNTRIES[attacker_country]['name']} به {COUNTRIES[defender_country]['name']} "
                                f"(عضو اتحادیه) حمله کرد. همه‌ی اعضا در حالت جنگ با اون قرار گرفتن."))
    return msgs


def war_allowed(con, home, enemy):
    """آیا اتحادیه‌ی کشور home مجاز به حمله به enemy هست (حتی با قرارداد عدم تعرض)؟"""
    aid = alliance_of(con, home)
    if aid is None or not rule_on(con, aid, "collective_defense"):
        return False
    return con.execute("SELECT 1 FROM alliance_wars WHERE alliance_id=? AND enemy=?", (aid, enemy)).fetchone() is not None


def advance(con, days):
    """وام‌ها: کم شدن مهلت، بازپرداخت یا نکول"""
    msgs = []
    if not days or days <= 0:
        return msgs
    for loan in con.execute("SELECT * FROM loans WHERE status='active'").fetchall():
        left = loan["remaining"] - days
        if left > 0:
            con.execute("UPDATE loans SET remaining=? WHERE id=?", (left, loan["id"]))
            continue
        borrower = loan["borrower"]
        budget = con.execute("SELECT budget FROM countries WHERE code=?", (borrower,)).fetchone()["budget"]
        owner = owner_of(con, borrower)
        if budget >= loan["total"]:
            con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (loan["total"], borrower))
            con.execute("UPDATE alliances SET treasury=treasury+? WHERE id=?", (loan["total"], loan["alliance_id"]))
            con.execute("UPDATE loans SET status='repaid', remaining=0 WHERE id=?", (loan["id"],))
            if owner:
                msgs.append((owner, "وام اتحادیه با سود بازپرداخت شد."))
        else:
            con.execute("UPDATE countries SET satisfaction=MAX(0, satisfaction-?) WHERE code=?",
                        (LOAN_DEFAULT_SAT_HIT, borrower))
            con.execute("UPDATE loans SET status='defaulted', remaining=0 WHERE id=?", (loan["id"],))
            if owner:
                msgs.append((owner, "نتونستی وام اتحادیه رو بدی. رضایت مردمت افت کرد."))
    con.commit()
    return msgs


=================================================================
FILE: ww2bot/alliance_ui.py
=================================================================
import time

import alliance
import bale
from economy import COUNTRIES


def _my_country(con, user_id):
    row = con.execute("SELECT code FROM countries WHERE owner_id=?", (user_id,)).fetchone()
    return row["code"] if row else None


def _send_to(user, text):
    if user:
        bale.send(user, text)


def show_menu(con, user_id, chat_id):
    code = _my_country(con, user_id)
    aid = alliance.alliance_of(con, code) if code else None
    if aid is None:
        bale.send(chat_id, "کشورت عضو هیچ اتحادیه‌ای نیست.", [
            [{"text": "ساخت اتحادیه", "callback_data": "al_create"}],
            [{"text": "لیست اتحادیه‌ها", "callback_data": "al_list"}],
        ])
        return
    a = con.execute("SELECT * FROM alliances WHERE id=?", (aid,)).fetchone()
    is_leader = a["leader_user"] == user_id
    lines = [
        f"🤝 اتحادیه‌ی «{a['name']}»",
        f"رهبر: {'تو' if is_leader else 'یه بازیکن دیگه'}",
        f"اعضا: {', '.join(COUNTRIES[m]['name'] for m in alliance.members(con, aid))}",
        f"خزانه: {round(a['treasury'], 1)}",
        "",
        "قوانین:",
    ]
    for key, label in alliance.RULE_LABELS.items():
        lines.append(f"- {label}: {'روشن' if alliance.rule_on(con, aid, key) else 'خاموش'}")
    keyboard = [
        [{"text": "برداشت از خزانه", "callback_data": "al_withdraw"}],
        [{"text": "درخواست وام", "callback_data": "al_loan"}],
    ]
    if is_leader:
        keyboard.append([{"text": "تغییر قوانین", "callback_data": "al_rules"}])
        keyboard.append([{"text": "درخواست‌های معلق", "callback_data": "al_pending"}])
    bale.send(chat_id, "\n".join(lines), keyboard)


def handle(con, user_id, chat_id, data, sessions):
    now = time.time()
    code = _my_country(con, user_id)

    if data == "al_menu":
        show_menu(con, user_id, chat_id)

    elif data == "al_create":
        if not code:
            bale.send(chat_id, "اول یه کشور بگیر.")
            return
        sessions[user_id] = {"flow": "al", "step": "name"}
        bale.send(chat_id, "اسم اتحادیه رو بنویس (۳ تا ۳۰ حرف).")

    elif data == "al_list":
        rows = con.execute("SELECT id, name FROM alliances").fetchall()
        if not rows:
            bale.send(chat_id, "هنوز اتحادیه‌ای ساخته نشده.")
            return
        bale.send(chat_id, "کدوم اتحادیه؟", [[{"text": r["name"], "callback_data": f"al_join:{r['id']}"}] for r in rows])

    elif data.startswith("al_join:"):
        if not code:
            bale.send(chat_id, "اول یه کشور بگیر.")
            return
        ok, msg, leader = alliance.request_join(con, user_id, int(data.split(":", 1)[1]), code)
        bale.send(chat_id, msg)
        if ok:
            _send_to(leader, f"درخواست عضویت {COUNTRIES[code]['name']} رسید.")

    elif data == "al_withdraw":
        sessions[user_id] = {"flow": "al", "step": "withdraw"}
        bale.send(chat_id, "چقدر از خزانه برداشت کنی؟ فقط عدد بنویس.")

    elif data == "al_loan":
        sessions[user_id] = {"flow": "al", "step": "loan_amount"}
        bale.send(chat_id, "چقدر وام می‌خوای؟ فقط عدد بنویس.")

    elif data == "al_rules":
        aid = alliance.alliance_of(con, code) if code else None
        if aid is None:
            return
        rows = []
        for key, label in alliance.RULE_LABELS.items():
            on = alliance.rule_on(con, aid, key)
            rows.append([{"text": f"{label}: {'روشن' if on else 'خاموش'}",
                          "callback_data": f"al_rule:{key}:{0 if on else 1}"}])
        bale.send(chat_id, "هر قانون رو با زدن دکمه روشن یا خاموش کن:", rows)

    elif data.startswith("al_rule:"):
        _, key, val = data.split(":")
        aid = alliance.alliance_of(con, code) if code else None
        ok, msg = alliance.set_rule(con, user_id, aid, key, val == "1")
        bale.send(chat_id, msg)

    elif data == "al_pending":
        aid = alliance.alliance_of(con, code) if code else None
        if aid is None:
            return
        joins = con.execute("SELECT * FROM join_requests WHERE alliance_id=? AND status='pending'", (aid,)).fetchall()
        loans = con.execute("SELECT * FROM loans WHERE alliance_id=? AND status='requested'", (aid,)).fetchall()
        if not joins and not loans:
            bale.send(chat_id, "درخواست معلقی نیست.")
            return
        for j in joins:
            bale.send(chat_id, f"عضویت {COUNTRIES[j['country']]['name']}؟",
                      [[{"text": "قبول", "callback_data": f"al_jdec:{j['id']}:1"},
                        {"text": "رد", "callback_data": f"al_jdec:{j['id']}:0"}]])
        for l in loans:
            bale.send(chat_id,
                      f"وام {round(l['amount'], 1)} برای {COUNTRIES[l['borrower']]['name']} "
                      f"با سود {l['rate']:g}٪ و مهلت {round(l['days'])} روز بازی؟",
                      [[{"text": "قبول", "callback_data": f"al_ldec:{l['id']}:1"},
                        {"text": "رد", "callback_data": f"al_ldec:{l['id']}:0"}]])

    elif data.startswith("al_jdec:"):
        _, rid, acc = data.split(":")
        ok, msg, owner = alliance.decide_join(con, user_id, int(rid), acc == "1")
        bale.send(chat_id, msg)
        if ok:
            _send_to(owner, msg)

    elif data.startswith("al_ldec:"):
        _, lid, acc = data.split(":")
        ok, msg, owner = alliance.decide_loan(con, user_id, int(lid), acc == "1")
        bale.send(chat_id, msg)
        if ok:
            _send_to(owner, msg)


def handle_text(con, user_id, chat_id, text, s, sessions):
    now = time.time()
    code = _my_country(con, user_id)
    step = s.get("step")

    if step == "name":
        sessions.pop(user_id, None)
        ok, msg, _ = alliance.create(con, user_id, text, code)
        bale.send(chat_id, msg)
        return

    try:
        value = float(text.replace(",", "."))
    except ValueError:
        bale.send(chat_id, "فقط عدد بفرست.")
        return

    if step == "withdraw":
        sessions.pop(user_id, None)
        ok, msg = alliance.withdraw(con, user_id, code, value)
        bale.send(chat_id, msg)
    elif step == "loan_amount":
        s["amount"] = value
        s["step"] = "loan_rate"
        sessions[user_id] = s
        bale.send(chat_id, "سود وام چند درصد باشه؟ (۰ تا ۵۰)")
    elif step == "loan_rate":
        s["rate"] = value
        s["step"] = "loan_days"
        sessions[user_id] = s
        bale.send(chat_id, "مهلت بازپرداخت چند روز بازی باشه؟ (۳۰ تا ۱۰۹۵)")
    elif step == "loan_days":
        sessions.pop(user_id, None)
        ok, msg, leader = alliance.request_loan(con, user_id, code, s["amount"], s["rate"], value)
        bale.send(chat_id, msg)
        if ok:
            _send_to(leader, f"درخواست وام از {COUNTRIES[code]['name']} رسید.")


=================================================================
FILE: ww2bot/bale.py
=================================================================
import requests

from config import BOT_TOKEN, POLL_TIMEOUT

# آدرس API بات بله. اگه داکیومنت فعلی فرق داشت، فقط همین خط عوض میشه
BASE_URL = f"https://tapi.bale.ai/bot{BOT_TOKEN}/"


def call(method, **params):
    response = requests.post(BASE_URL + method, json=params, timeout=POLL_TIMEOUT + 10)
    response.raise_for_status()
    data = response.json()
    return data.get("result")


def get_updates(offset=None):
    params = {"timeout": POLL_TIMEOUT}
    if offset is not None:
        params["offset"] = offset
    return call("getUpdates", **params) or []


def send(chat_id, text, keyboard=None):
    params = {"chat_id": chat_id, "text": text}
    if keyboard:
        params["reply_markup"] = {"inline_keyboard": keyboard}
    return call("sendMessage", **params)


def answer_callback(callback_id, text=""):
    return call("answerCallbackQuery", callback_query_id=callback_id, text=text)


=================================================================
FILE: ww2bot/climate.json
=================================================================
{"USSR": "cold"}


=================================================================
FILE: ww2bot/clock.py
=================================================================
from datetime import date, timedelta
from config import REAL_SECONDS_PER_GAME_YEAR, DAYS_PER_YEAR, GAME_START_DATE

# هر روز بازی چند ثانیه‌ی واقعیه
SECONDS_PER_GAME_DAY = REAL_SECONDS_PER_GAME_YEAR / DAYS_PER_YEAR

MONTHS_FA = [
    "ژانویه", "فوریه", "مارس", "آوریل", "مه", "ژوئن",
    "ژوئیه", "اوت", "سپتامبر", "اکتبر", "نوامبر", "دسامبر",
]

_EN_TO_FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa_digits(value) -> str:
    return str(value).translate(_EN_TO_FA)


def game_days_elapsed(real_start: float, real_now: float) -> float:
    return (real_now - real_start) / SECONDS_PER_GAME_DAY


def game_date(real_start: float, real_now: float) -> date:
    # کمی حاشیه تا خطای اعشاری روز رو خراب نکنه
    days = int(game_days_elapsed(real_start, real_now) + 1e-6)
    return date(*GAME_START_DATE) + timedelta(days=days)


def format_date_fa(d: date) -> str:
    """روز و سال به عدد فارسی، ماه به حروف میلادی"""
    return f"{fa_digits(d.day)} {MONTHS_FA[d.month - 1]} {fa_digits(d.year)}"


=================================================================
FILE: ww2bot/config.py
=================================================================
import os

# توکن بات بله از متغیر محیطی خونده میشه، توی کد نذار
BOT_TOKEN = os.environ.get("BALE_BOT_TOKEN", "")
DB_PATH = os.environ.get("WW2_DB", "game.db")

# تناسب زمان: ۱ سال بازی = ۱۸۰۰ ثانیه واقعی (نیم ساعت)
REAL_SECONDS_PER_GAME_YEAR = 1800
DAYS_PER_YEAR = 365

# تاریخ شروع: حمله‌ی آلمان به لهستان
GAME_START_DATE = (1939, 9, 1)

# فاصله‌ی بررسی بات برای پیام‌های جدید (ثانیه)
POLL_TIMEOUT = 25

# مهلت پاسخ به درخواست تبادل و قرارداد (ثانیه‌ی واقعی)
TRADE_DEADLINE_S = 7200
TREATY_DEADLINE_S = 7200

# آیدی بازیکن‌های ادمین (جدا با کاما)
ADMIN_IDS = {int(x) for x in os.environ.get("WW2_ADMINS", "").split(",") if x.strip().isdigit()}


=================================================================
FILE: ww2bot/data/climate.json
=================================================================
{
  "USSR": "cold",
  "CAN": "cold",
  "SWE": "cold",
  "FIN": "cold",
  "NOR": "cold",
  "MNG": "cold"
}

=================================================================
FILE: ww2bot/data/countries.json
=================================================================
{
  "GER": {
    "name": "آلمان",
    "population": 69000,
    "labor_pool": 30000,
    "budget": 500,
    "satisfaction": 55,
    "stock": {
      "iron": 200000,
      "coal": 300000,
      "crude_oil": 20000,
      "bauxite": 10000,
      "copper": 5000,
      "food": 60000,
      "steel": 15000,
      "gasoline": 8000,
      "aviation_fuel": 3000,
      "marine_fuel": 3000,
      "rubber": 2000,
      "cloth_material": 8000,
      "trucks": 6000,
      "cargo_ships": 120,
      "munitions": 20000,
      "trained_pilot": 2000,
      "trained_armor_crew": 1500,
      "trained_sailor": 800,
      "trained_submariner": 300,
      "scientists": 2000
    },
    "government": "nazi",
    "econ_system": "state"
  },
  "USSR": {
    "name": "شوروی",
    "population": 170000,
    "labor_pool": 80000,
    "budget": 800,
    "satisfaction": 50,
    "stock": {
      "iron": 300000,
      "coal": 400000,
      "crude_oil": 30000,
      "bauxite": 5000,
      "copper": 8000,
      "food": 150000,
      "steel": 12000,
      "gasoline": 9000,
      "aviation_fuel": 2000,
      "marine_fuel": 2000,
      "rubber": 1000,
      "cloth_material": 15000,
      "trucks": 12000,
      "cargo_ships": 150,
      "munitions": 30000,
      "trained_pilot": 3000,
      "trained_armor_crew": 2500,
      "trained_sailor": 1000,
      "trained_submariner": 300,
      "scientists": 1500
    },
    "government": "communist",
    "econ_system": "state"
  },
  "UK": {
    "name": "بریتانیا",
    "population": 47000,
    "labor_pool": 22000,
    "budget": 900,
    "satisfaction": 65,
    "stock": {
      "iron": 120000,
      "coal": 250000,
      "crude_oil": 5000,
      "bauxite": 2000,
      "copper": 4000,
      "food": 90000,
      "steel": 10000,
      "gasoline": 10000,
      "aviation_fuel": 4000,
      "marine_fuel": 6000,
      "rubber": 3000,
      "cloth_material": 9000,
      "trucks": 5000,
      "cargo_ships": 180,
      "munitions": 15000,
      "trained_pilot": 2500,
      "trained_armor_crew": 1000,
      "trained_sailor": 4000,
      "trained_submariner": 200,
      "scientists": 2500
    },
    "government": "constitutional_monarchy",
    "econ_system": "mixed"
  },
  "FRA": {
    "name": "فرانسه",
    "population": 41000,
    "labor_pool": 19000,
    "budget": 600,
    "satisfaction": 60,
    "stock": {
      "iron": 80000,
      "coal": 60000,
      "crude_oil": 2000,
      "bauxite": 3000,
      "copper": 3000,
      "food": 70000,
      "steel": 7000,
      "gasoline": 5000,
      "aviation_fuel": 2000,
      "marine_fuel": 3000,
      "rubber": 1500,
      "cloth_material": 7000,
      "trucks": 4000,
      "cargo_ships": 100,
      "munitions": 12000,
      "trained_pilot": 1500,
      "trained_armor_crew": 1200,
      "trained_sailor": 1500,
      "trained_submariner": 100,
      "scientists": 1200
    },
    "government": "democracy",
    "econ_system": "mixed"
  },
  "JPN": {
    "name": "ژاپن",
    "population": 71000,
    "labor_pool": 32000,
    "budget": 400,
    "satisfaction": 58,
    "stock": {
      "iron": 40000,
      "coal": 50000,
      "crude_oil": 3000,
      "bauxite": 500,
      "copper": 2000,
      "food": 50000,
      "steel": 4000,
      "gasoline": 3000,
      "aviation_fuel": 1500,
      "marine_fuel": 2500,
      "rubber": 800,
      "cloth_material": 6000,
      "trucks": 3000,
      "cargo_ships": 90,
      "munitions": 8000,
      "trained_pilot": 1200,
      "trained_armor_crew": 500,
      "trained_sailor": 1500,
      "trained_submariner": 200,
      "scientists": 800
    },
    "government": "semi_constitutional",
    "econ_system": "mixed"
  },
  "USA": {
    "name": "آمریکا",
    "population": 131000,
    "labor_pool": 60000,
    "budget": 1500,
    "satisfaction": 65,
    "stock": {
      "iron": 500000,
      "coal": 500000,
      "crude_oil": 300000,
      "bauxite": 20000,
      "copper": 30000,
      "food": 300000,
      "steel": 40000,
      "gasoline": 50000,
      "aviation_fuel": 10000,
      "marine_fuel": 15000,
      "rubber": 5000,
      "cloth_material": 30000,
      "trucks": 20000,
      "cargo_ships": 300,
      "munitions": 40000,
      "trained_pilot": 3000,
      "trained_armor_crew": 1000,
      "trained_sailor": 3000,
      "trained_submariner": 200,
      "scientists": 5000
    },
    "government": "democracy",
    "econ_system": "private"
  },
  "ITA": {
    "name": "ایتالیا",
    "population": 44000,
    "labor_pool": 19800,
    "budget": 220.0,
    "satisfaction": 55,
    "government": "fascist",
    "econ_system": "mixed",
    "stock": {
      "iron": 88000,
      "coal": 176000,
      "crude_oil": 4400.0,
      "bauxite": 8800.0,
      "copper": 13200.0,
      "food": 17600.0,
      "steel": 4400.0,
      "gasoline": 4400.0,
      "aviation_fuel": 1760.0,
      "marine_fuel": 1760.0,
      "rubber": 880.0,
      "cloth_material": 4400.0,
      "munitions": 13200.0,
      "trained_pilot": 880.0,
      "trained_armor_crew": 440.0,
      "trained_sailor": 440.0,
      "trained_submariner": 132.0,
      "trucks": 3520.0,
      "cargo_ships": 88.0,
      "scientists": 1320.0
    }
  },
  "CHN": {
    "name": "چین",
    "population": 450000,
    "labor_pool": 202500,
    "budget": 2250.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 900000,
      "coal": 1800000,
      "crude_oil": 45000.0,
      "bauxite": 90000.0,
      "copper": 135000.0,
      "food": 180000.0,
      "steel": 45000.0,
      "gasoline": 45000.0,
      "aviation_fuel": 18000.0,
      "marine_fuel": 18000.0,
      "rubber": 9000.0,
      "cloth_material": 45000.0,
      "munitions": 135000.0,
      "trained_pilot": 9000.0,
      "trained_armor_crew": 4500.0,
      "trained_sailor": 4500.0,
      "trained_submariner": 1350.0,
      "trucks": 36000.0,
      "cargo_ships": 900.0,
      "scientists": 13500.0
    }
  },
  "POL": {
    "name": "لهستان",
    "population": 34000,
    "labor_pool": 15300,
    "budget": 170.0,
    "satisfaction": 55,
    "government": "semi_constitutional",
    "econ_system": "mixed",
    "stock": {
      "iron": 68000,
      "coal": 136000,
      "crude_oil": 3400.0,
      "bauxite": 6800.0,
      "copper": 10200.0,
      "food": 13600.0,
      "steel": 3400.0,
      "gasoline": 3400.0,
      "aviation_fuel": 1360.0,
      "marine_fuel": 1360.0,
      "rubber": 680.0,
      "cloth_material": 3400.0,
      "munitions": 10200.0,
      "trained_pilot": 680.0,
      "trained_armor_crew": 340.0,
      "trained_sailor": 340.0,
      "trained_submariner": 102.0,
      "trucks": 2720.0,
      "cargo_ships": 68.0,
      "scientists": 1020.0
    }
  },
  "ROU": {
    "name": "رومانی",
    "population": 20000,
    "labor_pool": 9000,
    "budget": 100.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 40000,
      "coal": 80000,
      "crude_oil": 2000.0,
      "bauxite": 4000.0,
      "copper": 6000.0,
      "food": 8000.0,
      "steel": 2000.0,
      "gasoline": 2000.0,
      "aviation_fuel": 800.0,
      "marine_fuel": 800.0,
      "rubber": 400.0,
      "cloth_material": 2000.0,
      "munitions": 6000.0,
      "trained_pilot": 400.0,
      "trained_armor_crew": 200.0,
      "trained_sailor": 200.0,
      "trained_submariner": 60.0,
      "trucks": 1600.0,
      "cargo_ships": 40.0,
      "scientists": 600.0
    }
  },
  "HUN": {
    "name": "مجارستان",
    "population": 9000,
    "labor_pool": 4050,
    "budget": 45.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 18000,
      "coal": 36000,
      "crude_oil": 900.0,
      "bauxite": 1800.0,
      "copper": 2700.0,
      "food": 3600.0,
      "steel": 900.0,
      "gasoline": 900.0,
      "aviation_fuel": 360.0,
      "marine_fuel": 360.0,
      "rubber": 180.0,
      "cloth_material": 900.0,
      "munitions": 2700.0,
      "trained_pilot": 180.0,
      "trained_armor_crew": 90.0,
      "trained_sailor": 90.0,
      "trained_submariner": 27.0,
      "trucks": 720.0,
      "cargo_ships": 18.0,
      "scientists": 270.0
    }
  },
  "BUL": {
    "name": "بلغارستان",
    "population": 6000,
    "labor_pool": 2700,
    "budget": 30.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 12000,
      "coal": 24000,
      "crude_oil": 600.0,
      "bauxite": 1200.0,
      "copper": 1800.0,
      "food": 2400.0,
      "steel": 600.0,
      "gasoline": 600.0,
      "aviation_fuel": 240.0,
      "marine_fuel": 240.0,
      "rubber": 120.0,
      "cloth_material": 600.0,
      "munitions": 1800.0,
      "trained_pilot": 120.0,
      "trained_armor_crew": 60.0,
      "trained_sailor": 60.0,
      "trained_submariner": 18.0,
      "trucks": 480.0,
      "cargo_ships": 12.0,
      "scientists": 180.0
    }
  },
  "YUG": {
    "name": "یوگسلاوی",
    "population": 15000,
    "labor_pool": 6750,
    "budget": 75.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 30000,
      "coal": 60000,
      "crude_oil": 1500.0,
      "bauxite": 3000.0,
      "copper": 4500.0,
      "food": 6000.0,
      "steel": 1500.0,
      "gasoline": 1500.0,
      "aviation_fuel": 600.0,
      "marine_fuel": 600.0,
      "rubber": 300.0,
      "cloth_material": 1500.0,
      "munitions": 4500.0,
      "trained_pilot": 300.0,
      "trained_armor_crew": 150.0,
      "trained_sailor": 150.0,
      "trained_submariner": 45.0,
      "trucks": 1200.0,
      "cargo_ships": 30.0,
      "scientists": 450.0
    }
  },
  "GRE": {
    "name": "یونان",
    "population": 7000,
    "labor_pool": 3150,
    "budget": 35.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 14000,
      "coal": 28000,
      "crude_oil": 700.0,
      "bauxite": 1400.0,
      "copper": 2100.0,
      "food": 2800.0,
      "steel": 700.0,
      "gasoline": 700.0,
      "aviation_fuel": 280.0,
      "marine_fuel": 280.0,
      "rubber": 140.0,
      "cloth_material": 700.0,
      "munitions": 2100.0,
      "trained_pilot": 140.0,
      "trained_armor_crew": 70.0,
      "trained_sailor": 70.0,
      "trained_submariner": 21.0,
      "trucks": 560.0,
      "cargo_ships": 14.0,
      "scientists": 210.0
    }
  },
  "TUR": {
    "name": "ترکیه",
    "population": 17000,
    "labor_pool": 7650,
    "budget": 85.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "state",
    "stock": {
      "iron": 34000,
      "coal": 68000,
      "crude_oil": 1700.0,
      "bauxite": 3400.0,
      "copper": 5100.0,
      "food": 6800.0,
      "steel": 1700.0,
      "gasoline": 1700.0,
      "aviation_fuel": 680.0,
      "marine_fuel": 680.0,
      "rubber": 340.0,
      "cloth_material": 1700.0,
      "munitions": 5100.0,
      "trained_pilot": 340.0,
      "trained_armor_crew": 170.0,
      "trained_sailor": 170.0,
      "trained_submariner": 51.0,
      "trucks": 1360.0,
      "cargo_ships": 34.0,
      "scientists": 510.0
    }
  },
  "IRN": {
    "name": "ایران",
    "population": 15000,
    "labor_pool": 6750,
    "budget": 75.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "state",
    "stock": {
      "iron": 30000,
      "coal": 60000,
      "crude_oil": 1500.0,
      "bauxite": 3000.0,
      "copper": 4500.0,
      "food": 6000.0,
      "steel": 1500.0,
      "gasoline": 1500.0,
      "aviation_fuel": 600.0,
      "marine_fuel": 600.0,
      "rubber": 300.0,
      "cloth_material": 1500.0,
      "munitions": 4500.0,
      "trained_pilot": 300.0,
      "trained_armor_crew": 150.0,
      "trained_sailor": 150.0,
      "trained_submariner": 45.0,
      "trucks": 1200.0,
      "cargo_ships": 30.0,
      "scientists": 450.0
    }
  },
  "IRQ": {
    "name": "عراق",
    "population": 4500,
    "labor_pool": 2025,
    "budget": 22.5,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 9000,
      "coal": 18000,
      "crude_oil": 450.0,
      "bauxite": 900.0,
      "copper": 1350.0,
      "food": 1800.0,
      "steel": 450.0,
      "gasoline": 450.0,
      "aviation_fuel": 180.0,
      "marine_fuel": 180.0,
      "rubber": 90.0,
      "cloth_material": 450.0,
      "munitions": 1350.0,
      "trained_pilot": 90.0,
      "trained_armor_crew": 45.0,
      "trained_sailor": 45.0,
      "trained_submariner": 13.5,
      "trucks": 360.0,
      "cargo_ships": 9.0,
      "scientists": 135.0
    }
  },
  "AFG": {
    "name": "افغانستان",
    "population": 8000,
    "labor_pool": 3600,
    "budget": 40.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 16000,
      "coal": 32000,
      "crude_oil": 800.0,
      "bauxite": 1600.0,
      "copper": 2400.0,
      "food": 3200.0,
      "steel": 800.0,
      "gasoline": 800.0,
      "aviation_fuel": 320.0,
      "marine_fuel": 320.0,
      "rubber": 160.0,
      "cloth_material": 800.0,
      "munitions": 2400.0,
      "trained_pilot": 160.0,
      "trained_armor_crew": 80.0,
      "trained_sailor": 80.0,
      "trained_submariner": 24.0,
      "trucks": 640.0,
      "cargo_ships": 16.0,
      "scientists": 240.0
    }
  },
  "SAU": {
    "name": "عربستان سعودی",
    "population": 4000,
    "labor_pool": 1800,
    "budget": 20.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 8000,
      "coal": 16000,
      "crude_oil": 400.0,
      "bauxite": 800.0,
      "copper": 1200.0,
      "food": 1600.0,
      "steel": 400.0,
      "gasoline": 400.0,
      "aviation_fuel": 160.0,
      "marine_fuel": 160.0,
      "rubber": 80.0,
      "cloth_material": 400.0,
      "munitions": 1200.0,
      "trained_pilot": 80.0,
      "trained_armor_crew": 40.0,
      "trained_sailor": 40.0,
      "trained_submariner": 12.0,
      "trucks": 320.0,
      "cargo_ships": 8.0,
      "scientists": 120.0
    }
  },
  "EGY": {
    "name": "مصر",
    "population": 16000,
    "labor_pool": 7200,
    "budget": 80.0,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 32000,
      "coal": 64000,
      "crude_oil": 1600.0,
      "bauxite": 3200.0,
      "copper": 4800.0,
      "food": 6400.0,
      "steel": 1600.0,
      "gasoline": 1600.0,
      "aviation_fuel": 640.0,
      "marine_fuel": 640.0,
      "rubber": 320.0,
      "cloth_material": 1600.0,
      "munitions": 4800.0,
      "trained_pilot": 320.0,
      "trained_armor_crew": 160.0,
      "trained_sailor": 160.0,
      "trained_submariner": 48.0,
      "trucks": 1280.0,
      "cargo_ships": 32.0,
      "scientists": 480.0
    }
  },
  "ZAF": {
    "name": "آفریقای جنوبی",
    "population": 10000,
    "labor_pool": 4500,
    "budget": 50.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 20000,
      "coal": 40000,
      "crude_oil": 1000.0,
      "bauxite": 2000.0,
      "copper": 3000.0,
      "food": 4000.0,
      "steel": 1000.0,
      "gasoline": 1000.0,
      "aviation_fuel": 400.0,
      "marine_fuel": 400.0,
      "rubber": 200.0,
      "cloth_material": 1000.0,
      "munitions": 3000.0,
      "trained_pilot": 200.0,
      "trained_armor_crew": 100.0,
      "trained_sailor": 100.0,
      "trained_submariner": 30.0,
      "trucks": 800.0,
      "cargo_ships": 20.0,
      "scientists": 300.0
    }
  },
  "CAN": {
    "name": "کانادا",
    "population": 11000,
    "labor_pool": 4950,
    "budget": 55.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 22000,
      "coal": 44000,
      "crude_oil": 1100.0,
      "bauxite": 2200.0,
      "copper": 3300.0,
      "food": 4400.0,
      "steel": 1100.0,
      "gasoline": 1100.0,
      "aviation_fuel": 440.0,
      "marine_fuel": 440.0,
      "rubber": 220.0,
      "cloth_material": 1100.0,
      "munitions": 3300.0,
      "trained_pilot": 220.0,
      "trained_armor_crew": 110.0,
      "trained_sailor": 110.0,
      "trained_submariner": 33.0,
      "trucks": 880.0,
      "cargo_ships": 22.0,
      "scientists": 330.0
    }
  },
  "AUS": {
    "name": "استرالیا",
    "population": 7000,
    "labor_pool": 3150,
    "budget": 35.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 14000,
      "coal": 28000,
      "crude_oil": 700.0,
      "bauxite": 1400.0,
      "copper": 2100.0,
      "food": 2800.0,
      "steel": 700.0,
      "gasoline": 700.0,
      "aviation_fuel": 280.0,
      "marine_fuel": 280.0,
      "rubber": 140.0,
      "cloth_material": 700.0,
      "munitions": 2100.0,
      "trained_pilot": 140.0,
      "trained_armor_crew": 70.0,
      "trained_sailor": 70.0,
      "trained_submariner": 21.0,
      "trucks": 560.0,
      "cargo_ships": 14.0,
      "scientists": 210.0
    }
  },
  "NZL": {
    "name": "نیوزیلند",
    "population": 1700,
    "labor_pool": 765,
    "budget": 8.5,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 3400,
      "coal": 6800,
      "crude_oil": 170.0,
      "bauxite": 340.0,
      "copper": 510.0,
      "food": 680.0,
      "steel": 170.0,
      "gasoline": 170.0,
      "aviation_fuel": 68.0,
      "marine_fuel": 68.0,
      "rubber": 34.0,
      "cloth_material": 170.0,
      "munitions": 510.0,
      "trained_pilot": 34.0,
      "trained_armor_crew": 17.0,
      "trained_sailor": 17.0,
      "trained_submariner": 5.1,
      "trucks": 136.0,
      "cargo_ships": 3.4,
      "scientists": 51.0
    }
  },
  "BRA": {
    "name": "برزیل",
    "population": 42000,
    "labor_pool": 18900,
    "budget": 210.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 84000,
      "coal": 168000,
      "crude_oil": 4200.0,
      "bauxite": 8400.0,
      "copper": 12600.0,
      "food": 16800.0,
      "steel": 4200.0,
      "gasoline": 4200.0,
      "aviation_fuel": 1680.0,
      "marine_fuel": 1680.0,
      "rubber": 840.0,
      "cloth_material": 4200.0,
      "munitions": 12600.0,
      "trained_pilot": 840.0,
      "trained_armor_crew": 420.0,
      "trained_sailor": 420.0,
      "trained_submariner": 126.0,
      "trucks": 3360.0,
      "cargo_ships": 84.0,
      "scientists": 1260.0
    }
  },
  "ARG": {
    "name": "آرژانتین",
    "population": 12000,
    "labor_pool": 5400,
    "budget": 60.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 24000,
      "coal": 48000,
      "crude_oil": 1200.0,
      "bauxite": 2400.0,
      "copper": 3600.0,
      "food": 4800.0,
      "steel": 1200.0,
      "gasoline": 1200.0,
      "aviation_fuel": 480.0,
      "marine_fuel": 480.0,
      "rubber": 240.0,
      "cloth_material": 1200.0,
      "munitions": 3600.0,
      "trained_pilot": 240.0,
      "trained_armor_crew": 120.0,
      "trained_sailor": 120.0,
      "trained_submariner": 36.0,
      "trucks": 960.0,
      "cargo_ships": 24.0,
      "scientists": 360.0
    }
  },
  "CHL": {
    "name": "شیلی",
    "population": 5000,
    "labor_pool": 2250,
    "budget": 25.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 10000,
      "coal": 20000,
      "crude_oil": 500.0,
      "bauxite": 1000.0,
      "copper": 1500.0,
      "food": 2000.0,
      "steel": 500.0,
      "gasoline": 500.0,
      "aviation_fuel": 200.0,
      "marine_fuel": 200.0,
      "rubber": 100.0,
      "cloth_material": 500.0,
      "munitions": 1500.0,
      "trained_pilot": 100.0,
      "trained_armor_crew": 50.0,
      "trained_sailor": 50.0,
      "trained_submariner": 15.0,
      "trucks": 400.0,
      "cargo_ships": 10.0,
      "scientists": 150.0
    }
  },
  "MEX": {
    "name": "مکزیک",
    "population": 19000,
    "labor_pool": 8550,
    "budget": 95.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 38000,
      "coal": 76000,
      "crude_oil": 1900.0,
      "bauxite": 3800.0,
      "copper": 5700.0,
      "food": 7600.0,
      "steel": 1900.0,
      "gasoline": 1900.0,
      "aviation_fuel": 760.0,
      "marine_fuel": 760.0,
      "rubber": 380.0,
      "cloth_material": 1900.0,
      "munitions": 5700.0,
      "trained_pilot": 380.0,
      "trained_armor_crew": 190.0,
      "trained_sailor": 190.0,
      "trained_submariner": 57.0,
      "trucks": 1520.0,
      "cargo_ships": 38.0,
      "scientists": 570.0
    }
  },
  "COL": {
    "name": "کلمبیا",
    "population": 8000,
    "labor_pool": 3600,
    "budget": 40.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 16000,
      "coal": 32000,
      "crude_oil": 800.0,
      "bauxite": 1600.0,
      "copper": 2400.0,
      "food": 3200.0,
      "steel": 800.0,
      "gasoline": 800.0,
      "aviation_fuel": 320.0,
      "marine_fuel": 320.0,
      "rubber": 160.0,
      "cloth_material": 800.0,
      "munitions": 2400.0,
      "trained_pilot": 160.0,
      "trained_armor_crew": 80.0,
      "trained_sailor": 80.0,
      "trained_submariner": 24.0,
      "trucks": 640.0,
      "cargo_ships": 16.0,
      "scientists": 240.0
    }
  },
  "PER": {
    "name": "پرو",
    "population": 7000,
    "labor_pool": 3150,
    "budget": 35.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 14000,
      "coal": 28000,
      "crude_oil": 700.0,
      "bauxite": 1400.0,
      "copper": 2100.0,
      "food": 2800.0,
      "steel": 700.0,
      "gasoline": 700.0,
      "aviation_fuel": 280.0,
      "marine_fuel": 280.0,
      "rubber": 140.0,
      "cloth_material": 700.0,
      "munitions": 2100.0,
      "trained_pilot": 140.0,
      "trained_armor_crew": 70.0,
      "trained_sailor": 70.0,
      "trained_submariner": 21.0,
      "trucks": 560.0,
      "cargo_ships": 14.0,
      "scientists": 210.0
    }
  },
  "VEN": {
    "name": "ونزوئلا",
    "population": 3500,
    "labor_pool": 1575,
    "budget": 17.5,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 7000,
      "coal": 14000,
      "crude_oil": 350.0,
      "bauxite": 700.0,
      "copper": 1050.0,
      "food": 1400.0,
      "steel": 350.0,
      "gasoline": 350.0,
      "aviation_fuel": 140.0,
      "marine_fuel": 140.0,
      "rubber": 70.0,
      "cloth_material": 350.0,
      "munitions": 1050.0,
      "trained_pilot": 70.0,
      "trained_armor_crew": 35.0,
      "trained_sailor": 35.0,
      "trained_submariner": 10.5,
      "trucks": 280.0,
      "cargo_ships": 7.0,
      "scientists": 105.0
    }
  },
  "CUB": {
    "name": "کوبا",
    "population": 4000,
    "labor_pool": 1800,
    "budget": 20.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 8000,
      "coal": 16000,
      "crude_oil": 400.0,
      "bauxite": 800.0,
      "copper": 1200.0,
      "food": 1600.0,
      "steel": 400.0,
      "gasoline": 400.0,
      "aviation_fuel": 160.0,
      "marine_fuel": 160.0,
      "rubber": 80.0,
      "cloth_material": 400.0,
      "munitions": 1200.0,
      "trained_pilot": 80.0,
      "trained_armor_crew": 40.0,
      "trained_sailor": 40.0,
      "trained_submariner": 12.0,
      "trucks": 320.0,
      "cargo_ships": 8.0,
      "scientists": 120.0
    }
  },
  "EGY": {
    "name": "مصر",
    "population": 16000,
    "labor_pool": 7200,
    "budget": 80.0,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 32000,
      "coal": 64000,
      "crude_oil": 1600.0,
      "bauxite": 3200.0,
      "copper": 4800.0,
      "food": 6400.0,
      "steel": 1600.0,
      "gasoline": 1600.0,
      "aviation_fuel": 640.0,
      "marine_fuel": 640.0,
      "rubber": 320.0,
      "cloth_material": 1600.0,
      "munitions": 4800.0,
      "trained_pilot": 320.0,
      "trained_armor_crew": 160.0,
      "trained_sailor": 160.0,
      "trained_submariner": 48.0,
      "trucks": 1280.0,
      "cargo_ships": 32.0,
      "scientists": 480.0
    }
  },
  "ZAF": {
    "name": "آفریقای جنوبی",
    "population": 10000,
    "labor_pool": 4500,
    "budget": 50.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 20000,
      "coal": 40000,
      "crude_oil": 1000.0,
      "bauxite": 2000.0,
      "copper": 3000.0,
      "food": 4000.0,
      "steel": 1000.0,
      "gasoline": 1000.0,
      "aviation_fuel": 400.0,
      "marine_fuel": 400.0,
      "rubber": 200.0,
      "cloth_material": 1000.0,
      "munitions": 3000.0,
      "trained_pilot": 200.0,
      "trained_armor_crew": 100.0,
      "trained_sailor": 100.0,
      "trained_submariner": 30.0,
      "trucks": 800.0,
      "cargo_ships": 20.0,
      "scientists": 300.0
    }
  },
  "CAN": {
    "name": "کانادا",
    "population": 11000,
    "labor_pool": 4950,
    "budget": 55.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 22000,
      "coal": 44000,
      "crude_oil": 1100.0,
      "bauxite": 2200.0,
      "copper": 3300.0,
      "food": 4400.0,
      "steel": 1100.0,
      "gasoline": 1100.0,
      "aviation_fuel": 440.0,
      "marine_fuel": 440.0,
      "rubber": 220.0,
      "cloth_material": 1100.0,
      "munitions": 3300.0,
      "trained_pilot": 220.0,
      "trained_armor_crew": 110.0,
      "trained_sailor": 110.0,
      "trained_submariner": 33.0,
      "trucks": 880.0,
      "cargo_ships": 22.0,
      "scientists": 330.0
    }
  },
  "AUS": {
    "name": "استرالیا",
    "population": 7000,
    "labor_pool": 3150,
    "budget": 35.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 14000,
      "coal": 28000,
      "crude_oil": 700.0,
      "bauxite": 1400.0,
      "copper": 2100.0,
      "food": 2800.0,
      "steel": 700.0,
      "gasoline": 700.0,
      "aviation_fuel": 280.0,
      "marine_fuel": 280.0,
      "rubber": 140.0,
      "cloth_material": 700.0,
      "munitions": 2100.0,
      "trained_pilot": 140.0,
      "trained_armor_crew": 70.0,
      "trained_sailor": 70.0,
      "trained_submariner": 21.0,
      "trucks": 560.0,
      "cargo_ships": 14.0,
      "scientists": 210.0
    }
  },
  "NZL": {
    "name": "نیوزیلند",
    "population": 1700,
    "labor_pool": 765,
    "budget": 8.5,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 3400,
      "coal": 6800,
      "crude_oil": 170.0,
      "bauxite": 340.0,
      "copper": 510.0,
      "food": 680.0,
      "steel": 170.0,
      "gasoline": 170.0,
      "aviation_fuel": 68.0,
      "marine_fuel": 68.0,
      "rubber": 34.0,
      "cloth_material": 170.0,
      "munitions": 510.0,
      "trained_pilot": 34.0,
      "trained_armor_crew": 17.0,
      "trained_sailor": 17.0,
      "trained_submariner": 5.1,
      "trucks": 136.0,
      "cargo_ships": 3.4,
      "scientists": 51.0
    }
  },
  "BRA": {
    "name": "برزیل",
    "population": 42000,
    "labor_pool": 18900,
    "budget": 210.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 84000,
      "coal": 168000,
      "crude_oil": 4200.0,
      "bauxite": 8400.0,
      "copper": 12600.0,
      "food": 16800.0,
      "steel": 4200.0,
      "gasoline": 4200.0,
      "aviation_fuel": 1680.0,
      "marine_fuel": 1680.0,
      "rubber": 840.0,
      "cloth_material": 4200.0,
      "munitions": 12600.0,
      "trained_pilot": 840.0,
      "trained_armor_crew": 420.0,
      "trained_sailor": 420.0,
      "trained_submariner": 126.0,
      "trucks": 3360.0,
      "cargo_ships": 84.0,
      "scientists": 1260.0
    }
  },
  "ARG": {
    "name": "آرژانتین",
    "population": 12000,
    "labor_pool": 5400,
    "budget": 60.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 24000,
      "coal": 48000,
      "crude_oil": 1200.0,
      "bauxite": 2400.0,
      "copper": 3600.0,
      "food": 4800.0,
      "steel": 1200.0,
      "gasoline": 1200.0,
      "aviation_fuel": 480.0,
      "marine_fuel": 480.0,
      "rubber": 240.0,
      "cloth_material": 1200.0,
      "munitions": 3600.0,
      "trained_pilot": 240.0,
      "trained_armor_crew": 120.0,
      "trained_sailor": 120.0,
      "trained_submariner": 36.0,
      "trucks": 960.0,
      "cargo_ships": 24.0,
      "scientists": 360.0
    }
  },
  "CHL": {
    "name": "شیلی",
    "population": 5000,
    "labor_pool": 2250,
    "budget": 25.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 10000,
      "coal": 20000,
      "crude_oil": 500.0,
      "bauxite": 1000.0,
      "copper": 1500.0,
      "food": 2000.0,
      "steel": 500.0,
      "gasoline": 500.0,
      "aviation_fuel": 200.0,
      "marine_fuel": 200.0,
      "rubber": 100.0,
      "cloth_material": 500.0,
      "munitions": 1500.0,
      "trained_pilot": 100.0,
      "trained_armor_crew": 50.0,
      "trained_sailor": 50.0,
      "trained_submariner": 15.0,
      "trucks": 400.0,
      "cargo_ships": 10.0,
      "scientists": 150.0
    }
  },
  "MEX": {
    "name": "مکزیک",
    "population": 19000,
    "labor_pool": 8550,
    "budget": 95.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 38000,
      "coal": 76000,
      "crude_oil": 1900.0,
      "bauxite": 3800.0,
      "copper": 5700.0,
      "food": 7600.0,
      "steel": 1900.0,
      "gasoline": 1900.0,
      "aviation_fuel": 760.0,
      "marine_fuel": 760.0,
      "rubber": 380.0,
      "cloth_material": 1900.0,
      "munitions": 5700.0,
      "trained_pilot": 380.0,
      "trained_armor_crew": 190.0,
      "trained_sailor": 190.0,
      "trained_submariner": 57.0,
      "trucks": 1520.0,
      "cargo_ships": 38.0,
      "scientists": 570.0
    }
  },
  "COL": {
    "name": "کلمبیا",
    "population": 8000,
    "labor_pool": 3600,
    "budget": 40.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 16000,
      "coal": 32000,
      "crude_oil": 800.0,
      "bauxite": 1600.0,
      "copper": 2400.0,
      "food": 3200.0,
      "steel": 800.0,
      "gasoline": 800.0,
      "aviation_fuel": 320.0,
      "marine_fuel": 320.0,
      "rubber": 160.0,
      "cloth_material": 800.0,
      "munitions": 2400.0,
      "trained_pilot": 160.0,
      "trained_armor_crew": 80.0,
      "trained_sailor": 80.0,
      "trained_submariner": 24.0,
      "trucks": 640.0,
      "cargo_ships": 16.0,
      "scientists": 240.0
    }
  },
  "PER": {
    "name": "پرو",
    "population": 7000,
    "labor_pool": 3150,
    "budget": 35.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 14000,
      "coal": 28000,
      "crude_oil": 700.0,
      "bauxite": 1400.0,
      "copper": 2100.0,
      "food": 2800.0,
      "steel": 700.0,
      "gasoline": 700.0,
      "aviation_fuel": 280.0,
      "marine_fuel": 280.0,
      "rubber": 140.0,
      "cloth_material": 700.0,
      "munitions": 2100.0,
      "trained_pilot": 140.0,
      "trained_armor_crew": 70.0,
      "trained_sailor": 70.0,
      "trained_submariner": 21.0,
      "trucks": 560.0,
      "cargo_ships": 14.0,
      "scientists": 210.0
    }
  },
  "VEN": {
    "name": "ونزوئلا",
    "population": 3500,
    "labor_pool": 1575,
    "budget": 17.5,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 7000,
      "coal": 14000,
      "crude_oil": 350.0,
      "bauxite": 700.0,
      "copper": 1050.0,
      "food": 1400.0,
      "steel": 350.0,
      "gasoline": 350.0,
      "aviation_fuel": 140.0,
      "marine_fuel": 140.0,
      "rubber": 70.0,
      "cloth_material": 350.0,
      "munitions": 1050.0,
      "trained_pilot": 70.0,
      "trained_armor_crew": 35.0,
      "trained_sailor": 35.0,
      "trained_submariner": 10.5,
      "trucks": 280.0,
      "cargo_ships": 7.0,
      "scientists": 105.0
    }
  },
  "CUB": {
    "name": "کوبا",
    "population": 4000,
    "labor_pool": 1800,
    "budget": 20.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 8000,
      "coal": 16000,
      "crude_oil": 400.0,
      "bauxite": 800.0,
      "copper": 1200.0,
      "food": 1600.0,
      "steel": 400.0,
      "gasoline": 400.0,
      "aviation_fuel": 160.0,
      "marine_fuel": 160.0,
      "rubber": 80.0,
      "cloth_material": 400.0,
      "munitions": 1200.0,
      "trained_pilot": 80.0,
      "trained_armor_crew": 40.0,
      "trained_sailor": 40.0,
      "trained_submariner": 12.0,
      "trucks": 320.0,
      "cargo_ships": 8.0,
      "scientists": 120.0
    }
  },
  "SWE": {
    "name": "سوئد",
    "population": 6000,
    "labor_pool": 2700,
    "budget": 30.0,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 12000,
      "coal": 24000,
      "crude_oil": 600.0,
      "bauxite": 1200.0,
      "copper": 1800.0,
      "food": 2400.0,
      "steel": 600.0,
      "gasoline": 600.0,
      "aviation_fuel": 240.0,
      "marine_fuel": 240.0,
      "rubber": 120.0,
      "cloth_material": 600.0,
      "munitions": 1800.0,
      "trained_pilot": 120.0,
      "trained_armor_crew": 60.0,
      "trained_sailor": 60.0,
      "trained_submariner": 18.0,
      "trucks": 480.0,
      "cargo_ships": 12.0,
      "scientists": 180.0
    }
  },
  "NOR": {
    "name": "نروژ",
    "population": 3000,
    "labor_pool": 1350,
    "budget": 15.0,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 6000,
      "coal": 12000,
      "crude_oil": 300.0,
      "bauxite": 600.0,
      "copper": 900.0,
      "food": 1200.0,
      "steel": 300.0,
      "gasoline": 300.0,
      "aviation_fuel": 120.0,
      "marine_fuel": 120.0,
      "rubber": 60.0,
      "cloth_material": 300.0,
      "munitions": 900.0,
      "trained_pilot": 60.0,
      "trained_armor_crew": 30.0,
      "trained_sailor": 30.0,
      "trained_submariner": 9.0,
      "trucks": 240.0,
      "cargo_ships": 6.0,
      "scientists": 90.0
    }
  },
  "DNK": {
    "name": "دانمارک",
    "population": 3800,
    "labor_pool": 1710,
    "budget": 19.0,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 7600,
      "coal": 15200,
      "crude_oil": 380.0,
      "bauxite": 760.0,
      "copper": 1140.0,
      "food": 1520.0,
      "steel": 380.0,
      "gasoline": 380.0,
      "aviation_fuel": 152.0,
      "marine_fuel": 152.0,
      "rubber": 76.0,
      "cloth_material": 380.0,
      "munitions": 1140.0,
      "trained_pilot": 76.0,
      "trained_armor_crew": 38.0,
      "trained_sailor": 38.0,
      "trained_submariner": 11.4,
      "trucks": 304.0,
      "cargo_ships": 7.6,
      "scientists": 114.0
    }
  },
  "FIN": {
    "name": "فنلاند",
    "population": 3700,
    "labor_pool": 1665,
    "budget": 18.5,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 7400,
      "coal": 14800,
      "crude_oil": 370.0,
      "bauxite": 740.0,
      "copper": 1110.0,
      "food": 1480.0,
      "steel": 370.0,
      "gasoline": 370.0,
      "aviation_fuel": 148.0,
      "marine_fuel": 148.0,
      "rubber": 74.0,
      "cloth_material": 370.0,
      "munitions": 1110.0,
      "trained_pilot": 74.0,
      "trained_armor_crew": 37.0,
      "trained_sailor": 37.0,
      "trained_submariner": 11.1,
      "trucks": 296.0,
      "cargo_ships": 7.4,
      "scientists": 111.0
    }
  },
  "NLD": {
    "name": "هلند",
    "population": 8600,
    "labor_pool": 3870,
    "budget": 43.0,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 17200,
      "coal": 34400,
      "crude_oil": 860.0,
      "bauxite": 1720.0,
      "copper": 2580.0,
      "food": 3440.0,
      "steel": 860.0,
      "gasoline": 860.0,
      "aviation_fuel": 344.0,
      "marine_fuel": 344.0,
      "rubber": 172.0,
      "cloth_material": 860.0,
      "munitions": 2580.0,
      "trained_pilot": 172.0,
      "trained_armor_crew": 86.0,
      "trained_sailor": 86.0,
      "trained_submariner": 25.8,
      "trucks": 688.0,
      "cargo_ships": 17.2,
      "scientists": 258.0
    }
  },
  "BEL": {
    "name": "بلژیک",
    "population": 8300,
    "labor_pool": 3735,
    "budget": 41.5,
    "satisfaction": 55,
    "government": "constitutional_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 16600,
      "coal": 33200,
      "crude_oil": 830.0,
      "bauxite": 1660.0,
      "copper": 2490.0,
      "food": 3320.0,
      "steel": 830.0,
      "gasoline": 830.0,
      "aviation_fuel": 332.0,
      "marine_fuel": 332.0,
      "rubber": 166.0,
      "cloth_material": 830.0,
      "munitions": 2490.0,
      "trained_pilot": 166.0,
      "trained_armor_crew": 83.0,
      "trained_sailor": 83.0,
      "trained_submariner": 24.9,
      "trucks": 664.0,
      "cargo_ships": 16.6,
      "scientists": 249.0
    }
  },
  "CHE": {
    "name": "سوئیس",
    "population": 4200,
    "labor_pool": 1890,
    "budget": 21.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 8400,
      "coal": 16800,
      "crude_oil": 420.0,
      "bauxite": 840.0,
      "copper": 1260.0,
      "food": 1680.0,
      "steel": 420.0,
      "gasoline": 420.0,
      "aviation_fuel": 168.0,
      "marine_fuel": 168.0,
      "rubber": 84.0,
      "cloth_material": 420.0,
      "munitions": 1260.0,
      "trained_pilot": 84.0,
      "trained_armor_crew": 42.0,
      "trained_sailor": 42.0,
      "trained_submariner": 12.6,
      "trucks": 336.0,
      "cargo_ships": 8.4,
      "scientists": 126.0
    }
  },
  "IRL": {
    "name": "ایرلند",
    "population": 3000,
    "labor_pool": 1350,
    "budget": 15.0,
    "satisfaction": 55,
    "government": "democracy",
    "econ_system": "mixed",
    "stock": {
      "iron": 6000,
      "coal": 12000,
      "crude_oil": 300.0,
      "bauxite": 600.0,
      "copper": 900.0,
      "food": 1200.0,
      "steel": 300.0,
      "gasoline": 300.0,
      "aviation_fuel": 120.0,
      "marine_fuel": 120.0,
      "rubber": 60.0,
      "cloth_material": 300.0,
      "munitions": 900.0,
      "trained_pilot": 60.0,
      "trained_armor_crew": 30.0,
      "trained_sailor": 30.0,
      "trained_submariner": 9.0,
      "trucks": 240.0,
      "cargo_ships": 6.0,
      "scientists": 90.0
    }
  },
  "PRT": {
    "name": "پرتغال",
    "population": 7000,
    "labor_pool": 3150,
    "budget": 35.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 14000,
      "coal": 28000,
      "crude_oil": 700.0,
      "bauxite": 1400.0,
      "copper": 2100.0,
      "food": 2800.0,
      "steel": 700.0,
      "gasoline": 700.0,
      "aviation_fuel": 280.0,
      "marine_fuel": 280.0,
      "rubber": 140.0,
      "cloth_material": 700.0,
      "munitions": 2100.0,
      "trained_pilot": 140.0,
      "trained_armor_crew": 70.0,
      "trained_sailor": 70.0,
      "trained_submariner": 21.0,
      "trucks": 560.0,
      "cargo_ships": 14.0,
      "scientists": 210.0
    }
  },
  "ESP": {
    "name": "اسپانیا",
    "population": 25000,
    "labor_pool": 11250,
    "budget": 125.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "state",
    "stock": {
      "iron": 50000,
      "coal": 100000,
      "crude_oil": 2500.0,
      "bauxite": 5000.0,
      "copper": 7500.0,
      "food": 10000.0,
      "steel": 2500.0,
      "gasoline": 2500.0,
      "aviation_fuel": 1000.0,
      "marine_fuel": 1000.0,
      "rubber": 500.0,
      "cloth_material": 2500.0,
      "munitions": 7500.0,
      "trained_pilot": 500.0,
      "trained_armor_crew": 250.0,
      "trained_sailor": 250.0,
      "trained_submariner": 75.0,
      "trucks": 2000.0,
      "cargo_ships": 50.0,
      "scientists": 750.0
    }
  },
  "LTU": {
    "name": "لیتوانی",
    "population": 2800,
    "labor_pool": 1260,
    "budget": 14.0,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 5600,
      "coal": 11200,
      "crude_oil": 280.0,
      "bauxite": 560.0,
      "copper": 840.0,
      "food": 1120.0,
      "steel": 280.0,
      "gasoline": 280.0,
      "aviation_fuel": 112.0,
      "marine_fuel": 112.0,
      "rubber": 56.0,
      "cloth_material": 280.0,
      "munitions": 840.0,
      "trained_pilot": 56.0,
      "trained_armor_crew": 28.0,
      "trained_sailor": 28.0,
      "trained_submariner": 8.4,
      "trucks": 224.0,
      "cargo_ships": 5.6,
      "scientists": 84.0
    }
  },
  "LVA": {
    "name": "لتونی",
    "population": 1900,
    "labor_pool": 855,
    "budget": 9.5,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 3800,
      "coal": 7600,
      "crude_oil": 190.0,
      "bauxite": 380.0,
      "copper": 570.0,
      "food": 760.0,
      "steel": 190.0,
      "gasoline": 190.0,
      "aviation_fuel": 76.0,
      "marine_fuel": 76.0,
      "rubber": 38.0,
      "cloth_material": 190.0,
      "munitions": 570.0,
      "trained_pilot": 38.0,
      "trained_armor_crew": 19.0,
      "trained_sailor": 19.0,
      "trained_submariner": 5.7,
      "trucks": 152.0,
      "cargo_ships": 3.8,
      "scientists": 57.0
    }
  },
  "EST": {
    "name": "استونی",
    "population": 1100,
    "labor_pool": 495,
    "budget": 5.5,
    "satisfaction": 55,
    "government": "one_party",
    "econ_system": "mixed",
    "stock": {
      "iron": 2200,
      "coal": 4400,
      "crude_oil": 110.0,
      "bauxite": 220.0,
      "copper": 330.0,
      "food": 440.0,
      "steel": 110.0,
      "gasoline": 110.0,
      "aviation_fuel": 44.0,
      "marine_fuel": 44.0,
      "rubber": 22.0,
      "cloth_material": 110.0,
      "munitions": 330.0,
      "trained_pilot": 22.0,
      "trained_armor_crew": 11.0,
      "trained_sailor": 11.0,
      "trained_submariner": 3.3,
      "trucks": 88.0,
      "cargo_ships": 2.2,
      "scientists": 33.0
    }
  },
  "THA": {
    "name": "تایلند",
    "population": 15000,
    "labor_pool": 6750,
    "budget": 75.0,
    "satisfaction": 55,
    "government": "absolute_monarchy",
    "econ_system": "mixed",
    "stock": {
      "iron": 30000,
      "coal": 60000,
      "crude_oil": 1500.0,
      "bauxite": 3000.0,
      "copper": 4500.0,
      "food": 6000.0,
      "steel": 1500.0,
      "gasoline": 1500.0,
      "aviation_fuel": 600.0,
      "marine_fuel": 600.0,
      "rubber": 300.0,
      "cloth_material": 1500.0,
      "munitions": 4500.0,
      "trained_pilot": 300.0,
      "trained_armor_crew": 150.0,
      "trained_sailor": 150.0,
      "trained_submariner": 45.0,
      "trucks": 1200.0,
      "cargo_ships": 30.0,
      "scientists": 450.0
    }
  },
  "MNG": {
    "name": "مغولستان",
    "population": 800,
    "labor_pool": 360,
    "budget": 4.0,
    "satisfaction": 55,
    "government": "communist",
    "econ_system": "state",
    "stock": {
      "iron": 1600,
      "coal": 3200,
      "crude_oil": 80.0,
      "bauxite": 160.0,
      "copper": 240.0,
      "food": 320.0,
      "steel": 80.0,
      "gasoline": 80.0,
      "aviation_fuel": 32.0,
      "marine_fuel": 32.0,
      "rubber": 16.0,
      "cloth_material": 80.0,
      "munitions": 240.0,
      "trained_pilot": 16.0,
      "trained_armor_crew": 8.0,
      "trained_sailor": 8.0,
      "trained_submariner": 2.4,
      "trucks": 64.0,
      "cargo_ships": 1.6,
      "scientists": 24.0
    }
  }
}

=================================================================
FILE: ww2bot/data/factories.json
=================================================================
{
  "farm": {
    "name": "مزرعه‌ی بزرگ",
    "workers": 20000,
    "build_days": 365,
    "cost_budget": 20,
    "inputs": {},
    "output": {
      "food": 35.0
    }
  },
  "steel_small": {
    "name": "کارگاه فولاد کوچک",
    "workers": 300,
    "build_days": 270,
    "cost_budget": 5,
    "inputs": {
      "iron": 1.0,
      "coal": 0.5
    },
    "output": {
      "steel": 0.6
    }
  },
  "steel_large": {
    "name": "کارخونه‌ی فولاد بزرگ",
    "workers": 1500,
    "build_days": 730,
    "cost_budget": 40,
    "inputs": {
      "iron": 2.0,
      "coal": 1.0
    },
    "output": {
      "steel": 1.5
    }
  },
  "refinery": {
    "name": "پالایشگاه نفت",
    "workers": 1200,
    "build_days": 730,
    "cost_budget": 35,
    "inputs": {
      "crude_oil": 3.0
    },
    "output": {
      "gasoline": 1.5,
      "aviation_fuel": 0.5,
      "marine_fuel": 0.5
    }
  },
  "consumer_goods": {
    "name": "کارخونه‌ی کالای مصرفی",
    "workers": 800,
    "build_days": 365,
    "cost_budget": 15,
    "inputs": {
      "steel": 0.2,
      "cloth_material": 0.5
    },
    "output": {
      "consumer_goods": 1.0
    }
  },
  "armor_factory": {
    "name": "کارخونه‌ی زرهی",
    "workers": 2000,
    "build_days": 730,
    "cost_budget": 60,
    "inputs": {},
    "output": {}
  },
  "aircraft_factory": {
    "name": "کارخونه‌ی هوانوردی",
    "workers": 1500,
    "build_days": 730,
    "cost_budget": 60,
    "inputs": {},
    "output": {}
  },
  "shipyard": {
    "name": "کشتی‌سازی",
    "workers": 2000,
    "build_days": 900,
    "cost_budget": 70,
    "inputs": {},
    "output": {}
  },
  "university": {
    "name": "دانشگاه",
    "workers": 500,
    "build_days": 1095,
    "cost_budget": 40,
    "inputs": {},
    "output": {
      "scientists": 0.5
    }
  },
  "mine": {
    "name": "معدن",
    "workers": 1000,
    "build_days": 365,
    "cost_budget": 25,
    "inputs": {},
    "output": {},
    "mine_rate": 1.0
  }
}

=================================================================
FILE: ww2bot/data/geography.json
=================================================================
{
  "land": [
    [
      "GER",
      "FRA",
      10
    ],
    [
      "GER",
      "USSR",
      10
    ],
    [
      "GER",
      "POL",
      5
    ],
    [
      "POL",
      "USSR",
      5
    ],
    [
      "GER",
      "NLD",
      8
    ],
    [
      "GER",
      "BEL",
      8
    ],
    [
      "FRA",
      "BEL",
      8
    ],
    [
      "NLD",
      "BEL",
      5
    ],
    [
      "FRA",
      "ESP",
      10
    ],
    [
      "FRA",
      "ITA",
      10
    ],
    [
      "ITA",
      "CHE",
      8
    ],
    [
      "FRA",
      "CHE",
      8
    ],
    [
      "ROU",
      "HUN",
      5
    ],
    [
      "HUN",
      "YUG",
      6
    ],
    [
      "ROU",
      "BUL",
      6
    ],
    [
      "YUG",
      "GRE",
      8
    ],
    [
      "BUL",
      "GRE",
      8
    ],
    [
      "ROU",
      "USSR",
      10
    ],
    [
      "TUR",
      "GRE",
      12
    ],
    [
      "TUR",
      "BUL",
      8
    ],
    [
      "IRN",
      "TUR",
      15
    ],
    [
      "IRN",
      "IRQ",
      10
    ],
    [
      "IRN",
      "AFG",
      15
    ],
    [
      "IRN",
      "USSR",
      15
    ],
    [
      "IRQ",
      "TUR",
      12
    ],
    [
      "SAU",
      "IRQ",
      10
    ],
    [
      "EGY",
      "SAU",
      15
    ],
    [
      "USA",
      "CAN",
      5
    ],
    [
      "USA",
      "MEX",
      10
    ],
    [
      "ARG",
      "BRA",
      15
    ],
    [
      "ARG",
      "CHL",
      15
    ],
    [
      "COL",
      "VEN",
      8
    ],
    [
      "PER",
      "COL",
      10
    ],
    [
      "PER",
      "CHL",
      15
    ],
    [
      "CHN",
      "USSR",
      25
    ],
    [
      "CHN",
      "MNG",
      8
    ],
    [
      "MNG",
      "USSR",
      10
    ],
    [
      "AFG",
      "CHN",
      20
    ],
    [
      "AFG",
      "USSR",
      20
    ],
    [
      "SWE",
      "NOR",
      6
    ],
    [
      "FIN",
      "USSR",
      10
    ],
    [
      "FIN",
      "SWE",
      8
    ],
    [
      "DNK",
      "GER",
      8
    ]
  ],
  "sea": [
    [
      "UK",
      "FRA",
      30
    ],
    [
      "UK",
      "GER",
      40
    ],
    [
      "UK",
      "USA",
      60
    ],
    [
      "FRA",
      "USA",
      70
    ],
    [
      "JPN",
      "USA",
      120
    ],
    [
      "JPN",
      "USSR",
      90
    ],
    [
      "UK",
      "USSR",
      120
    ],
    [
      "USA",
      "USSR",
      150
    ],
    [
      "UK",
      "ITA",
      35
    ],
    [
      "GRE",
      "ITA",
      25
    ],
    [
      "EGY",
      "ITA",
      30
    ],
    [
      "UK",
      "NLD",
      15
    ],
    [
      "UK",
      "BEL",
      15
    ],
    [
      "UK",
      "DNK",
      25
    ],
    [
      "UK",
      "NOR",
      35
    ],
    [
      "UK",
      "SWE",
      50
    ],
    [
      "GER",
      "DNK",
      20
    ],
    [
      "GER",
      "SWE",
      35
    ],
    [
      "GER",
      "FIN",
      45
    ],
    [
      "UK",
      "IRL",
      15
    ],
    [
      "UK",
      "PRT",
      40
    ],
    [
      "FRA",
      "PRT",
      35
    ],
    [
      "FRA",
      "ESP",
      20
    ],
    [
      "UK",
      "ESP",
      40
    ],
    [
      "GER",
      "LTU",
      30
    ],
    [
      "GER",
      "LVA",
      35
    ],
    [
      "GER",
      "EST",
      40
    ],
    [
      "UK",
      "ZAF",
      70
    ],
    [
      "UK",
      "CAN",
      50
    ],
    [
      "USA",
      "ZAF",
      80
    ],
    [
      "BRA",
      "ZAF",
      60
    ],
    [
      "BRA",
      "USA",
      50
    ],
    [
      "COL",
      "USA",
      40
    ],
    [
      "CUB",
      "USA",
      30
    ],
    [
      "VEN",
      "CUB",
      25
    ],
    [
      "JPN",
      "AUS",
      80
    ],
    [
      "JPN",
      "NZL",
      90
    ],
    [
      "USA",
      "AUS",
      110
    ],
    [
      "JPN",
      "CHN",
      30
    ],
    [
      "JPN",
      "THA",
      40
    ],
    [
      "UK",
      "EGY",
      45
    ],
    [
      "UK",
      "GRE",
      35
    ],
    [
      "UK",
      "TUR",
      50
    ],
    [
      "UK",
      "IRN",
      60
    ],
    [
      "UK",
      "SAU",
      60
    ],
    [
      "USA",
      "ARG",
      60
    ],
    [
      "USA",
      "CHL",
      70
    ],
    [
      "USA",
      "PER",
      60
    ],
    [
      "ZAF",
      "AUS",
      60
    ],
    [
      "ZAF",
      "NZL",
      70
    ]
  ]
}

=================================================================
FILE: ww2bot/data/government.json
=================================================================
{
  "government": {
    "nazi": {"label": "نازیسم", "sat": 8, "army": 0.15, "prod": 0.05, "protest": 0.7, "tax": 1.0, "party": "single"},
    "fascist": {"label": "فاشیسم", "sat": 5, "army": 0.10, "prod": 0.03, "protest": 0.8, "tax": 1.0, "party": "single"},
    "imperialist": {"label": "امپریالیسم", "sat": 0, "army": 0.05, "prod": 0.0, "protest": 1.0, "tax": 1.05, "party": "multi"},
    "communist": {"label": "کمونیسم", "sat": 3, "army": 0.0, "prod": 0.05, "protest": 0.8, "tax": 0.95, "party": "single"},
    "absolute_monarchy": {"label": "پادشاهی مطلقه", "sat": -2, "army": 0.0, "prod": 0.0, "protest": 1.2, "tax": 1.0, "party": "none"},
    "constitutional_monarchy": {"label": "پادشاهی مشروطه", "sat": 5, "army": 0.0, "prod": 0.0, "protest": 0.9, "tax": 1.0, "party": "multi"},
    "semi_constitutional": {"label": "پادشاهی نیمه‌مشروطه", "sat": 2, "army": 0.03, "prod": 0.0, "protest": 1.0, "tax": 1.0, "party": "multi"},
    "democracy": {"label": "دموکراسی با احزاب آزاد", "sat": 8, "army": -0.05, "prod": 0.0, "protest": 1.2, "tax": 1.0, "party": "multi"},
    "one_party": {"label": "تک‌حزبی", "sat": 0, "army": 0.05, "prod": 0.02, "protest": 0.6, "tax": 1.0, "party": "single"}
  },
  "econ": {
    "state": {"label": "دولتی", "prod": 0.95, "tax": 1.0, "unemp_mult": 0.8},
    "mixed": {"label": "نیمه‌دولتی", "prod": 1.0, "tax": 1.0, "unemp_mult": 1.0},
    "private": {"label": "خصوصی", "prod": 1.08, "tax": 1.2, "unemp_mult": 1.3}
  },
  "conscription": {
    "none": {"label": "بدون سربازی", "rate": 0.0, "sat": 0.0},
    "voluntary": {"label": "سربازی اختیاری", "rate": 0.00005, "sat": 0.0},
    "compulsory": {"label": "سربازی اجباری", "rate": 0.0002, "sat": -0.2}
  },
  "migration": {
    "open": {"label": "مهاجرت باز", "rate_good": 0.0001, "rate_bad": 0.0},
    "limited": {"label": "مهاجرت محدود", "rate_good": 0.0, "rate_bad": 0.0},
    "closed": {"label": "مهاجرت بسته", "rate_good": 0.0, "rate_bad": -0.00005}
  }
}


=================================================================
FILE: ww2bot/data/reserves.json
=================================================================
{
  "GER": {
    "crude_oil": [
      0.05,
      30000
    ],
    "coal": [
      0.8,
      800000
    ],
    "iron": [
      0.7,
      500000
    ],
    "bauxite": [
      0.1,
      20000
    ],
    "copper": [
      0.2,
      30000
    ]
  },
  "USSR": {
    "crude_oil": [
      0.6,
      300000
    ],
    "coal": [
      0.9,
      900000
    ],
    "iron": [
      0.9,
      900000
    ],
    "bauxite": [
      0.3,
      60000
    ],
    "copper": [
      0.7,
      100000
    ],
    "nickel": [
      0.6,
      40000
    ],
    "wheat": [
      0.8,
      500000
    ]
  },
  "UK": {
    "coal": [
      0.7,
      500000
    ],
    "iron": [
      0.4,
      150000
    ],
    "crude_oil": [
      0.05,
      10000
    ]
  },
  "FRA": {
    "iron": [
      0.4,
      120000
    ],
    "coal": [
      0.4,
      100000
    ],
    "crude_oil": [
      0.05,
      8000
    ],
    "bauxite": [
      0.2,
      20000
    ]
  },
  "JPN": {
    "coal": [
      0.3,
      60000
    ],
    "copper": [
      0.1,
      10000
    ],
    "rice": [
      0.5,
      200000
    ],
    "crude_oil": [
      0.01,
      2000
    ]
  },
  "USA": {
    "crude_oil": [
      0.9,
      800000
    ],
    "coal": [
      0.9,
      1000000
    ],
    "iron": [
      0.8,
      700000
    ],
    "copper": [
      0.8,
      100000
    ],
    "bauxite": [
      0.5,
      80000
    ],
    "cotton": [
      0.9,
      500000
    ],
    "wheat": [
      0.9,
      1000000
    ],
    "nickel": [
      0.1,
      5000
    ],
    "rubber_raw": [
      0.02,
      2000
    ]
  }
}

=================================================================
FILE: ww2bot/data/resources.json
=================================================================
{
  "iron": "آهن",
  "coal": "زغال‌سنگ",
  "crude_oil": "نفت خام",
  "bauxite": "بوکسیت",
  "copper": "مس",
  "nickel": "نیکل",
  "tungsten": "تنگستن",
  "rubber_raw": "کائوچو",
  "cotton": "پنبه",
  "wheat": "گندم",
  "rice": "برنج",
  "meat": "گوشت",
  "wood": "چوب",
  "food": "غذا",
  "steel": "فولاد",
  "aluminium": "آلومینیوم",
  "gasoline": "بنزین",
  "aviation_fuel": "سوخت هوانوردی",
  "marine_fuel": "سوخت دریایی",
  "rubber": "لاستیک",
  "cloth_material": "پارچه",
  "consumer_goods": "کالای مصرفی",
  "trucks": "کامیون",
  "cargo_ships": "کشتی باری",
  "munitions": "مهمات",
  "trained_pilot": "خلبان آموزش‌دیده",
  "trained_armor_crew": "خدمه‌ی زرهی آموزش‌دیده",
  "trained_sailor": "ملوان آموزش‌دیده",
  "trained_submariner": "زیردریایی‌چی آموزش‌دیده",
  "scientists": "دانشمند"
}

=================================================================
FILE: ww2bot/data/tech.json
=================================================================
{
  "engine_1": {
    "name": "موتور پایه",
    "days": 365,
    "scientists": 20,
    "cost": 30,
    "requires": []
  },
  "armor_1": {
    "name": "زره‌ی پایه",
    "days": 365,
    "scientists": 20,
    "cost": 30,
    "requires": [
      "engine_1"
    ]
  },
  "aviation_1": {
    "name": "هوانوردی پایه",
    "days": 365,
    "scientists": 25,
    "cost": 35,
    "requires": [
      "engine_1"
    ]
  },
  "naval_1": {
    "name": "کشتی‌سازی پایه",
    "days": 365,
    "scientists": 20,
    "cost": 30,
    "requires": [
      "engine_1"
    ]
  },
  "submarine_1": {
    "name": "زیردریایی پایه",
    "days": 365,
    "scientists": 20,
    "cost": 30,
    "requires": [
      "naval_1"
    ]
  },
  "radar_1": {
    "name": "رادار",
    "days": 540,
    "scientists": 40,
    "cost": 50,
    "requires": [
      "aviation_1"
    ]
  },
  "jet_engine": {
    "name": "موتور جت",
    "days": 1095,
    "scientists": 100,
    "cost": 120,
    "requires": [
      "aviation_1"
    ]
  },
  "mining_1": {
    "name": "اکتشاف معدن",
    "days": 365,
    "scientists": 15,
    "cost": 25,
    "requires": [
      "engine_1"
    ]
  },
  "cryptography_1": {
    "name": "رمزنگاری",
    "days": 540,
    "scientists": 40,
    "cost": 50,
    "requires": []
  }
}

=================================================================
FILE: ww2bot/data/transport.json
=================================================================
{
  "land": {
    "label": "کامیون",
    "vehicle": "trucks",
    "capacity": 50,
    "fuel": "gasoline",
    "fuel_rate": 0.01
  },
  "sea": {
    "label": "کشتی باری",
    "vehicle": "cargo_ships",
    "capacity": 2000,
    "fuel": "marine_fuel",
    "fuel_rate": 0.005
  }
}


=================================================================
FILE: ww2bot/data/units.json
=================================================================
{
  "infantry": {
    "name": "پیاده‌نظام",
    "build_days": 60,
    "factory": null,
    "cost": {
      "steel": 2,
      "munitions": 5
    },
    "crew": {},
    "manpower": 200,
    "strength": 200,
    "quality": 1.0,
    "speed": "land",
    "fuel": "gasoline",
    "fuel_per_day": 0.02
  },
  "tank": {
    "name": "تانک",
    "build_days": 180,
    "factory": "armor_factory",
    "cost": {
      "steel": 15,
      "gasoline": 5,
      "munitions": 10
    },
    "crew": {
      "trained_armor_crew": 5
    },
    "manpower": 10,
    "strength": 10,
    "quality": 4.0,
    "speed": "land",
    "fuel": "gasoline",
    "fuel_per_day": 0.5,
    "tech": "armor_1"
  },
  "fighter": {
    "name": "جنگنده",
    "build_days": 240,
    "factory": "aircraft_factory",
    "cost": {
      "aluminium": 10,
      "aviation_fuel": 5,
      "munitions": 5
    },
    "crew": {
      "trained_pilot": 2
    },
    "manpower": 5,
    "strength": 5,
    "quality": 3.0,
    "speed": "air",
    "fuel": "aviation_fuel",
    "fuel_per_day": 0.3,
    "tech": "aviation_1"
  },
  "warship": {
    "name": "ناو جنگی",
    "build_days": 540,
    "factory": "shipyard",
    "cost": {
      "steel": 50,
      "marine_fuel": 10,
      "munitions": 10
    },
    "crew": {
      "trained_sailor": 50
    },
    "manpower": 50,
    "strength": 2,
    "quality": 5.0,
    "speed": "sea",
    "fuel": "marine_fuel",
    "fuel_per_day": 1.0,
    "tech": "naval_1"
  },
  "submarine": {
    "name": "زیردریایی",
    "build_days": 300,
    "factory": "shipyard",
    "cost": {
      "steel": 20,
      "marine_fuel": 5
    },
    "crew": {
      "trained_submariner": 10
    },
    "manpower": 20,
    "strength": 2,
    "quality": 3.0,
    "speed": "sea",
    "fuel": "marine_fuel",
    "fuel_per_day": 0.5,
    "tech": "submarine_1"
  }
}

=================================================================
FILE: ww2bot/db.py
=================================================================
import sqlite3

from config import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (
    k TEXT PRIMARY KEY,
    v TEXT
);
CREATE TABLE IF NOT EXISTS countries (
    code TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    owner_id INTEGER,
    satisfaction REAL NOT NULL,
    population INTEGER NOT NULL,
    labor_pool INTEGER NOT NULL,
    budget REAL NOT NULL,
    controller TEXT,                       -- کشور کنترل‌کننده (NULL یعنی خودش)
    mode TEXT NOT NULL DEFAULT 'free',     -- free / independent / occupied / colony / puppet / annexed
    resistance REAL NOT NULL DEFAULT 0,
    policy TEXT NOT NULL DEFAULT 'rights', -- rights / extract / repress / food_cut
    original_owner INTEGER,
    tax_rate REAL NOT NULL DEFAULT 0.25,
    wage_level REAL NOT NULL DEFAULT 1.0,
    econ_system TEXT NOT NULL DEFAULT 'mixed',
    government TEXT NOT NULL DEFAULT 'democracy',
    conscription TEXT NOT NULL DEFAULT 'voluntary',
    migration TEXT NOT NULL DEFAULT 'limited',
    protest REAL NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS country_tech (
    country TEXT NOT NULL,
    tech TEXT NOT NULL,
    PRIMARY KEY (country, tech)
);
CREATE TABLE IF NOT EXISTS research_queue (
    country TEXT PRIMARY KEY,
    tech TEXT NOT NULL,
    days_left REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS surveys (
    country TEXT NOT NULL,
    resource TEXT NOT NULL,
    days_left REAL NOT NULL,
    PRIMARY KEY (country, resource)
);
CREATE TABLE IF NOT EXISTS deposits (
    country TEXT NOT NULL,
    resource TEXT NOT NULL,
    remaining REAL NOT NULL,
    PRIMARY KEY (country, resource)
);
CREATE TABLE IF NOT EXISTS spies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT NOT NULL,
    target TEXT NOT NULL,
    status TEXT NOT NULL,      -- travelling / done / caught
    arrive_real REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS alliances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    leader_user INTEGER NOT NULL,
    treasury REAL NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS alliance_members (
    alliance_id INTEGER NOT NULL,
    country TEXT PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS alliance_rules (
    alliance_id INTEGER NOT NULL,
    key TEXT NOT NULL,
    enabled INTEGER NOT NULL,
    PRIMARY KEY (alliance_id, key)
);
CREATE TABLE IF NOT EXISTS join_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    alliance_id INTEGER NOT NULL,
    country TEXT NOT NULL,
    status TEXT NOT NULL       -- pending / accepted / rejected
);
CREATE TABLE IF NOT EXISTS loans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    alliance_id INTEGER NOT NULL,
    borrower TEXT NOT NULL,
    amount REAL NOT NULL,
    rate REAL NOT NULL,
    days REAL NOT NULL,
    remaining REAL NOT NULL,
    total REAL NOT NULL,
    status TEXT NOT NULL       -- requested / active / repaid / rejected / defaulted
);
CREATE TABLE IF NOT EXISTS alliance_wars (
    alliance_id INTEGER NOT NULL,
    enemy TEXT NOT NULL,
    PRIMARY KEY (alliance_id, enemy)
);
CREATE TABLE IF NOT EXISTS reputation (
    country TEXT PRIMARY KEY,
    infamy REAL NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS stock (
    country TEXT NOT NULL,
    resource TEXT NOT NULL,
    amount REAL NOT NULL,
    PRIMARY KEY (country, resource)
);
CREATE TABLE IF NOT EXISTS factories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT NOT NULL,
    kind TEXT NOT NULL,
    status TEXT NOT NULL,      -- building / operational
    days_left REAL NOT NULL,
    workers INTEGER NOT NULL,
    resource TEXT
);
CREATE TABLE IF NOT EXISTS treaties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    party_a TEXT NOT NULL,
    party_b TEXT NOT NULL,
    kind TEXT NOT NULL,
    status TEXT NOT NULL,      -- proposed / active / rejected / expired / ended
    proposer INTEGER NOT NULL,
    duration_s REAL NOT NULL,
    deadline_real REAL NOT NULL,
    active_until REAL
);
CREATE TABLE IF NOT EXISTS trades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    proposer_country TEXT NOT NULL,
    target_country TEXT NOT NULL,
    offer_res TEXT NOT NULL,
    offer_amt REAL NOT NULL,
    want_res TEXT NOT NULL,
    want_amt REAL NOT NULL,
    status TEXT NOT NULL,      -- pending / accepted / rejected / expired / failed
    deadline_real REAL NOT NULL,
    created_by INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS shipments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender TEXT NOT NULL,
    receiver TEXT NOT NULL,
    resource TEXT NOT NULL,
    amount REAL NOT NULL,
    arrive_real REAL NOT NULL,
    status TEXT NOT NULL,      -- in_transit / arrived
    unit_id INTEGER
);
CREATE TABLE IF NOT EXISTS units (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    country TEXT NOT NULL,
    kind TEXT NOT NULL,
    strength REAL NOT NULL,
    status TEXT NOT NULL,      -- building / idle / moving / dead
    days_left REAL NOT NULL DEFAULT 0,
    location TEXT NOT NULL,
    dest TEXT,
    arrive_real REAL,
    supply REAL NOT NULL DEFAULT 100
);
"""


def connect() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


=================================================================
FILE: ww2bot/diplomacy.py
=================================================================
from config import TREATY_DEADLINE_S
from economy import owner_of

TREATY_KINDS = {
    "non_aggression": "عدم تعرض",
    "military_transit": "استفاده‌ی نظامی از مرز",
    "export_transit": "استفاده از مرز برای صادرات",
}


def propose(con, user_id, from_code, to_code, kind, hours, now):
    if owner_of(con, from_code) != user_id:
        return None, "این کشور مال تو نیست"
    if owner_of(con, to_code) is None:
        return None, "کشور طرف مقابل بازیکن نداره، نمی‌شه قرارداد بست"
    if from_code == to_code:
        return None, "نمی‌شه با خودت قرارداد بذاری"
    if hours <= 0:
        return None, "مدت قرارداد باید بیشتر از صفر باشه"
    cur = con.execute(
        "INSERT INTO treaties (party_a, party_b, kind, status, proposer, duration_s, deadline_real, active_until)"
        " VALUES (?, ?, ?, 'proposed', ?, ?, ?, NULL)",
        (from_code, to_code, kind, user_id, hours * 3600, now + TREATY_DEADLINE_S),
    )
    con.commit()
    return cur.lastrowid, None


def get_treaty(con, treaty_id):
    return con.execute("SELECT * FROM treaties WHERE id=?", (treaty_id,)).fetchone()


def accept(con, treaty_id, user_id, now):
    t = get_treaty(con, treaty_id)
    if t is None or t["status"] != "proposed":
        return False, "این قرارداد دیگه معتبر نیست"
    if owner_of(con, t["party_b"]) != user_id:
        return False, "این پیشنهاد برای تو نیست"
    if now > t["deadline_real"]:
        con.execute("UPDATE treaties SET status='expired' WHERE id=?", (treaty_id,))
        con.commit()
        return False, "مهلت پاسخ تموم شده"
    con.execute(
        "UPDATE treaties SET status='active', active_until=? WHERE id=?",
        (now + t["duration_s"], treaty_id),
    )
    con.commit()
    return True, "قرارداد امضا شد"


def reject(con, treaty_id, user_id):
    t = get_treaty(con, treaty_id)
    if t is None or t["status"] != "proposed":
        return False, "این قرارداد دیگه معتبر نیست"
    if owner_of(con, t["party_b"]) != user_id:
        return False, "این پیشنهاد برای تو نیست"
    con.execute("UPDATE treaties SET status='rejected' WHERE id=?", (treaty_id,))
    con.commit()
    return True, "قرارداد رد شد"


def has_active(con, a, b, kind, now):
    row = con.execute(
        "SELECT 1 FROM treaties WHERE status='active' AND kind=? AND active_until>?"
        " AND ((party_a=? AND party_b=?) OR (party_a=? AND party_b=?))",
        (kind, now, a, b, b, a),
    ).fetchone()
    return row is not None


def update_states(con, now):
    """قرارداهای منقضی و تموم‌شده رو به‌روز می‌کنه. خروجی: لیست پیام‌ها برای بازیکن‌ها"""
    messages = []
    for t in con.execute("SELECT * FROM treaties WHERE status='proposed' AND deadline_real<?", (now,)).fetchall():
        con.execute("UPDATE treaties SET status='expired' WHERE id=?", (t["id"],))
        messages.append((t["proposer"], f"پیشنهاد قرارداد #{t['id']} منقضی شد."))
    for t in con.execute("SELECT * FROM treaties WHERE status='active' AND active_until<=?", (now,)).fetchall():
        con.execute("UPDATE treaties SET status='ended' WHERE id=?", (t["id"],))
        for side in (t["party_a"], t["party_b"]):
            owner = owner_of(con, side)
            if owner:
                messages.append((owner, f"قرارداد #{t['id']} تموم شد."))
    con.commit()
    return messages


=================================================================
FILE: ww2bot/domestic.py
=================================================================
from economy import COUNTRIES, GOV, owner_of

GOVERNMENTS = GOV["government"]
ECON = GOV["econ"]
CONSCRIPTION = GOV["conscription"]
MIGRATION = GOV["migration"]

TAX_RANGE = (0.05, 0.6)
WAGE_RANGE = (0.5, 1.5)
INCOME_PER_PERSON_PER_DAY = 0.0015   # درآمد مالیاتی روزانه به ازای هر نفر و هر واحد مالیات
WAGE_PER_PERSON_PER_DAY = 0.0003     # هزینه‌ی دستمزد روزانه به ازای هر نفر
PROTEST_THRESHOLD = 100.0
PROTEST_CRACKDOWN_COST = 15.0
GOV_CHANGE_COST = 20.0
GOV_CHANGE_SAT_HIT = 10.0
GOV_CHANGE_PROTEST = 20.0
WORKER_SHARE_OF_NEW_PEOPLE = 0.45


def _working(con, code):
    row = con.execute(
        "SELECT COALESCE(SUM(workers),0) AS w FROM factories WHERE country=? AND status='operational'", (code,)
    ).fetchone()
    return row["w"]


def advance(con, now, days):
    msgs = []
    if not days or days <= 0:
        return msgs

    for row in con.execute("SELECT * FROM countries").fetchall():
        code = row["code"]
        gov = GOVERNMENTS[row["government"]]
        econ = ECON[row["econ_system"]]
        conscription = CONSCRIPTION[row["conscription"]]
        migration = MIGRATION[row["migration"]]
        pop = row["population"]
        labor = row["labor_pool"]
        budget = row["budget"]
        sat = row["satisfaction"]
        protest = row["protest"]

        unemployed = max(0, labor - _working(con, code))
        unemp_ratio = unemployed / labor if labor else 0.0

        # مالیات و دستمزد
        income = pop * row["tax_rate"] * INCOME_PER_PERSON_PER_DAY * econ["tax"] * gov["tax"] * days
        wages = pop * row["wage_level"] * WAGE_PER_PERSON_PER_DAY * days
        budget += income - wages

        # اثر روی رضایت
        drift = gov["sat"] * 0.02
        drift -= (row["tax_rate"] - 0.25) * 0.5
        drift += (row["wage_level"] - 1.0) * 0.3
        drift -= unemp_ratio * econ["unemp_mult"] * 0.5
        drift += conscription["sat"]
        sat = max(0.0, min(100.0, sat + drift * days))

        # سربازی: نیروی تازه به نیروی کار و ارتش اضافه می‌شه
        labor += pop * conscription["rate"] * days

        # مهاجرت
        rate = migration["rate_good"] if sat > 55 else migration["rate_bad"]
        delta = round(pop * rate * days)
        if delta:
            pop += delta
            labor += delta * WORKER_SHARE_OF_NEW_PEOPLE

        # اعتراض
        growth = max(0.0, 50.0 - sat) * 0.05 + unemp_ratio * 1.0
        growth *= gov["protest"]
        if sat > 60:
            growth -= 1.0
        protest = max(0.0, min(PROTEST_THRESHOLD, protest + growth * days))

        owner = owner_of(con, code)
        if protest >= PROTEST_THRESHOLD:
            budget -= PROTEST_CRACKDOWN_COST
            protest = 60.0
            sat = max(0.0, sat - 5)
            if owner:
                msgs.append((owner, f"اعتراض بزرگی در {COUNTRIES[code]['name']} شد. برای سرکوبش {PROTEST_CRACKDOWN_COST:g} واحد بودجه خرج شد."))

        con.execute(
            "UPDATE countries SET budget=?, satisfaction=?, population=?, labor_pool=?, protest=? WHERE code=?",
            (budget, sat, int(round(pop)), int(round(labor)), protest, code),
        )
    con.commit()
    return msgs


def order_setting(con, user_id, code, key, value):
    if owner_of(con, code) != user_id:
        return False, "این کشور مال تو نیست"
    if key in ("tax_rate", "wage_level"):
        lo, hi = TAX_RANGE if key == "tax_rate" else WAGE_RANGE
        try:
            v = float(value)
        except ValueError:
            return False, "عدد معتبر بفرست"
        if not lo <= v <= hi:
            return False, f"باید بین {lo} و {hi} باشه"
        con.execute(f"UPDATE countries SET {key}=? WHERE code=?", (v, code))
    elif key == "conscription" and value in CONSCRIPTION:
        con.execute("UPDATE countries SET conscription=? WHERE code=?", (value, code))
    elif key == "migration" and value in MIGRATION:
        con.execute("UPDATE countries SET migration=? WHERE code=?", (value, code))
    elif key == "econ_system" and value in ECON:
        con.execute("UPDATE countries SET econ_system=? WHERE code=?", (value, code))
    else:
        return False, "این تنظیم معتبر نیست"
    con.commit()
    return True, "تنظیم ذخیره شد. اثرش از روزهای بعد دیده می‌شه."


def order_government(con, user_id, code, gov_key, now):
    row = con.execute("SELECT * FROM countries WHERE code=?", (code,)).fetchone()
    if owner_of(con, code) != user_id:
        return False, "این کشور مال تو نیست"
    if gov_key not in GOVERNMENTS:
        return False, "این حکومت وجود نداره"
    if row["government"] == gov_key:
        return False, "همین الان همین حکومته"
    if row["budget"] < GOV_CHANGE_COST:
        return False, "بودجه‌ی تغییر حکومت رو نداری"
    con.execute(
        "UPDATE countries SET government=?, budget=budget-?, satisfaction=MAX(0, satisfaction-?),"
        " protest=MIN(100, protest+?) WHERE code=?",
        (gov_key, GOV_CHANGE_COST, GOV_CHANGE_SAT_HIT, GOV_CHANGE_PROTEST, code),
    )
    con.commit()
    return True, f"حکومت به «{GOVERNMENTS[gov_key]['label']}» تغییر کرد. مردم بی‌ثبات شدن."


=================================================================
FILE: ww2bot/domestic_ui.py
=================================================================
import bale
import economy
from domestic import CONSCRIPTION, ECON, GOVERNMENTS, MIGRATION
from economy import COUNTRIES


def _my_country(con, user_id):
    row = con.execute("SELECT code FROM countries WHERE owner_id=?", (user_id,)).fetchone()
    return row["code"] if row else None


def _rows(items):
    return [items[i:i + 2] for i in range(0, len(items), 2)]


def handle(con, user_id, chat_id, data):
    code = _my_country(con, user_id)
    if not code:
        bale.send(chat_id, "اول یه کشور بگیر.")
        return
    if data == "dm_menu":
        row = con.execute("SELECT * FROM countries WHERE code=?", (code,)).fetchone()
        lines = [
            f"🏛️ داخلی {COUNTRIES[code]['name']}",
            f"حکومت: {GOVERNMENTS[row['government']]['label']}",
            f"نظام اقتصادی: {ECON[row['econ_system']]['label']}",
            f"مالیات: {round(row['tax_rate'] * 100)}٪",
            f"دستمزد: سطح {row['wage_level']}",
            f"سربازی: {CONSCRIPTION[row['conscription']]['label']}",
            f"مهاجرت: {MIGRATION[row['migration']]['label']}",
            f"اعتراض: {round(row['protest'])} از ۱۰۰",
        ]
        keyboard = [
            [{"text": "تغییر مالیات", "callback_data": "dm_tax_menu"}, {"text": "تغییر دستمزد", "callback_data": "dm_wage_menu"}],
            [{"text": "نظام اقتصادی", "callback_data": "dm_econ_menu"}, {"text": "سربازی", "callback_data": "dm_conc_menu"}],
            [{"text": "مهاجرت", "callback_data": "dm_mig_menu"}, {"text": "حکومت", "callback_data": "dm_gov_menu"}],
        ]
        bale.send(chat_id, "\n".join(lines), keyboard)

    elif data == "dm_tax_menu":
        opts = [{"text": f"{p}٪", "callback_data": f"dm_set:tax_rate:{p / 100}"} for p in (10, 20, 30, 40, 50)]
        bale.send(chat_id, "نرخ مالیات:", _rows(opts))
    elif data == "dm_wage_menu":
        opts = [{"text": f"سطح {v}", "callback_data": f"dm_set:wage_level:{v}"} for v in (0.5, 0.8, 1.0, 1.2, 1.5)]
        bale.send(chat_id, "سطح دستمزد:", _rows(opts))
    elif data == "dm_econ_menu":
        opts = [{"text": v["label"], "callback_data": f"dm_set:econ_system:{k}"} for k, v in ECON.items()]
        bale.send(chat_id, "نظام اقتصادی:", _rows(opts))
    elif data == "dm_conc_menu":
        opts = [{"text": v["label"], "callback_data": f"dm_set:conscription:{k}"} for k, v in CONSCRIPTION.items()]
        bale.send(chat_id, "سربازی:", _rows(opts))
    elif data == "dm_mig_menu":
        opts = [{"text": v["label"], "callback_data": f"dm_set:migration:{k}"} for k, v in MIGRATION.items()]
        bale.send(chat_id, "مهاجرت:", _rows(opts))
    elif data == "dm_gov_menu":
        opts = [{"text": v["label"], "callback_data": f"dm_gov:{k}"} for k, v in GOVERNMENTS.items()]
        bale.send(chat_id, "حکومت جدید؟ (تغییرش هزینه و بی‌ثباتی داره)", _rows(opts))
    elif data.startswith("dm_set:"):
        _, key, value = data.split(":", 2)
        ok, msg = _apply_setting(con, user_id, code, key, value)
        bale.send(chat_id, msg)
    elif data.startswith("dm_gov:"):
        from domestic import order_government
        import time
        ok, msg = order_government(con, user_id, code, data.split(":", 1)[1], time.time())
        bale.send(chat_id, msg)


def _apply_setting(con, user_id, code, key, value):
    from domestic import order_setting
    return order_setting(con, user_id, code, key, value)


=================================================================
FILE: ww2bot/economy.py
=================================================================
import json
import os
import time

from clock import SECONDS_PER_GAME_DAY

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def _load(name):
    with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
        return json.load(f)


COUNTRIES = _load("countries.json")
FACTORIES = _load("factories.json")
RESOURCES = _load("resources.json")
GOV = _load("government.json")

# مصرف غذا: هزار تن در روز به ازای هر هزار نفر جمعیت
FOOD_PER_THOUSAND_PER_DAY = 0.0005


def _meta(con, key):
    row = con.execute("SELECT v FROM meta WHERE k=?", (key,)).fetchone()
    return row[0] if row else None


def _set_meta(con, key, value):
    con.execute("INSERT OR REPLACE INTO meta (k, v) VALUES (?, ?)", (key, str(value)))


def get_stock(con, country, resource):
    row = con.execute(
        "SELECT amount FROM stock WHERE country=? AND resource=?", (country, resource)
    ).fetchone()
    return row[0] if row else 0.0


def add_stock(con, country, resource, delta):
    current = get_stock(con, country, resource)
    con.execute(
        "INSERT OR REPLACE INTO stock (country, resource, amount) VALUES (?, ?, ?)",
        (country, resource, max(0.0, current + delta)),
    )


def seed(con):
    """اولین بار که بازی اجرا میشه، کشورها و موجودی اولیه ساخته میشن"""
    if _meta(con, "start_real") is not None:
        return
    now = time.time()
    _set_meta(con, "start_real", now)
    _set_meta(con, "last_real", now)
    for code, c in COUNTRIES.items():
        con.execute(
            "INSERT INTO countries (code, name, owner_id, satisfaction, population, labor_pool, budget,"
            " government, econ_system) VALUES (?, ?, NULL, ?, ?, ?, ?, ?, ?)",
            (code, c["name"], c["satisfaction"], c["population"], c["labor_pool"], c["budget"],
             c["government"], c["econ_system"]),
        )
        for resource, amount in c["stock"].items():
            add_stock(con, code, resource, amount)
    con.commit()

def start_real(con) -> float:
    return float(_meta(con, "start_real"))


def advance(con, now=None):
    """زمان بازی رو از آخرین بار تا الان جلو می‌بره"""
    now = now or time.time()
    last = float(_meta(con, "last_real"))
    days = (now - last) / SECONDS_PER_GAME_DAY
    if days < 0.01:
        return 0.0
    _set_meta(con, "last_real", now)

    # ۱) ساخت‌وساز کارخونه‌ها
    for fac in con.execute("SELECT * FROM factories WHERE status='building'").fetchall():
        left = fac["days_left"] - days
        if left <= 0:
            con.execute(
                "UPDATE factories SET status='operational', days_left=0 WHERE id=?", (fac["id"],)
            )
        else:
            con.execute("UPDATE factories SET days_left=? WHERE id=?", (left, fac["id"]))

    # ۲) تولید کارخونه‌های آماده
    for country_row in con.execute("SELECT * FROM countries").fetchall():
        code = country_row["code"]
        operational = con.execute(
            "SELECT * FROM factories WHERE country=? AND status='operational'", (code,)
        ).fetchall()
        total_workers = sum(f["workers"] for f in operational)
        labor_pool = country_row["labor_pool"]
        # اگه نیروی کافی نباشه، همه‌ی کارخونه‌ها به همون نسبت کم‌کار می‌کنن
        labor_ratio = min(1.0, labor_pool / total_workers) if total_workers else 1.0

        prod_mult = prod_multiplier(country_row)
        for fac in operational:
            spec = FACTORIES[fac["kind"]]
            needs = {r: amt * days for r, amt in spec["inputs"].items()}
            input_ratio = 1.0
            for r, need in needs.items():
                if need > 0:
                    input_ratio = min(input_ratio, get_stock(con, code, r) / need)
            eff = labor_ratio * input_ratio * prod_mult
            if eff <= 0:
                continue
            for r, need in needs.items():
                add_stock(con, code, r, -need * eff)
            if fac["resource"]:
                # معدن: خروجی از ذخیره‌ی همون منطقه برداشته میشه و وقتی تموم شد، معدن می‌ایسته
                r = fac["resource"]
                dep = con.execute("SELECT remaining FROM deposits WHERE country=? AND resource=?",
                                  (code, r)).fetchone()
                produced = min(spec.get("mine_rate", 1.0) * days * eff, dep["remaining"] if dep else 0.0)
                if produced > 0:
                    con.execute("UPDATE deposits SET remaining=remaining-? WHERE country=? AND resource=?",
                                (produced, code, r))
                    add_stock(con, code, r, produced)
            else:
                for r, amt in spec["output"].items():
                    add_stock(con, code, r, amt * days * eff)

        # ۳) مصرف غذا و تغییر رضایت
        pop = country_row["population"]
        food_need = pop * FOOD_PER_THOUSAND_PER_DAY * days
        food_have = get_stock(con, code, "food")
        food_ratio = min(1.0, food_have / food_need) if food_need > 0 else 1.0
        add_stock(con, code, "food", -food_need)

        jobs_ratio = min(1.0, total_workers / labor_pool) if labor_pool else 0.0
        target = 20 + 60 * food_ratio + 20 * jobs_ratio
        sat = country_row["satisfaction"]
        sat += (target - sat) * min(1.0, days * 0.1)
        sat = max(0.0, min(100.0, sat))
        con.execute("UPDATE countries SET satisfaction=? WHERE code=?", (sat, code))

    con.commit()
    return days


def country_status(con, code, now=None) -> dict:
    c = con.execute("SELECT * FROM countries WHERE code=?", (code,)).fetchone()
    stock = {
        r["resource"]: r["amount"]
        for r in con.execute("SELECT resource, amount FROM stock WHERE country=?", (code,))
    }
    factories = con.execute("SELECT * FROM factories WHERE country=?", (code,)).fetchall()
    working = sum(f["workers"] for f in factories if f["status"] == "operational")
    return {
        "row": c,
        "stock": stock,
        "factories": factories,
        "unemployed": max(0, c["labor_pool"] - working),
    }


def start_build(con, code, kind):
    spec = FACTORIES[kind]
    c = con.execute("SELECT budget FROM countries WHERE code=?", (code,)).fetchone()
    if c["budget"] < spec["cost_budget"]:
        return False, "بودجه‌ی کشور کافی نیست"
    con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (spec["cost_budget"], code))
    con.execute(
        "INSERT INTO factories (country, kind, status, days_left, workers) VALUES (?, ?, 'building', ?, ?)",
        (code, kind, spec["build_days"], spec["workers"]),
    )
    con.commit()
    return True, "ساخت شروع شد"


def owner_of(con, code):
    row = con.execute("SELECT owner_id FROM countries WHERE code=?", (code,)).fetchone()
    return row["owner_id"] if row else None


def prod_multiplier(row):
    """ضریب تولید از نظام اقتصادی و حکومت"""
    econ = GOV["econ"][row["econ_system"]]["prod"]
    return econ * (1 + GOV["government"][row["government"]]["prod"])


def army_multiplier(con, code):
    """ضریب قدرت ارتش از حکومت"""
    row = con.execute("SELECT government FROM countries WHERE code=?", (code,)).fetchone()
    return 1 + GOV["government"][row["government"]]["army"]


=================================================================
FILE: ww2bot/engine.py
=================================================================
"""
موتور مرکزی: همه‌ی بخش‌های بازی رو به ترتیب یک بار جلو می‌بره.
هم بات و هم تست‌ها از همین تابع استفاده می‌کنن.
"""
import alliance
import domestic
import economy
import espionage
import logistics
import military
import mining
import occupation
import research
import trade
import diplomacy
from economy import RESOURCES
from clock import fa_digits


def tick(con, now):
    """یک مرحله‌ی جلو بردن جهان. خروجی: لیست (کاربر، پیام)"""
    msgs = []
    days = economy.advance(con, now) or 0
    msgs += domestic.advance(con, now, days)
    military.advance(con, now, days)
    msgs += military.process_arrivals(con, now)
    msgs += occupation.advance(con, now, days)
    msgs += research.advance(con, days)
    msgs += mining.advance_surveys(con, days)
    msgs += espionage.advance(con, now)
    msgs += alliance.advance(con, days)

    for receiver, resource, amount in logistics.process_arrivals(con, now):
        owner = economy.owner_of(con, receiver)
        if owner:
            msgs.append((owner, f"کالای جدید رسید: {fa_digits(round(amount, 1))} {RESOURCES[resource]}"))

    msgs += trade.expire_requests(con, now)
    msgs += diplomacy.update_states(con, now)
    return msgs


=================================================================
FILE: ww2bot/espionage.py
=================================================================
import random

from clock import SECONDS_PER_GAME_DAY
from economy import COUNTRIES, RESOURCES, get_stock, owner_of
from geography import best_route
from research import has_tech

SPY_COST = 10
CAUGHT_BASE = 0.35
CAUGHT_EXTRA_CRYPTO = 0.25


def start_spy(con, user_id, code, target, now):
    if owner_of(con, code) != user_id:
        return False, "این کشور مال تو نیست"
    if target == code:
        return False, "نمی‌شه کشور خودت رو جاسوسی کنی"
    route = best_route(code, target)
    if route is None:
        return False, "مسیری به اون کشور وجود نداره"
    budget = con.execute("SELECT budget FROM countries WHERE code=?", (code,)).fetchone()["budget"]
    if budget < SPY_COST:
        return False, "بودجه‌ی جاسوسی نداری"
    con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (SPY_COST, code))
    arrive = now + route["days"] * SECONDS_PER_GAME_DAY
    con.execute("INSERT INTO spies (country, target, status, arrive_real) VALUES (?, ?, 'travelling', ?)",
                (code, target, arrive))
    con.commit()
    minutes = round((arrive - now) / 60)
    return True, f"جاسوس فرستاده شد؛ حدود {minutes} دقیقه‌ی واقعی دیگه می‌رسه"


def build_report(con, target):
    c = con.execute("SELECT * FROM countries WHERE code=?", (target,)).fetchone()
    lines = [
        f"📋 گزارش جاسوسی از {COUNTRIES[target]['name']}",
        f"رضایت مردم: {round(c['satisfaction'])} از ۱۰۰",
        f"بودجه: {round(c['budget'], 1)}",
        "",
        "منابع:",
    ]
    stock = con.execute("SELECT resource, amount FROM stock WHERE country=? AND amount>0", (target,)).fetchall()
    for r in stock:
        lines.append(f"- {RESOURCES.get(r['resource'], r['resource'])}: {round(r['amount'])}")

    lines += ["", "کارخونه‌ها:"]
    factories = con.execute(
        "SELECT kind, status, COUNT(*) AS n FROM factories WHERE country=? GROUP BY kind, status", (target,)
    ).fetchall()
    if not factories:
        lines.append("- ندارد")
    for f in factories:
        lines.append(f"- {f['kind']} ({'فعال' if f['status'] == 'operational' else 'در حال ساخت'}): {f['n']} تا")

    lines += ["", "نیروهای ارتش و مکانشون:"]
    units = con.execute(
        "SELECT kind, location, COUNT(*) AS n FROM units WHERE country=? AND status!='dead'"
        " GROUP BY kind, location", (target,)
    ).fetchall()
    if not units:
        lines.append("- ندارد")
    for u in units:
        lines.append(f"- {u['kind']} در {COUNTRIES[u['location']]['name']}: {u['n']} تا")
    return "\n".join(lines)


def advance(con, now, rng=random):
    msgs = []
    rows = con.execute("SELECT * FROM spies WHERE status='travelling' AND arrive_real<=?", (now,)).fetchall()
    for s in rows:
        target = s["target"]
        p_caught = CAUGHT_BASE + (CAUGHT_EXTRA_CRYPTO if has_tech(con, target, "cryptography_1") else 0)
        spy_owner = owner_of(con, s["country"])
        target_owner = owner_of(con, target)
        if rng.random() < p_caught:
            con.execute("UPDATE spies SET status='caught' WHERE id=?", (s["id"],))
            if spy_owner:
                msgs.append((spy_owner, f"جاسوست در {COUNTRIES[target]['name']} دستگیر شد."))
            if target_owner:
                msgs.append((target_owner, f"جاسوس کشور {COUNTRIES[s['country']]['name']} رو دستگیر کردیم."))
        else:
            con.execute("UPDATE spies SET status='done' WHERE id=?", (s["id"],))
            if spy_owner:
                msgs.append((spy_owner, build_report(con, target)))
    con.commit()
    return msgs


=================================================================
FILE: ww2bot/gen_countries.py
=================================================================
"""
ساخت فایل کشورها (data/countries.json) و مسیرها (data/geography.json).
کشورهای اصلی (۶ تای اول) دست‌نویس هستن و دست نمی‌خورن. بقیه از جدول زیر ساخته میشن.
عددها تقریبی‌ان؛ برای ویرایش کافیه این جدول رو عوض کنی و دوباره اجرا کنی.
"""
import json
import os

DATA = os.path.join(os.path.dirname(__file__), "data")

# کد، نام، جمعیت (هزار نفر)، حکومت، نظام اقتصادی
NEW = [
    ("ITA", "ایتالیا", 44000, "fascist", "mixed"),
    ("CHN", "چین", 450000, "one_party", "mixed"),
    ("POL", "لهستان", 34000, "semi_constitutional", "mixed"),
    ("ROU", "رومانی", 20000, "absolute_monarchy", "mixed"),
    ("HUN", "مجارستان", 9000, "one_party", "mixed"),
    ("BUL", "بلغارستان", 6000, "absolute_monarchy", "mixed"),
    ("YUG", "یوگسلاوی", 15000, "absolute_monarchy", "mixed"),
    ("GRE", "یونان", 7000, "absolute_monarchy", "mixed"),
    ("TUR", "ترکیه", 17000, "one_party", "state"),
    ("IRN", "ایران", 15000, "absolute_monarchy", "state"),
    ("IRQ", "عراق", 4500, "constitutional_monarchy", "mixed"),
    ("AFG", "افغانستان", 8000, "absolute_monarchy", "mixed"),
    ("SAU", "عربستان سعودی", 4000, "absolute_monarchy", "mixed"),
    ("EGY", "مصر", 16000, "constitutional_monarchy", "mixed"),
    ("ZAF", "آفریقای جنوبی", 10000, "democracy", "mixed"),
    ("CAN", "کانادا", 11000, "democracy", "mixed"),
    ("AUS", "استرالیا", 7000, "democracy", "mixed"),
    ("NZL", "نیوزیلند", 1700, "democracy", "mixed"),
    ("BRA", "برزیل", 42000, "one_party", "mixed"),
    ("ARG", "آرژانتین", 12000, "democracy", "mixed"),
    ("CHL", "شیلی", 5000, "democracy", "mixed"),
    ("MEX", "مکزیک", 19000, "one_party", "mixed"),
    ("COL", "کلمبیا", 8000, "democracy", "mixed"),
    ("PER", "پرو", 7000, "democracy", "mixed"),
    ("VEN", "ونزوئلا", 3500, "one_party", "mixed"),
    ("CUB", "کوبا", 4000, "democracy", "mixed"),
    ("SWE", "سوئد", 6000, "constitutional_monarchy", "mixed"),
    ("NOR", "نروژ", 3000, "constitutional_monarchy", "mixed"),
    ("DNK", "دانمارک", 3800, "constitutional_monarchy", "mixed"),
    ("FIN", "فنلاند", 3700, "democracy", "mixed"),
    ("NLD", "هلند", 8600, "constitutional_monarchy", "mixed"),
    ("BEL", "بلژیک", 8300, "constitutional_monarchy", "mixed"),
    ("CHE", "سوئیس", 4200, "democracy", "mixed"),
    ("IRL", "ایرلند", 3000, "democracy", "mixed"),
    ("PRT", "پرتغال", 7000, "one_party", "mixed"),
    ("ESP", "اسپانیا", 25000, "one_party", "state"),
    ("LTU", "لیتوانی", 2800, "one_party", "mixed"),
    ("LVA", "لتونی", 1900, "one_party", "mixed"),
    ("EST", "استونی", 1100, "one_party", "mixed"),
    ("THA", "تایلند", 15000, "absolute_monarchy", "mixed"),
    ("MNG", "مغولستان", 800, "communist", "state"),
]

COLD = {"USSR", "FIN", "SWE", "NOR", "CAN", "MNG"}

# مسیرهای زمینی و دریایی (روز بازی)
LAND_NEW = [
    ("GER", "POL", 5), ("POL", "USSR", 5), ("GER", "NLD", 8), ("GER", "BEL", 8), ("FRA", "BEL", 8),
    ("NLD", "BEL", 5), ("FRA", "ESP", 10), ("FRA", "ITA", 10), ("ITA", "CHE", 8), ("FRA", "CHE", 8),
    ("ROU", "HUN", 5), ("HUN", "YUG", 6), ("ROU", "BUL", 6), ("YUG", "GRE", 8), ("BUL", "GRE", 8),
    ("ROU", "USSR", 10), ("TUR", "GRE", 12), ("TUR", "BUL", 8), ("IRN", "TUR", 15), ("IRN", "IRQ", 10),
    ("IRN", "AFG", 15), ("IRN", "USSR", 15), ("IRQ", "TUR", 12), ("SAU", "IRQ", 10), ("EGY", "SAU", 15),
    ("USA", "CAN", 5), ("USA", "MEX", 10), ("ARG", "BRA", 15), ("ARG", "CHL", 15), ("COL", "VEN", 8),
    ("PER", "COL", 10), ("PER", "CHL", 15), ("CHN", "USSR", 25), ("CHN", "MNG", 8), ("MNG", "USSR", 10),
    ("AFG", "CHN", 20), ("AFG", "USSR", 20), ("SWE", "NOR", 6), ("FIN", "USSR", 10), ("FIN", "SWE", 8),
    ("DNK", "GER", 8),
]
SEA_NEW = [
    ("UK", "ITA", 35), ("GRE", "ITA", 25), ("EGY", "ITA", 30), ("UK", "NLD", 15), ("UK", "BEL", 15),
    ("UK", "DNK", 25), ("UK", "NOR", 35), ("UK", "SWE", 50), ("GER", "DNK", 20), ("GER", "SWE", 35),
    ("GER", "FIN", 45), ("UK", "IRL", 15), ("UK", "PRT", 40), ("FRA", "PRT", 35), ("FRA", "ESP", 20),
    ("UK", "ESP", 40), ("GER", "LTU", 30), ("GER", "LVA", 35), ("GER", "EST", 40), ("UK", "ZAF", 70),
    ("UK", "CAN", 50), ("USA", "ZAF", 80), ("BRA", "ZAF", 60), ("BRA", "USA", 50), ("COL", "USA", 40),
    ("CUB", "USA", 30), ("VEN", "CUB", 25), ("JPN", "AUS", 80), ("JPN", "NZL", 90), ("USA", "AUS", 110),
    ("JPN", "CHN", 30), ("JPN", "THA", 40), ("UK", "EGY", 45), ("UK", "GRE", 35), ("UK", "TUR", 50),
    ("UK", "IRN", 60), ("UK", "SAU", 60), ("USA", "ARG", 60), ("USA", "CHL", 70), ("USA", "PER", 60),
    ("ZAF", "AUS", 60), ("ZAF", "NZL", 70),
]


def stock_for(pop):
    """موجودی اولیه‌ی تقریبی از روی جمعیت"""
    return {
        "iron": pop * 2, "coal": pop * 4, "crude_oil": pop * 0.1, "bauxite": pop * 0.2,
        "copper": pop * 0.3, "food": pop * 0.4, "steel": pop * 0.1, "gasoline": pop * 0.1,
        "aviation_fuel": pop * 0.04, "marine_fuel": pop * 0.04, "rubber": pop * 0.02,
        "cloth_material": pop * 0.1, "munitions": pop * 0.3, "trained_pilot": pop * 0.02,
        "trained_armor_crew": pop * 0.01, "trained_sailor": pop * 0.01, "trained_submariner": pop * 0.003,
        "trucks": pop * 0.08, "cargo_ships": pop * 0.002, "scientists": pop * 0.03,
    }


def main():
    cpath = os.path.join(DATA, "countries.json")
    countries = json.load(open(cpath, encoding="utf-8"))
    for code, name, pop, gov, econ in NEW:
        if code in countries:
            continue
        countries[code] = {
            "name": name,
            "population": pop,
            "labor_pool": int(pop * 0.45),
            "budget": round(pop * 0.005, 1),
            "satisfaction": 55,
            "government": gov,
            "econ_system": econ,
            "stock": {k: round(v, 1) for k, v in stock_for(pop).items()},
        }
    json.dump(countries, open(cpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    gpath = os.path.join(DATA, "geography.json")
    geo = json.load(open(gpath, encoding="utf-8"))
    have_land = {tuple(sorted((a, b))) for a, b, _ in geo["land"]}
    have_sea = {tuple(sorted((a, b))) for a, b, _ in geo["sea"]}
    for a, b, d in LAND_NEW:
        if tuple(sorted((a, b))) not in have_land:
            geo["land"].append([a, b, d])
    for a, b, d in SEA_NEW:
        if tuple(sorted((a, b))) not in have_sea:
            geo["sea"].append([a, b, d])
    json.dump(geo, open(gpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    cl = json.load(open(os.path.join(DATA, "climate.json"), encoding="utf-8"))
    for c in COLD:
        cl[c] = "cold"
    json.dump(cl, open(os.path.join(DATA, "climate.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{len(countries)} کشور، {len(geo['land'])} مسیر زمینی، {len(geo['sea'])} مسیر دریایی")


if __name__ == "__main__":
    main()


=================================================================
FILE: ww2bot/geography.py
=================================================================
import heapq
import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def _load(name):
    with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
        return json.load(f)


_GEO = _load("geography.json")
TRANSPORT = _load("transport.json")


def _graph(links):
    g = {}
    for a, b, days in links:
        g.setdefault(a, []).append((b, days))
        g.setdefault(b, []).append((a, days))
    return g


LAND = _graph(_GEO["land"])
SEA = _graph(_GEO["sea"])


def _shortest(graph, src, dst):
    """کوتاه‌ترین مسیر بر حسب روز بازی. خروجی: (روز، لیست کشورهای مسیر)"""
    if src == dst:
        return None
    dist = {src: 0.0}
    prev = {}
    queue = [(0.0, src)]
    while queue:
        d, u = heapq.heappop(queue)
        if u == dst:
            break
        if d > dist[u]:
            continue
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(queue, (nd, v))
    if dst not in dist:
        return None
    path = [dst]
    while path[-1] != src:
        path.append(prev[path[-1]])
    return dist[dst], list(reversed(path))


def best_route(src, dst):
    """بهترین مسیر بین دو کشور: کوتاه‌ترین از بین زمینی و دریایی"""
    candidates = []
    land = _shortest(LAND, src, dst)
    if land:
        candidates.append({"mode": "land", "days": land[0], "path": land[1]})
    sea = _shortest(SEA, src, dst)
    if sea:
        candidates.append({"mode": "sea", "days": sea[0], "path": sea[1]})
    if not candidates:
        return None
    return min(candidates, key=lambda r: r["days"])


def land_route(src, dst):
    r = _shortest(LAND, src, dst)
    return None if r is None else {"mode": "land", "days": r[0], "path": r[1]}


def sea_route(src, dst):
    r = _shortest(SEA, src, dst)
    return None if r is None else {"mode": "sea", "days": r[0], "path": r[1]}


=================================================================
FILE: ww2bot/logistics.py
=================================================================
import math

from clock import SECONDS_PER_GAME_DAY
from diplomacy import has_active
from economy import add_stock, get_stock
from geography import TRANSPORT, best_route

SUPPLY_PER_MUNITION = 2.0
MAX_SUPPLY = 100.0


def plan_shipment(con, sender, receiver, resource, amount, now):
    """بررسی می‌کنه که ارسال ممکنه یا نه. خروجی: (برنامه، خطا)"""
    route = best_route(sender, receiver)
    if route is None:
        return None, "بین این دو کشور مسیری وجود نداره"

    spec = TRANSPORT[route["mode"]]

    if route["mode"] == "land":
        for mid in route["path"][1:-1]:
            if not has_active(con, sender, mid, "export_transit", now):
                return None, f"کشور میانی {mid} اجازه‌ی عبور از مرزش رو نداده"

    if get_stock(con, sender, resource) < amount:
        return None, "موجودی کالا کافی نیست"

    needed_vehicles = math.ceil(amount / spec["capacity"])
    if get_stock(con, sender, spec["vehicle"]) < needed_vehicles:
        return None, f"تعداد {spec['label']} کافی نیست (لازم: {needed_vehicles})"

    fuel_need = amount * route["days"] * spec["fuel_rate"]
    if get_stock(con, sender, spec["fuel"]) < fuel_need:
        return None, "سوخت کافی برای حمل نیست"

    return {"route": route, "spec": spec, "fuel_need": fuel_need}, None


def dispatch(con, sender, receiver, resource, amount, plan, now, unit_id=None):
    route = plan["route"]
    add_stock(con, sender, resource, -amount)
    add_stock(con, sender, plan["spec"]["fuel"], -plan["fuel_need"])
    arrive = now + route["days"] * SECONDS_PER_GAME_DAY
    con.execute(
        "INSERT INTO shipments (sender, receiver, resource, amount, arrive_real, status, unit_id)"
        " VALUES (?, ?, ?, ?, ?, 'in_transit', ?)",
        (sender, receiver, resource, amount, arrive, unit_id),
    )
    con.commit()
    return arrive


def process_arrivals(con, now):
    """کالاهای رسیده رو تحویل می‌ده. خروجی: لیست (کشور گیرنده، منبع، مقدار)"""
    arrived = []
    rows = con.execute(
        "SELECT * FROM shipments WHERE status='in_transit' AND arrive_real<=?", (now,)
    ).fetchall()
    for s in rows:
        if s["unit_id"] is not None:
            con.execute(
                "UPDATE units SET supply = MIN(?, supply + ?) WHERE id=?",
                (MAX_SUPPLY, s["amount"] * SUPPLY_PER_MUNITION, s["unit_id"]),
            )
        else:
            add_stock(con, s["receiver"], s["resource"], s["amount"])
        con.execute("UPDATE shipments SET status='arrived' WHERE id=?", (s["id"],))
        arrived.append((s["receiver"], s["resource"], s["amount"]))
    con.commit()
    return arrived


=================================================================
FILE: ww2bot/main.py
=================================================================
import logging
import time

import bale
import db
import diplomacy
import economy
import logistics
import trade
import military
import military_ui
import occupation
import research
import mining
import espionage
import science_ui
import domestic
import domestic_ui
import alliance
import alliance_ui
import engine
import admin
from config import ADMIN_IDS
from clock import format_date_fa, fa_digits, game_date
from economy import COUNTRIES, FACTORIES, RESOURCES

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("ww2bot")

# وضعیت گفتگوی چندمرحله‌ای هر بازیکن (در حافظه؛ با ری‌استارت پاک میشه)
sessions = {}

CATEGORIES = {
    "raw": ("منابع خام", ["iron", "coal", "crude_oil", "bauxite", "copper", "nickel",
                         "tungsten", "rubber_raw", "cotton", "wheat", "rice", "meat", "wood"]),
    "processed": ("منابع فرآوری‌شده", ["steel", "aluminium", "gasoline", "aviation_fuel",
                                      "marine_fuel", "rubber", "cloth_material", "consumer_goods",
                                      "food"]),
    "vehicles": ("وسایل حمل‌ونقل", ["trucks", "cargo_ships"]),
}


def owned_country(con, user_id):
    row = con.execute("SELECT code FROM countries WHERE owner_id=?", (user_id,)).fetchone()
    return row["code"] if row else None


def main_menu(con, user_id):
    if owned_country(con, user_id):
        return [
            [{"text": "وضعیت کشور", "callback_data": "status"}],
            [{"text": "ساخت کارخونه", "callback_data": "build_menu"}],
            [{"text": "ارتش", "callback_data": "mil_menu"}],
            [{"text": "علم و جاسوسی", "callback_data": "sci_menu"}],
            [{"text": "داخلی و حکومت", "callback_data": "dm_menu"}],
            [{"text": "اتحادیه", "callback_data": "al_menu"}],
            [{"text": "تبادل", "callback_data": "trade_start"}],
            [{"text": "قرارداد جدید", "callback_data": "treaty_start"}],
        ]
    free = con.execute("SELECT code, name FROM countries WHERE owner_id IS NULL").fetchall()
    return [[{"text": r["name"], "callback_data": f"claim:{r['code']}"}] for r in free] or None


def country_choices(con, user_id, prefix):
    rows = con.execute(
        "SELECT code, name FROM countries WHERE owner_id IS NOT NULL AND owner_id != ?", (user_id,)
    ).fetchall()
    return [[{"text": r["name"], "callback_data": f"{prefix}:{r['code']}"}] for r in rows] or None


def owner_chat(con, code):
    return economy.owner_of(con, code)


def show_status(con, user_id, chat_id):
    code = owned_country(con, user_id)
    if not code:
        bale.send(chat_id, "هنوز کشوری انتخاب نکردی.", main_menu(con, user_id))
        return
    now = time.time()
    st = economy.country_status(con, code, now)
    c = st["row"]
    lines = [
        f"📅 تاریخ بازی: {format_date_fa(game_date(economy.start_real(con), now))}",
        f"🌍 کشور: {c['name']}",
        f"😊 رضایت مردم: {fa_digits(round(c['satisfaction'], 1))} از ۱۰۰",
        f"👥 نیروی کار: {fa_digits(c['labor_pool'])} هزار نفر",
        f"🧑‍💼 بیکار: {fa_digits(st['unemployed'])} هزار نفر",
        f"💰 بودجه: {fa_digits(round(c['budget'], 1))}",
        "",
        "📦 منابع:",
    ]
    for key, label in RESOURCES.items():
        amount = st["stock"].get(key, 0.0)
        if amount > 0:
            lines.append(f"- {label}: {fa_digits(round(amount))}")
    lines += ["", "🏭 کارخونه‌ها:"]
    if not st["factories"]:
        lines.append("- هنوز کارخونه‌ای نداری")
    for f in st["factories"]:
        name = FACTORIES[f["kind"]]["name"]
        if f["status"] == "building":
            real_min = f["days_left"] * economy.SECONDS_PER_GAME_DAY / 60
            lines.append(f"- {name} (در حال ساخت، حدود {fa_digits(round(real_min))} دقیقه‌ی واقعی مونده)")
        else:
            lines.append(f"- {name} (فعال)")
    bale.send(chat_id, "\n".join(lines), main_menu(con, user_id))


def build_menu(chat_id):
    keyboard = [[{"text": spec["name"], "callback_data": f"build:{kind}"}] for kind, spec in FACTORIES.items()]
    bale.send(chat_id, "کدوم کارخونه رو می‌خوای بسازی؟", keyboard)


def category_keyboard(prefix):
    return [[{"text": label, "callback_data": f"{prefix}:{key}"}] for key, (label, _) in CATEGORIES.items()]


def item_keyboard(prefix, cat):
    rows, row = [], []
    for key in CATEGORIES[cat][1]:
        row.append({"text": RESOURCES[key], "callback_data": f"{prefix}:{key}"})
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    return rows


# ----- قرارداد -----

def handle_treaty_callback(con, user_id, chat_id, data):
    if data == "treaty_start":
        choices = country_choices(con, user_id, "tc_country")
        if not choices:
            bale.send(chat_id, "کشور طرف مقابلی برای قرارداد پیدا نشد.", main_menu(con, user_id))
            return
        sessions[user_id] = {"flow": "treaty"}
        bale.send(chat_id, "با کدوم کشور می‌خوای قرارداد ببندی؟", choices)
    elif data.startswith("tc_country:"):
        sessions[user_id] = {"flow": "treaty", "to": data.split(":", 1)[1], "step": "kind"}
        keyboard = [[{"text": label, "callback_data": f"tkind:{key}"}] for key, label in diplomacy.TREATY_KINDS.items()]
        bale.send(chat_id, "نوع قرارداد؟", keyboard)
    elif data.startswith("tkind:"):
        s = sessions.get(user_id, {"flow": "treaty"})
        s["kind"] = data.split(":", 1)[1]
        s["step"] = "hours"
        sessions[user_id] = s
        bale.send(chat_id, "مدت قرارداد چند ساعت واقعی باشه؟ فقط عدد بنویس.")
    elif data.startswith("treaty_accept:"):
        tid = int(data.split(":", 1)[1])
        ok, msg = diplomacy.accept(con, tid, user_id, time.time())
        bale.send(chat_id, msg, main_menu(con, user_id))
        if ok:
            bale.send(diplomacy.get_treaty(con, tid)["proposer"], f"قرارداد #{tid} امضا شد.")
    elif data.startswith("treaty_reject:"):
        tid = int(data.split(":", 1)[1])
        ok, msg = diplomacy.reject(con, tid, user_id)
        bale.send(chat_id, msg, main_menu(con, user_id))
        if ok:
            bale.send(diplomacy.get_treaty(con, tid)["proposer"], f"قرارداد #{tid} رد شد.")


def handle_treaty_text(con, user_id, chat_id, text, s):
    try:
        hours = float(text.replace(",", "."))
    except ValueError:
        bale.send(chat_id, "فقط عدد بفرست، مثلاً ۲۴")
        return
    from_code = owned_country(con, user_id)
    tid, err = diplomacy.propose(con, user_id, from_code, s["to"], s["kind"], hours, time.time())
    sessions.pop(user_id, None)
    if err:
        bale.send(chat_id, err, main_menu(con, user_id))
        return
    bale.send(chat_id, f"پیشنهاد قرارداد #{tid} فرستاده شد.", main_menu(con, user_id))
    bale.send(
        owner_chat(con, s["to"]),
        f"پیشنهاد قرارداد از {COUNTRIES[from_code]['name']}:\n"
        f"{diplomacy.TREATY_KINDS[s['kind']]}\nمدت: {fa_digits(hours)} ساعت واقعی",
        [[{"text": "قبول", "callback_data": f"treaty_accept:{tid}"},
          {"text": "رد", "callback_data": f"treaty_reject:{tid}"}]],
    )


# ----- تبادل -----

def handle_trade_callback(con, user_id, chat_id, data):
    if data == "trade_start":
        choices = country_choices(con, user_id, "trc_country")
        if not choices:
            bale.send(chat_id, "کشور طرف مقابلی برای تبادل پیدا نشد.", main_menu(con, user_id))
            return
        sessions[user_id] = {"flow": "trade"}
        bale.send(chat_id, "با کدوم کشور می‌خوای تبادل کنی؟", choices)
    elif data.startswith("trc_country:"):
        sessions[user_id] = {"flow": "trade", "to": data.split(":", 1)[1], "step": "offer_cat"}
        bale.send(chat_id, "اول دسته‌ی کالای پیشنهادی رو انتخاب کن:", category_keyboard("tcat_o"))
    elif data.startswith("tcat_o:"):
        bale.send(chat_id, "کالای پیشنهادی:", item_keyboard("tit_o", data.split(":", 1)[1]))
    elif data.startswith("tit_o:"):
        s = sessions.get(user_id, {"flow": "trade"})
        s["offer"] = data.split(":", 1)[1]
        s["step"] = "offer_amt"
        sessions[user_id] = s
        bale.send(chat_id, f"مقدار {RESOURCES[s['offer']]} که پیشنهاد می‌دی رو بنویس.")
    elif data.startswith("tcat_w:"):
        bale.send(chat_id, "کالای درخواستی:", item_keyboard("tit_w", data.split(":", 1)[1]))
    elif data.startswith("tit_w:"):
        s = sessions.get(user_id, {"flow": "trade"})
        s["want"] = data.split(":", 1)[1]
        s["step"] = "want_amt"
        sessions[user_id] = s
        bale.send(chat_id, f"مقدار {RESOURCES[s['want']]} که می‌خوای رو بنویس.")
    elif data == "trade_submit":
        s = sessions.pop(user_id, None)
        if not s or "offer_amt" not in s or "want_amt" not in s:
            bale.send(chat_id, "درخواست ناقصه، از اول شروع کن.", main_menu(con, user_id))
            return
        from_code = owned_country(con, user_id)
        tid, err = trade.create_request(
            con, user_id, from_code, s["to"], s["offer"], s["offer_amt"], s["want"], s["want_amt"], time.time()
        )
        if err:
            bale.send(chat_id, err, main_menu(con, user_id))
            return
        bale.send(chat_id, f"درخواست #{tid} ثبت شد و منتظر جواب طرف مقابله.", main_menu(con, user_id))
        bale.send(
            owner_chat(con, s["to"]),
            f"درخواست تبادل از {COUNTRIES[from_code]['name']}:\n"
            f"می‌دن: {fa_digits(s['offer_amt'])} {RESOURCES[s['offer']]}\n"
            f"می‌خوان: {fa_digits(s['want_amt'])} {RESOURCES[s['want']]}",
            [[{"text": "قبول", "callback_data": f"trade_accept:{tid}"},
              {"text": "رد", "callback_data": f"trade_reject:{tid}"}]],
        )
    elif data == "trade_cancel":
        sessions.pop(user_id, None)
        bale.send(chat_id, "لغو شد.", main_menu(con, user_id))
    elif data.startswith("trade_accept:"):
        tid = int(data.split(":", 1)[1])
        ok, msg = trade.accept(con, tid, user_id, time.time())
        bale.send(chat_id, msg, main_menu(con, user_id))
        if ok:
            bale.send(trade.get_trade(con, tid)["created_by"], f"درخواست تبادل #{tid} قبول شد. {msg}")
    elif data.startswith("trade_reject:"):
        tid = int(data.split(":", 1)[1])
        ok, msg = trade.reject(con, tid, user_id)
        bale.send(chat_id, msg, main_menu(con, user_id))
        if ok:
            bale.send(trade.get_trade(con, tid)["created_by"], f"درخواست تبادل #{tid} رد شد.")


def handle_trade_text(con, user_id, chat_id, text, s):
    try:
        amount = float(text.replace(",", "."))
    except ValueError:
        bale.send(chat_id, "فقط عدد بفرست.")
        return
    if amount <= 0:
        bale.send(chat_id, "مقدار باید بیشتر از صفر باشه.")
        return
    if s["step"] == "offer_amt":
        s["offer_amt"] = amount
        s["step"] = "want_cat"
        sessions[user_id] = s
        bale.send(chat_id, "حالا دسته‌ی کالای درخواستی رو انتخاب کن:",
                  [[{"text": label, "callback_data": f"tcat_w:{key}"}] for key, (label, _) in CATEGORIES.items()])
    elif s["step"] == "want_amt":
        s["want_amt"] = amount
        s["step"] = "confirm"
        sessions[user_id] = s
        bale.send(
            chat_id,
            f"خلاصه‌ی درخواست به {COUNTRIES[s['to']]['name']}:\n"
            f"پیشنهاد: {fa_digits(s['offer_amt'])} {RESOURCES[s['offer']]}\n"
            f"درخواست: {fa_digits(s['want_amt'])} {RESOURCES[s['want']]}",
            [[{"text": "ثبت درخواست", "callback_data": "trade_submit"},
              {"text": "لغو", "callback_data": "trade_cancel"}]],
        )


# ----- کارخونه و منو -----

def handle_callback(con, cb):
    user_id = cb["from"]["id"]
    chat_id = cb["message"]["chat"]["id"]
    data = cb.get("data", "")
    bale.answer_callback(cb["id"])

    if data.startswith("claim:"):
        code = data.split(":", 1)[1]
        taken = con.execute("SELECT owner_id FROM countries WHERE code=?", (code,)).fetchone()
        if taken is None or taken["owner_id"] is not None:
            bale.send(chat_id, "این کشور قبلاً گرفته شده.", main_menu(con, user_id))
            return
        con.execute("UPDATE countries SET owner_id=? WHERE code=?", (user_id, code))
        con.commit()
        bale.send(chat_id, f"کشور {COUNTRIES[code]['name']} مال تو شد.", main_menu(con, user_id))
    elif data == "status":
        show_status(con, user_id, chat_id)
    elif data == "build_menu":
        build_menu(chat_id)
    elif data.startswith("build:"):
        code = owned_country(con, user_id)
        if not code:
            bale.send(chat_id, "اول یه کشور انتخاب کن.")
            return
        ok, msg = economy.start_build(con, code, data.split(":", 1)[1])
        bale.send(chat_id, msg, main_menu(con, user_id))
    elif data.startswith("al_"):
        alliance_ui.handle(con, user_id, chat_id, data, sessions)
    elif data.startswith("dm_"):
        domestic_ui.handle(con, user_id, chat_id, data)
    elif data.startswith(("sci_", "rd_", "ds_", "mn_", "sp_")):
        science_ui.handle(con, user_id, chat_id, data, sessions)
    elif data == "mil_menu" or data.startswith(("mil_", "mv_", "rs_", "occ_", "oc_")):
        military_ui.handle(con, user_id, chat_id, data, sessions)
    elif data == "trade_start" or data.startswith(("trc_country:", "tcat_o:", "tit_o:", "tcat_w:", "tit_w:",
                                                    "trade_submit", "trade_cancel", "trade_accept:", "trade_reject:")):
        handle_trade_callback(con, user_id, chat_id, data)
    elif data == "treaty_start" or data.startswith(("tc_country:", "tkind:", "treaty_accept:", "treaty_reject:")):
        handle_treaty_callback(con, user_id, chat_id, data)


def handle_message(con, msg):
    chat_id = msg["chat"]["id"]
    user_id = msg["from"]["id"]
    text = (msg.get("text") or "").strip()

    if text.startswith(("/start", "/menu")):
        sessions.pop(user_id, None)
        bale.send(chat_id, "به بازی جنگ جهانی خوش اومدی. 🎮", main_menu(con, user_id))
        return

    if text.startswith("/admin") and user_id in ADMIN_IDS:
        bale.send(chat_id, admin.handle(con, text))
        return

    s = sessions.get(user_id)
    if s and s.get("flow") == "al":
        alliance_ui.handle_text(con, user_id, chat_id, text, s, sessions)
        return
    if s and s.get("flow") == "resup" and s.get("step") == "amount":
        military_ui.handle_text(con, user_id, chat_id, text, s, sessions)
        return
    if s and s.get("flow") == "trade" and s.get("step") in ("offer_amt", "want_amt"):
        handle_trade_text(con, user_id, chat_id, text, s)
    elif s and s.get("flow") == "treaty" and s.get("step") == "hours":
        handle_treaty_text(con, user_id, chat_id, text, s)
    else:
        show_status(con, user_id, chat_id)


def process_background(con):
    for user, text in engine.tick(con, time.time()):
        bale.send(user, text)


def run():
    con = db.connect()
    economy.seed(con)
    offset = None
    log.info("bot started")
    while True:
        try:
            process_background(con)
            updates = bale.get_updates(offset)
            for upd in updates:
                offset = upd["update_id"] + 1
                if "callback_query" in upd:
                    handle_callback(con, upd["callback_query"])
                elif "message" in upd:
                    handle_message(con, upd["message"])
        except Exception:
            log.exception("loop error, retrying")
            time.sleep(5)


if __name__ == "__main__":
    run()


=================================================================
FILE: ww2bot/military.py
=================================================================
import json
import os

import alliance
import logistics
from clock import SECONDS_PER_GAME_DAY, game_date
from diplomacy import has_active
from economy import COUNTRIES, FACTORIES, RESOURCES, add_stock, army_multiplier, get_stock, owner_of, start_real
from geography import best_route, land_route, sea_route
from logistics import MAX_SUPPLY, SUPPLY_PER_MUNITION
from research import TECH, researched
TECH_NAMES = {k: v['name'] for k, v in TECH.items()}

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def _load(name):
    with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
        return json.load(f)


UNITS = _load("units.json")
CLIMATE = _load("climate.json")

AIR_SPEED_FACTOR = 0.2     # هواپیما حدود ۵ برابر سریع‌تر از مسیر هم‌ارز زمینیه
WINTER_MULT = 1.5          # زمستان در کشورهای سرد، حرکت کندتر
WINTER_MONTHS = (12, 1, 2)
MORALE_BASE = 0.5          # روحیه: ۰.۵ تا ۱.۵ بر اساس رضایت
DEFENDER_BONUS = 1.2       # مدافع در خاک خودش
SUPPLY_DRAIN_PER_DAY = 2.0
STARVE_RATE_PER_DAY = 0.01
DEAD_BELOW = 0.5


def _unit(con, uid):
    return con.execute("SELECT * FROM units WHERE id=?", (uid,)).fetchone()


def _morale(con, code):
    row = con.execute("SELECT satisfaction FROM countries WHERE code=?", (code,)).fetchone()
    return row["satisfaction"] / 100.0


def _factory_ready(con, code, kind):
    return con.execute(
        "SELECT 1 FROM factories WHERE country=? AND kind=? AND status='operational'", (code, kind)
    ).fetchone() is not None


def _season_mult(con, path, now):
    month = game_date(start_real(con), now).month
    if month in WINTER_MONTHS and any(CLIMATE.get(c) == "cold" for c in path):
        return WINTER_MULT
    return 1.0


def start_build(con, code, kind, now):
    spec = UNITS.get(kind)
    if spec is None:
        return False, "این نیرو وجود نداره"
    if spec.get("tech") and spec["tech"] not in researched(con, code):
        return False, f"اول باید فناوری «{TECH_NAMES.get(spec['tech'], spec['tech'])}» رو تحقیق کنی"
    if spec["factory"] and not _factory_ready(con, code, spec["factory"]):
        return False, f"اول باید «{FACTORIES[spec['factory']]['name']}» فعال داشته باشی"
    labor = con.execute("SELECT labor_pool FROM countries WHERE code=?", (code,)).fetchone()["labor_pool"]
    if labor < spec["manpower"]:
        return False, "نیروی انسانی کافی نیست"

    needs = dict(spec["cost"])
    for r, a in spec["crew"].items():
        needs[r] = needs.get(r, 0) + a
    for r, a in needs.items():
        if get_stock(con, code, r) < a:
            return False, f"کمبود {RESOURCES.get(r, r)}"

    for r, a in needs.items():
        add_stock(con, code, r, -a)
    con.execute("UPDATE countries SET labor_pool=labor_pool-? WHERE code=?", (spec["manpower"], code))
    con.execute(
        "INSERT INTO units (country, kind, strength, status, days_left, location, dest, arrive_real, supply)"
        " VALUES (?, ?, ?, 'building', ?, ?, NULL, NULL, ?)",
        (code, kind, spec["strength"], spec["build_days"], code, MAX_SUPPLY),
    )
    con.commit()
    return True, f"ساخت {spec['name']} شروع شد"


def advance(con, now, days):
    """ساخت نیرو، تدارکات و گرسنگی نیروهای بیرون از خاک"""
    if not days or days <= 0:
        return
    for u in con.execute("SELECT * FROM units WHERE status='building'").fetchall():
        left = u["days_left"] - days
        if left <= 0:
            con.execute("UPDATE units SET status='idle', days_left=0 WHERE id=?", (u["id"],))
        else:
            con.execute("UPDATE units SET days_left=? WHERE id=?", (left, u["id"]))

    for u in con.execute(
        "SELECT * FROM units WHERE status IN ('idle','moving') AND location != country"
    ).fetchall():
        supply = max(0.0, u["supply"] - SUPPLY_DRAIN_PER_DAY * days)
        strength = u["strength"]
        if supply <= 0:
            strength *= max(0.0, 1 - STARVE_RATE_PER_DAY * days)
        status = "dead" if strength < DEAD_BELOW else u["status"]
        con.execute("UPDATE units SET supply=?, strength=?, status=? WHERE id=?",
                    (supply, strength, status, u["id"]))
    con.commit()


def order_move(con, user_id, uid, dest, now):
    u = _unit(con, uid)
    if u is None or u["status"] == "dead":
        return False, "این نیرو وجود نداره"
    if owner_of(con, u["country"]) != user_id:
        return False, "این نیرو مال تو نیست"
    if u["status"] != "idle":
        return False, "این نیرو الان مشغوله"
    if dest == u["location"]:
        return False, "نیرو همین الان اونجاست"

    home, spec = u["country"], UNITS[u["kind"]]
    dest_owner = owner_of(con, dest)
    if dest_owner and dest_owner != user_id and has_active(con, home, dest, "non_aggression", now) and not alliance.war_allowed(con, home, dest):
        return False, "با این کشور قرارداد عدم تعرض داری، حمله ممکن نیست"

    speed = spec["speed"]
    if speed == "land":
        route = land_route(u["location"], dest)
    elif speed == "sea":
        route = sea_route(u["location"], dest)
    else:
        r = best_route(u["location"], dest)
        route = None if r is None else {
            "mode": "air", "days": r["days"] * AIR_SPEED_FACTOR, "path": [u["location"], dest]
        }
    if route is None:
        return False, "مسیری برای این نیرو وجود نداره"

    if speed == "land":
        for mid in route["path"][1:-1]:
            if not has_active(con, home, mid, "military_transit", now):
                return False, f"کشور {COUNTRIES[mid]['name']} اجازه‌ی عبور نیرو از مرزش رو نداده"

    days = route["days"] * _season_mult(con, route["path"], now)
    fuel_need = u["strength"] * spec["fuel_per_day"] * days
    if get_stock(con, home, spec["fuel"]) < fuel_need:
        return False, "سوخت کافی برای حرکت نیست"
    add_stock(con, home, spec["fuel"], -fuel_need)

    arrive = now + days * SECONDS_PER_GAME_DAY
    con.execute("UPDATE units SET status='moving', dest=?, arrive_real=? WHERE id=?", (dest, arrive, uid))
    con.commit()
    minutes = round(days * SECONDS_PER_GAME_DAY / 60)
    return True, f"نیرو حرکت کرد؛ حدود {minutes} دقیقه‌ی واقعی طول می‌کشه"


def order_resupply(con, user_id, uid, amount, now):
    u = _unit(con, uid)
    if u is None or u["status"] == "dead":
        return False, "این نیرو وجود نداره"
    home = u["country"]
    if owner_of(con, home) != user_id:
        return False, "این نیرو مال تو نیست"
    if amount <= 0:
        return False, "مقدار باید بیشتر از صفر باشه"

    if u["location"] == home:
        if get_stock(con, home, "munitions") < amount:
            return False, "مهمات کافی نیست"
        add_stock(con, home, "munitions", -amount)
        con.execute("UPDATE units SET supply = MIN(?, supply + ?) WHERE id=?",
                    (MAX_SUPPLY, amount * SUPPLY_PER_MUNITION, uid))
        con.commit()
        return True, "تدارکات به نیرو رسید"

    plan, err = logistics.plan_shipment(con, home, u["location"], "munitions", amount, now)
    if err:
        return False, err
    eta = logistics.dispatch(con, home, u["location"], "munitions", amount, plan, now, unit_id=uid)
    return True, f"تدارکات فرستاده شد؛ حدود {round((eta - now) / 60)} دقیقه‌ی واقعی دیگه می‌رسه"


def process_arrivals(con, now):
    """رسیدن نیروها و جنگ. خروجی: لیست (user_id، پیام)"""
    reports = []
    rows = con.execute("SELECT * FROM units WHERE status='moving' AND arrive_real<=?", (now,)).fetchall()
    for u in rows:
        con.execute(
            "UPDATE units SET location=?, dest=NULL, arrive_real=NULL, status='idle' WHERE id=?",
            (u["dest"], u["id"]),
        )
        reports += _battle(con, u["id"], now)
    con.commit()
    return reports


def _battle(con, uid, now):
    att = _unit(con, uid)
    dest = att["location"]
    dest_name = COUNTRIES[dest]["name"]
    att_name = UNITS[att["kind"]]["name"]
    att_owner = owner_of(con, att["country"])

    defenders = [
        d for d in con.execute(
            "SELECT * FROM units WHERE location=? AND status='idle' AND strength>0 AND id!=? AND country!=?",
            (dest, uid, att["country"]),
        ).fetchall()
        if not has_active(con, att["country"], d["country"], "non_aggression", now)
    ]

    if not defenders:
        return [(att_owner, f"{att_name} به {dest_name} رسید و با مقاومتی روبه‌رو نشد.")]

    a_power = att["strength"] * UNITS[att["kind"]]["quality"] * (MORALE_BASE + _morale(con, att["country"])) * army_multiplier(con, att["country"])
    d_power = DEFENDER_BONUS * sum(
        d["strength"] * UNITS[d["kind"]]["quality"] * (MORALE_BASE + _morale(con, d["country"]))
        * army_multiplier(con, d["country"])
        for d in defenders
    )

    if a_power >= d_power:
        att_loss, def_loss = 0.5 * d_power / a_power, 1.0
        attacker_won = True
    else:
        att_loss, def_loss = 1.0, 0.5 * a_power / d_power
        attacker_won = False

    new_att = att["strength"] * (1 - att_loss)
    con.execute("UPDATE units SET strength=?, status=? WHERE id=?",
                (new_att, "dead" if new_att < DEAD_BELOW else "idle", uid))
    for d in defenders:
        new_d = d["strength"] * (1 - def_loss)
        con.execute("UPDATE units SET strength=?, status=? WHERE id=?",
                    (new_d, "dead" if new_d < DEAD_BELOW else "idle", d["id"]))

    reports = []
    if attacker_won:
        reports.append((att_owner, f"در {dest_name} پیروز شدی. {att_name} باقی‌مونده: {round(new_att, 1)}"))
    else:
        reports.append((att_owner, f"در {dest_name} شکست خوردی. {att_name} از دست رفت یا ضعیف شد."))
    notified = set()
    for d in defenders:
        owner = owner_of(con, d["country"])
        if owner and owner not in notified:
            notified.add(owner)
            text = "نیروی تو در " + dest_name + " حمله رو دفع کرد." if not attacker_won else \
                "نیروی تو در " + dest_name + " شکست خورد."
            reports.append((owner, text))
    for dc in {d["country"] for d in defenders}:
        reports += alliance.record_attack(con, dc, att["country"])
    return reports


def list_units(con, code):
    return con.execute("SELECT * FROM units WHERE country=? AND status!='dead' ORDER BY id", (code,)).fetchall()


=================================================================
FILE: ww2bot/military_ui.py
=================================================================
import time

import bale
import military
import occupation
from clock import fa_digits
from economy import COUNTRIES, RESOURCES


def _my_country(con, user_id):
    row = con.execute("SELECT code FROM countries WHERE owner_id=?", (user_id,)).fetchone()
    return row["code"] if row else None


def _state(u):
    if u["status"] == "building":
        return "در حال ساخت"
    if u["status"] == "moving":
        return f"در حرکت به {COUNTRIES[u['dest']]['name']}"
    return "آماده"


def show_menu(con, code, chat_id):
    units = military.list_units(con, code)
    lines = ["🪖 نیروهای ارتش:"]
    if not units:
        lines.append("- هنوز نیرویی نداری")
    for u in units:
        name = military.UNITS[u["kind"]]["name"]
        lines.append(
            f"#{u['id']} {name} | قدرت {fa_digits(round(u['strength'], 1))} | "
            f"مکان {COUNTRIES[u['location']]['name']} | تدارکات {fa_digits(round(u['supply']))}٪ | {_state(u)}"
        )
    keyboard = [
        [{"text": "ساخت نیرو", "callback_data": "mil_build"}],
        [{"text": "حرکت نیرو", "callback_data": "mil_move"}],
        [{"text": "ارسال تدارکات", "callback_data": "mil_resup"}],
        [{"text": "اشغال کشور", "callback_data": "mil_occupy"}],
        [{"text": "کشورهای تحت کنترل", "callback_data": "oc_menu"}],
    ]
    bale.send(chat_id, "\n".join(lines), keyboard)


def handle(con, user_id, chat_id, data, sessions):
    if data.startswith(("occ_", "oc_")) or data == "mil_occupy":
        return handle_occupation(con, user_id, chat_id, data)
    code = _my_country(con, user_id)
    if not code:
        bale.send(chat_id, "اول یه کشور بگیر.")
        return

    if data == "mil_menu":
        show_menu(con, code, chat_id)

    elif data == "mil_build":
        keyboard = [[{"text": spec["name"], "callback_data": f"mil_build:{k}"}]
                    for k, spec in military.UNITS.items()]
        bale.send(chat_id, "کدوم نیرو رو بسازی؟", keyboard)

    elif data.startswith("mil_build:"):
        ok, msg = military.start_build(con, code, data.split(":", 1)[1], time.time())
        bale.send(chat_id, msg)

    elif data == "mil_move":
        idle = [u for u in military.list_units(con, code) if u["status"] == "idle"]
        if not idle:
            bale.send(chat_id, "نیروی آماده برای حرکت نداری.")
            return
        keyboard = [[{"text": f"#{u['id']} {military.UNITS[u['kind']]['name']} در {COUNTRIES[u['location']]['name']}",
                      "callback_data": f"mv_unit:{u['id']}"}] for u in idle]
        bale.send(chat_id, "کدوم نیرو رو حرکت بدی؟", keyboard)

    elif data.startswith("mv_unit:"):
        uid = data.split(":", 1)[1]
        keyboard = [[{"text": c["name"], "callback_data": f"mv_dest:{uid}:{c['code']}"}]
                    for c in [{"code": k, "name": v["name"]} for k, v in COUNTRIES.items()]]
        bale.send(chat_id, "به کدوم کشور؟", keyboard)

    elif data.startswith("mv_dest:"):
        _, uid, dest = data.split(":")
        ok, msg = military.order_move(con, user_id, int(uid), dest, time.time())
        bale.send(chat_id, msg)

    elif data == "mil_resup":
        units = [u for u in military.list_units(con, code) if u["location"] != code]
        if not units:
            bale.send(chat_id, "نیرویی خارج از خاک خودت نداری که تدارکات بخواد.")
            return
        keyboard = [[{"text": f"#{u['id']} {military.UNITS[u['kind']]['name']} در {COUNTRIES[u['location']]['name']}",
                      "callback_data": f"rs_unit:{u['id']}"}] for u in units]
        bale.send(chat_id, "تدارکات برای کدوم نیرو؟", keyboard)

    elif data.startswith("rs_unit:"):
        sessions[user_id] = {"flow": "resup", "unit": int(data.split(":", 1)[1]), "step": "amount"}
        bale.send(chat_id, f"چند واحد {RESOURCES['munitions']} بفرستم؟ فقط عدد بنویس.")


def _all_owner_ids(con):
    return [r[0] for r in con.execute("SELECT DISTINCT owner_id FROM countries WHERE owner_id IS NOT NULL").fetchall()]


def handle_occupation(con, user_id, chat_id, data):
    now = time.time()
    if data == "mil_occupy":
        code = _my_country(con, user_id)
        units = [u for u in military.list_units(con, code) if u["status"] == "idle" and u["location"] != code]
        if not units:
            bale.send(chat_id, "نیروی آماده‌ای خارج از خاکت نداری که اشغال کنه.")
            return
        keyboard = [[{"text": f"#{u['id']} در {COUNTRIES[u['location']]['name']}",
                      "callback_data": f"occ_unit:{u['id']}"}] for u in units]
        bale.send(chat_id, "کدوم نیرو کشور رو اشغال کنه؟", keyboard)

    elif data.startswith("occ_unit:"):
        ok, msg = occupation.order_occupy(con, user_id, int(data.split(":", 1)[1]), now)
        bale.send(chat_id, msg)

    elif data == "oc_menu":
        rows = occupation.controlled_by(con, user_id)
        if not rows:
            bale.send(chat_id, "هیچ کشور اشغال‌شده یا تحت کنترلی نداری.")
            return
        keyboard = [[{"text": COUNTRIES[r["code"]]["name"], "callback_data": f"oc_c:{r['code']}"}] for r in rows]
        bale.send(chat_id, "کدوم کشور؟", keyboard)

    elif data.startswith("oc_c:"):
        code = data.split(":", 1)[1]
        row = con.execute("SELECT * FROM countries WHERE code=?", (code,)).fetchone()
        ctrl = occupation.controller_of(row)
        have = occupation.garrison(con, ctrl, code)
        need = occupation.garrison_need(row)
        lines = [
            f"🏳️ {COUNTRIES[code]['name']}",
            f"حالت: {occupation.SETTLE_LABEL.get(row['mode'], 'اشغال') if row['mode'] != 'occupied' else 'تحت اشغال'}",
            f"مقاومت مردم: {fa_digits(round(row['resistance']))}٪",
            f"رضایت: {fa_digits(round(row['satisfaction']))} از ۱۰۰",
            f"نیروی نگهدارنده: {fa_digits(round(have))} از {fa_digits(round(need))} لازم",
            f"سیاست فعلی: {occupation.POLICY_LABEL.get(row['policy'], row['policy'])}",
        ]
        keyboard = []
        if row["mode"] in ("occupied", "colony"):
            keyboard.append([{"text": label, "callback_data": f"oc_p:{code}:{key}"}
                             for key, label in occupation.POLICY_LABEL.items()][:2])
            keyboard.append([{"text": label, "callback_data": f"oc_p:{code}:{key}"}
                             for key, label in occupation.POLICY_LABEL.items()][2:])
        if row["mode"] == "occupied":
            keyboard.append([{"text": label, "callback_data": f"oc_s:{code}:{key}"}
                             for key, label in occupation.SETTLE_LABEL.items()][:2])
            keyboard.append([{"text": label, "callback_data": f"oc_s:{code}:{key}"}
                             for key, label in occupation.SETTLE_LABEL.items()][2:])
        bale.send(chat_id, "\n".join(lines), keyboard or None)

    elif data.startswith("oc_p:"):
        _, code, policy = data.split(":")
        ok, msg, broadcast = occupation.order_policy(con, user_id, code, policy, now)
        bale.send(chat_id, msg)
        if ok and broadcast:
            for uid in _all_owner_ids(con):
                bale.send(uid, broadcast)

    elif data.startswith("oc_s:"):
        _, code, choice = data.split(":")
        ok, msg, _ = occupation.order_settle(con, user_id, code, choice, now)
        bale.send(chat_id, msg)


def handle_text(con, user_id, chat_id, text, s, sessions):
    try:
        amount = float(text.replace(",", "."))
    except ValueError:
        bale.send(chat_id, "فقط عدد بفرست.")
        return
    sessions.pop(user_id, None)
    ok, msg = military.order_resupply(con, user_id, s["unit"], amount, time.time())
    bale.send(chat_id, msg)


=================================================================
FILE: ww2bot/mining.py
=================================================================
import json
import os
import random

from economy import RESOURCES, add_stock, get_stock, owner_of
from occupation import RAW
from research import has_tech

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
with open(os.path.join(DATA_DIR, "reserves.json"), encoding="utf-8") as f:
    RESERVES = json.load(f)

SURVEY_DAYS = 365
SURVEY_COST = 5
SURVEY_SCIENTISTS = 5
MINE_COST = 25
MINE_BUILD_DAYS = 365
MINE_WORKERS = 1000
FALLBACK_SIZE = 2000     # کشوری که ذخیره‌ای نداره، یه ذخیره‌ی کوچیک پیدا می‌کنه (شانسش خیلی کمه)


def _weight_size(code, res):
    w, size = RESERVES.get(code, {}).get(res, [0.0, 0])
    return w, size


def start_survey(con, user_id, code, res, now):
    if owner_of(con, code) != user_id:
        return False, "این کشور مال تو نیست"
    if res not in RAW:
        return False, "فقط منابع خام قابل اکتشافن"
    if con.execute("SELECT 1 FROM surveys WHERE country=? AND resource=?", (code, res)).fetchone():
        return False, "اکتشاف این منبع الان در جریانه"
    if get_stock(con, code, "scientists") < SURVEY_SCIENTISTS:
        return False, "دانشمند کافی برای اکتشاف نداری"
    budget = con.execute("SELECT budget FROM countries WHERE code=?", (code,)).fetchone()["budget"]
    if budget < SURVEY_COST:
        return False, "بودجه‌ی کافی نداری"
    add_stock(con, code, "scientists", -SURVEY_SCIENTISTS)
    con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (SURVEY_COST, code))
    con.execute("INSERT INTO surveys (country, resource, days_left) VALUES (?, ?, ?)", (code, res, SURVEY_DAYS))
    con.commit()
    return True, f"اکتشاف {RESOURCES[res]} شروع شد"


def advance_surveys(con, days, rng=random):
    msgs = []
    if not days or days <= 0:
        return msgs
    for s in con.execute("SELECT * FROM surveys").fetchall():
        left = s["days_left"] - days
        if left > 0:
            con.execute("UPDATE surveys SET days_left=? WHERE country=? AND resource=?",
                        (left, s["country"], s["resource"]))
            continue
        con.execute("DELETE FROM surveys WHERE country=? AND resource=?", (s["country"], s["resource"]))
        weight, size = _weight_size(s["country"], s["resource"])
        p = 0.02 + weight * 0.7 + (0.1 if has_tech(con, s["country"], "mining_1") else 0.0)
        owner = owner_of(con, s["country"])
        if rng.random() < min(0.95, p):
            found = size or FALLBACK_SIZE
            con.execute(
                "INSERT INTO deposits (country, resource, remaining) VALUES (?, ?, ?)"
                " ON CONFLICT(country, resource) DO UPDATE SET remaining=remaining+?",
                (s["country"], s["resource"], found, found),
            )
            if owner:
                msgs.append((owner, f"ذخیره‌ی {RESOURCES[s['resource']]} کشف شد! حالا می‌تونی معدن بسازی."))
        elif owner:
            msgs.append((owner, f"اکتشاف {RESOURCES[s['resource']]} نتیجه‌ای نداشت."))
    con.commit()
    return msgs


def deposits(con, code):
    return con.execute("SELECT * FROM deposits WHERE country=? AND remaining>0", (code,)).fetchall()


def start_mine(con, user_id, code, res, now):
    if owner_of(con, code) != user_id:
        return False, "این کشور مال تو نیست"
    dep = con.execute("SELECT remaining FROM deposits WHERE country=? AND resource=?", (code, res)).fetchone()
    if dep is None or dep["remaining"] <= 0:
        return False, "ذخیره‌ی قابل استخراجی برای این منبع نداری"
    budget = con.execute("SELECT budget FROM countries WHERE code=?", (code,)).fetchone()["budget"]
    if budget < MINE_COST:
        return False, "بودجه‌ی کافی برای معدن نداری"
    con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (MINE_COST, code))
    con.execute(
        "INSERT INTO factories (country, kind, status, days_left, workers, resource)"
        " VALUES (?, 'mine', 'building', ?, ?, ?)",
        (code, MINE_BUILD_DAYS, MINE_WORKERS, res),
    )
    con.commit()
    return True, f"ساخت معدن {RESOURCES[res]} شروع شد"


=================================================================
FILE: ww2bot/occupation.py
=================================================================
import alliance
from diplomacy import has_active
from economy import COUNTRIES, RESOURCES, add_stock, get_stock, owner_of

RAW = ["iron", "coal", "crude_oil", "bauxite", "copper", "nickel", "tungsten", "rubber_raw",
       "cotton", "wheat", "rice", "meat", "wood"]

EXTRACT_RATE = 0.01          # درصد استخراج روزانه از موجودی مواد خام
UPKEEP_PER_DAY = 0.5         # هزینه‌ی روزانه‌ی اشغال برای اشغالگر
GARRISON_PER_THOUSAND = 0.01 # قدرت لازم نیروی نگهدارنده به ازای هر هزار نفر
SETTLE_COST = 30             # هزینه‌ی تعیین تکلیف بعد از فتح
INFAMY_PER_DAY = {"repress": 0.3, "food_cut": 0.5}
INFAMY_DECAY_PER_DAY = 0.01
INFAMY_SATISFACTION_HIT = 0.02

# اثر روزانه‌ی هر سیاست روی رضایت مردم اون منطقه
POLICY_DRIFT = {"rights": 0.5, "extract": -0.5, "repress": -1.5, "food_cut": -2.0}
POLICY_LABEL = {"rights": "حقوق و آزادی", "extract": "استخراج", "repress": "سرکوب", "food_cut": "قطع غذا"}
SETTLE_LABEL = {"independent": "استقلال", "puppet": "دست‌نشانده", "colony": "مستعمره", "annex": "الحاق کامل"}
OCCUPIED_MODES = ("occupied", "colony", "puppet", "annexed")


def _row(con, code):
    return con.execute("SELECT * FROM countries WHERE code=?", (code,)).fetchone()


def controller_of(row):
    return row["controller"] or row["code"]


def garrison_need(row):
    return row["population"] * GARRISON_PER_THOUSAND


def garrison(con, controller, code):
    return sum(r["strength"] for r in con.execute(
        "SELECT strength FROM units WHERE country=? AND location=? AND status='idle'", (controller, code)
    ).fetchall())


def _has_enemy_units(con, code, attacker, now):
    rows = con.execute(
        "SELECT DISTINCT country FROM units WHERE location=? AND status='idle' AND strength>0 AND country!=?",
        (code, attacker),
    ).fetchall()
    return any(not has_active(con, attacker, r["country"], "non_aggression", now) for r in rows)


def _infamy(con, code):
    row = con.execute("SELECT infamy FROM reputation WHERE country=?", (code,)).fetchone()
    return row["infamy"] if row else 0.0


def _add_infamy(con, code, delta):
    con.execute("INSERT INTO reputation (country, infamy) VALUES (?, ?)"
                " ON CONFLICT(country) DO UPDATE SET infamy=MAX(0, infamy+?)", (code, delta, delta))


def order_occupy(con, user_id, uid, now):
    u = con.execute("SELECT * FROM units WHERE id=?", (uid,)).fetchone()
    if u is None or u["status"] != "idle":
        return False, "این نیرو آماده‌ی اشغال نیست"
    if owner_of(con, u["country"]) != user_id:
        return False, "این نیرو مال تو نیست"
    code = u["location"]
    if code == u["country"]:
        return False, "این کشور خود خودته"
    if owner_of(con, code) == user_id:
        return False, "این کشور مال خودته"
    row = _row(con, code)
    if row["mode"] not in ("free", "independent"):
        return False, "این کشور الان زیر کنترل یه کشور دیگه‌ست"
    if _has_enemy_units(con, code, u["country"], now):
        return False, "هنوز نیروی دشمن توی این کشوره"
    if has_active(con, u["country"], code, "non_aggression", now):
        return False, "با این کشور قرارداد عدم تعرض داری"

    con.execute(
        "UPDATE countries SET controller=?, mode='occupied', resistance=0, policy='rights', original_owner=? WHERE code=?",
        (u["country"], row["owner_id"], code),
    )
    con.commit()
    need = round(garrison_need(row))
    return True, f"{COUNTRIES[code]['name']} اشغال شد. برای نگه داشتنش حداقل {need} واحد قدرت نیروی نگهدارنده لازمه."


def _liberate(con, row, msgs):
    code = row["code"]
    con.execute(
        "UPDATE countries SET mode='free', controller=NULL, resistance=0, owner_id=?, policy='rights' WHERE code=?",
        (row["original_owner"], code),
    )
    name = COUNTRIES[code]["name"]
    if row["original_owner"]:
        msgs.append((row["original_owner"], f"{name} آزاد شد! شورش مردم اشغالگر رو بیرون کرد."))
    ctrl_owner = owner_of(con, controller_of(row))
    if ctrl_owner:
        msgs.append((ctrl_owner, f"شورش در {name} سرکوب‌ناپذیر شد و کنترل از دستت رفت."))


def advance(con, now, days):
    """اثر روزانه‌ی اشغال: مقاومت، رضایت، استخراج، هزینه، تنفر. خروجی: پیام‌ها"""
    msgs = []
    if not days or days <= 0:
        return msgs

    for row in con.execute("SELECT * FROM countries WHERE mode IN ('occupied','colony','puppet','annexed')").fetchall():
        code = row["code"]
        ctrl = controller_of(row)
        mode = row["mode"]
        policy = row["policy"] if mode in ("occupied", "colony") else "rights"

        # هزینه‌ی اشغال
        con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (UPKEEP_PER_DAY * days, ctrl))

        # رضایت مردم اون منطقه
        sat = row["satisfaction"] + POLICY_DRIFT.get(policy, 0) * days
        sat = max(0.0, min(100.0, sat))
        con.execute("UPDATE countries SET satisfaction=? WHERE code=?", (sat, code))

        if mode == "occupied":
            need = garrison_need(row)
            have = garrison(con, ctrl, code)
            ratio = min(1.0, have / need) if need > 0 else 1.0
            res = row["resistance"]
            if ratio < 1:
                res += (1 - ratio) * 1.0 * days
            else:
                res -= 0.3 * days
            if sat < 40:
                res += 0.5 * days
            if policy == "repress":
                res -= 2.0 * days
            res = max(0.0, min(100.0, res))
            con.execute("UPDATE countries SET resistance=? WHERE code=?", (res, code))
            if res >= 100:
                _liberate(con, row, msgs)
                continue

        if mode == "colony" and policy == "extract":
            for r in RAW:
                amt = get_stock(con, code, r) * EXTRACT_RATE * days
                if amt > 0:
                    add_stock(con, code, r, -amt)
                    kept = alliance.take_conquest_share(con, ctrl, amt)
                    add_stock(con, ctrl, r, kept)

        if mode in ("occupied", "colony") and policy == "food_cut":
            add_stock(con, code, "food", -get_stock(con, code, "food"))

        if mode in ("occupied", "colony") and policy in INFAMY_PER_DAY:
            _add_infamy(con, ctrl, INFAMY_PER_DAY[policy] * days)

    # تنفر جهانی روی رضایت خود اشغالگر اثر می‌ذاره و کم‌کم می‌خوابه
    for r in con.execute("SELECT country, infamy FROM reputation WHERE infamy>0").fetchall():
        con.execute("UPDATE countries SET satisfaction=MAX(0, satisfaction-?) WHERE code=?",
                    (r["infamy"] * INFAMY_SATISFACTION_HIT * days, r["country"]))
        _add_infamy(con, r["country"], -INFAMY_DECAY_PER_DAY * days)

    con.commit()
    return msgs


def order_policy(con, user_id, code, policy, now):
    row = _row(con, code)
    if row is None or row["mode"] not in ("occupied", "colony"):
        return False, "این کشور زیر کنترل مستقیم نیست", None
    if owner_of(con, controller_of(row)) != user_id:
        return False, "این کشور مال تو نیست", None
    if policy not in POLICY_DRIFT:
        return False, "این سیاست وجود نداره", None
    con.execute("UPDATE countries SET policy=? WHERE code=?", (policy, code))
    con.commit()
    broadcast = None
    name = COUNTRIES[code]["name"]
    if policy == "food_cut":
        broadcast = f"گزارش قحطی: غذای {name} توسط اشغالگر قطع شده. بیانیه‌ی جهانی صادر شد."
    elif policy == "repress":
        broadcast = f"گزارش سرکوب در {name} منتشر شد. افکار عمومی جهان واکنش نشون می‌ده."
    return True, f"سیاست «{POLICY_LABEL[policy]}» در {name} اعمال شد", broadcast


def order_settle(con, user_id, code, choice, now):
    row = _row(con, code)
    if row is None or row["mode"] != "occupied":
        return False, "این کشور الان تحت اشغال نیست", None
    ctrl = controller_of(row)
    if owner_of(con, ctrl) != user_id:
        return False, "این کشور مال تو نیست", None
    if choice not in SETTLE_LABEL:
        return False, "این گزینه معتبر نیست", None
    if garrison(con, ctrl, code) < garrison_need(row):
        return False, "نیروی نگهدارنده کافی نیست", None
    if row["resistance"] >= 50:
        return False, "مقاومت مردم خیلی بالاست؛ اول آرومش کن", None
    budget = con.execute("SELECT budget FROM countries WHERE code=?", (ctrl,)).fetchone()["budget"]
    if budget < SETTLE_COST:
        return False, "بودجه‌ی کافی برای تعیین تکلیف نداری", None

    con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (SETTLE_COST, ctrl))
    if choice == "independent":
        con.execute(
            "UPDATE countries SET mode='independent', controller=NULL, resistance=0, owner_id=NULL,"
            " policy='rights', satisfaction=MIN(100, satisfaction+10) WHERE code=?", (code,))
    else:
        mode = {"puppet": "puppet", "colony": "colony", "annex": "annexed"}[choice]
        con.execute("UPDATE countries SET mode=?, owner_id=?, resistance=0 WHERE code=?",
                    (mode, user_id, code))
    con.commit()
    return True, f"{COUNTRIES[code]['name']} به حالت «{SETTLE_LABEL[choice]}» تبدیل شد", None


def controlled_by(con, user_id):
    rows = con.execute("SELECT * FROM countries WHERE mode IN ('occupied','colony','puppet','annexed')").fetchall()
    return [r for r in rows if owner_of(con, controller_of(r)) == user_id]


=================================================================
FILE: ww2bot/requirements.txt
=================================================================
requests>=2.31
pytest>=7.0


=================================================================
FILE: ww2bot/research.py
=================================================================
import json
import os

from economy import add_stock, get_stock, owner_of

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
with open(os.path.join(DATA_DIR, "tech.json"), encoding="utf-8") as f:
    TECH = json.load(f)


def researched(con, code):
    return {r["tech"] for r in con.execute("SELECT tech FROM country_tech WHERE country=?", (code,)).fetchall()}


def has_tech(con, code, tech):
    return tech in researched(con, code)


def university_ready(con, code):
    return con.execute(
        "SELECT 1 FROM factories WHERE country=? AND kind='university' AND status='operational'", (code,)
    ).fetchone() is not None


def available(con, code):
    done = researched(con, code)
    return [k for k, t in TECH.items() if k not in done and all(r in done for r in t["requires"])]


def start(con, user_id, code, key, now):
    if owner_of(con, code) != user_id:
        return False, "این کشور مال تو نیست"
    t = TECH.get(key)
    if t is None:
        return False, "این فناوری وجود نداره"
    if key not in available(con, code):
        return False, "پیش‌نیازهاش رو نداری یا قبلاً داریش"
    if con.execute("SELECT 1 FROM research_queue WHERE country=?", (code,)).fetchone():
        return False, "یه تحقیق دیگه الان در جریانه"
    if not university_ready(con, code):
        return False, "اول باید یه دانشگاه فعال داشته باشی"
    if get_stock(con, code, "scientists") < t["scientists"]:
        return False, f"دانشمند کافی نیست (لازم: {t['scientists']})"
    budget = con.execute("SELECT budget FROM countries WHERE code=?", (code,)).fetchone()["budget"]
    if budget < t["cost"]:
        return False, "بودجه‌ی کافی برای این تحقیق نداری"

    add_stock(con, code, "scientists", -t["scientists"])
    con.execute("UPDATE countries SET budget=budget-? WHERE code=?", (t["cost"], code))
    con.execute("INSERT INTO research_queue (country, tech, days_left) VALUES (?, ?, ?)",
                (code, key, t["days"]))
    con.commit()
    return True, f"تحقیق «{t['name']}» شروع شد"


def advance(con, days):
    msgs = []
    if not days or days <= 0:
        return msgs
    for q in con.execute("SELECT * FROM research_queue").fetchall():
        left = q["days_left"] - days
        if left <= 0:
            con.execute("INSERT OR IGNORE INTO country_tech (country, tech) VALUES (?, ?)",
                        (q["country"], q["tech"]))
            con.execute("DELETE FROM research_queue WHERE country=?", (q["country"],))
            owner = owner_of(con, q["country"])
            if owner:
                msgs.append((owner, f"تحقیق «{TECH[q['tech']]['name']}» تموم شد. 🎓"))
        else:
            con.execute("UPDATE research_queue SET days_left=? WHERE country=?", (left, q["country"]))
    con.commit()
    return msgs


=================================================================
FILE: ww2bot/science_ui.py
=================================================================
import time

import bale
import economy
import espionage
import mining
import research
from economy import COUNTRIES, RESOURCES
from occupation import RAW


def _my_country(con, user_id):
    row = con.execute("SELECT code FROM countries WHERE owner_id=?", (user_id,)).fetchone()
    return row["code"] if row else None


def show_menu(con, code, chat_id):
    lines = ["🔬 علم و جاسوسی"]
    q = con.execute("SELECT * FROM research_queue WHERE country=?", (code,)).fetchone()
    if q:
        lines.append(f"تحقیق در جریان: {research.TECH[q['tech']]['name']} (حدود {round(q['days_left'])} روز بازی مونده)")
    done = research.researched(con, code)
    lines.append(f"فناوری‌های داری: {len(done)} تا")
    keyboard = [
        [{"text": "تحقیق فناوری", "callback_data": "rd_menu"}],
        [{"text": "اکتشاف معدن", "callback_data": "ds_menu"}],
        [{"text": "ساخت معدن", "callback_data": "mn_menu"}],
        [{"text": "جاسوسی", "callback_data": "sp_menu"}],
    ]
    bale.send(chat_id, "\n".join(lines), keyboard)


def handle(con, user_id, chat_id, data, sessions):
    code = _my_country(con, user_id)
    if not code:
        bale.send(chat_id, "اول یه کشور بگیر.")
        return
    now = time.time()

    if data == "sci_menu":
        show_menu(con, code, chat_id)

    elif data == "rd_menu":
        keys = research.available(con, code)
        if not keys:
            bale.send(chat_id, "فناوری قابل تحقیقی برات نمونده.")
            return
        keyboard = [[{"text": research.TECH[k]["name"], "callback_data": f"rd_start:{k}"}] for k in keys]
        bale.send(chat_id, "کدوم فناوری رو تحقیق کنی؟", keyboard)

    elif data.startswith("rd_start:"):
        ok, msg = research.start(con, user_id, code, data.split(":", 1)[1], now)
        bale.send(chat_id, msg)

    elif data == "ds_menu":
        keyboard = [[{"text": RESOURCES[r], "callback_data": f"ds_start:{r}"}] for r in RAW]
        bale.send(chat_id, "کدوم منبع رو دنبال کنی؟", [keyboard[i:i + 2] for i in range(0, len(keyboard), 2)])

    elif data.startswith("ds_start:"):
        ok, msg = mining.start_survey(con, user_id, code, data.split(":", 1)[1], now)
        bale.send(chat_id, msg)

    elif data == "mn_menu":
        deps = mining.deposits(con, code)
        if not deps:
            bale.send(chat_id, "ذخیره‌ی قابل استخراجی نداری. اول اکتشاف کن.")
            return
        keyboard = [[{"text": RESOURCES[d["resource"]], "callback_data": f"mn_start:{d['resource']}"}] for d in deps]
        bale.send(chat_id, "معدن کدوم منبع؟", keyboard)

    elif data.startswith("mn_start:"):
        ok, msg = mining.start_mine(con, user_id, code, data.split(":", 1)[1], now)
        bale.send(chat_id, msg)

    elif data == "sp_menu":
        rows = con.execute(
            "SELECT code, name FROM countries WHERE code != ?", (code,)
        ).fetchall()
        keyboard = [[{"text": r["name"], "callback_data": f"sp_start:{r['code']}"}] for r in rows]
        bale.send(chat_id, "کدوم کشور رو جاسوسی کنی؟", keyboard)

    elif data.startswith("sp_start:"):
        ok, msg = espionage.start_spy(con, user_id, code, data.split(":", 1)[1], now)
        bale.send(chat_id, msg)


=================================================================
FILE: ww2bot/tests/test_alliance.py
=================================================================
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import alliance  # noqa: E402
import db  # noqa: E402
import economy  # noqa: E402
import military  # noqa: E402
import occupation  # noqa: E402
from clock import SECONDS_PER_GAME_DAY  # noqa: E402


def fresh():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "a.db")
    con = db.connect()
    economy.seed(con)
    con.execute("UPDATE countries SET owner_id=1 WHERE code='GER'")
    con.execute("UPDATE countries SET owner_id=2 WHERE code='FRA'")
    con.execute("UPDATE countries SET owner_id=3 WHERE code='UK'")
    con.execute("INSERT INTO country_tech (country, tech) VALUES ('GER','armor_1')")
    con.commit()
    return con


def test_create_join_accept():
    con = fresh()
    ok, _, aid = alliance.create(con, 1, "محور", "GER")
    assert ok
    ok, _, leader = alliance.request_join(con, 2, aid, "FRA")
    assert ok and leader == 1
    req = con.execute("SELECT id FROM join_requests").fetchone()[0]
    ok, _, _ = alliance.decide_join(con, 1, req, True)
    assert ok and alliance.alliance_of(con, "FRA") == aid


def test_only_leader_changes_rules():
    con = fresh()
    _, _, aid = alliance.create(con, 1, "محور", "GER")
    ok, _ = alliance.set_rule(con, 2, aid, "loans", False)
    assert not ok
    ok, _ = alliance.set_rule(con, 1, aid, "loans", False)
    assert ok and not alliance.rule_on(con, aid, "loans")


def test_conquest_share_goes_to_treasury():
    con = fresh()
    _, _, aid = alliance.create(con, 1, "محور", "GER")
    kept = alliance.take_conquest_share(con, "GER", 1000)
    assert abs(kept - 900) < 1e-6
    assert con.execute("SELECT treasury FROM alliances WHERE id=?", (aid,)).fetchone()[0] > 0


def test_loan_approved_then_repaid():
    con = fresh()
    _, _, aid = alliance.create(con, 1, "محور", "GER")
    con.execute("UPDATE alliances SET treasury=1000 WHERE id=?", (aid,))
    con.commit()
    ok, _, _ = alliance.request_loan(con, 1, "GER", 100, 10, 30)
    assert ok
    lid = con.execute("SELECT id FROM loans").fetchone()[0]
    ok, _, _ = alliance.decide_loan(con, 1, lid, True)
    assert ok
    alliance.advance(con, 31)
    assert con.execute("SELECT status FROM loans WHERE id=?", (lid,)).fetchone()[0] in ("repaid", "defaulted")


def test_attack_on_member_opens_war_even_with_non_aggression():
    con = fresh()
    _, _, aid = alliance.create(con, 1, "محور", "GER")
    con.execute("INSERT INTO alliance_members (alliance_id, country) VALUES (?, 'UK')", (aid,))
    con.commit()
    now = time.time()
    # UK (عضو اتحادیه) با FRA عدم تعرض داره؛ حمله‌ی FRA به UK باعث جنگ جمعی میشه
    tid, _ = __import__("diplomacy").propose(con, 3, "UK", "FRA", "non_aggression", 24, now)
    __import__("diplomacy").accept(con, tid, 2, now)
    alliance.record_attack(con, "UK", "FRA")
    assert alliance.war_allowed(con, "GER", "FRA")


=================================================================
FILE: ww2bot/tests/test_clock.py
=================================================================
import os
import sys
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from clock import SECONDS_PER_GAME_DAY, format_date_fa, game_date  # noqa: E402


def test_one_game_year_is_half_hour():
    assert abs(SECONDS_PER_GAME_DAY * 365 - 1800) < 1e-6


def test_start_date_is_invasion_of_poland():
    assert game_date(0, 0) == date(1939, 9, 1)


def test_one_year_later():
    # ۳۶۵ روز بازی بعد از ۱ سپتامبر ۱۹۳۹
    assert game_date(0, 1800 + 0.01) == date(1940, 8, 31)


def test_format_date_fa_uses_persian_digits_and_month_name():
    assert format_date_fa(date(1939, 9, 1)) == "۱ سپتامبر ۱۹۳۹"


=================================================================
FILE: ww2bot/tests/test_domestic.py
=================================================================
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import db  # noqa: E402
import domestic  # noqa: E402
import economy  # noqa: E402
import military  # noqa: E402


def fresh():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "d.db")
    con = db.connect()
    economy.seed(con)
    con.execute("UPDATE countries SET owner_id=1 WHERE code='GER'")
    con.execute("UPDATE countries SET owner_id=2 WHERE code='UK'")
    con.commit()
    return con


def test_taxes_fill_budget():
    con = fresh()
    before = con.execute("SELECT budget FROM countries WHERE code='UK'").fetchone()[0]
    domestic.advance(con, time.time(), 30)
    after = con.execute("SELECT budget FROM countries WHERE code='UK'").fetchone()[0]
    assert after != before


def test_compulsory_conscription_adds_manpower():
    con = fresh()
    domestic.order_setting(con, 1, "GER", "conscription", "compulsory")
    before = con.execute("SELECT labor_pool FROM countries WHERE code='GER'").fetchone()[0]
    domestic.advance(con, time.time(), 100)
    after = con.execute("SELECT labor_pool FROM countries WHERE code='GER'").fetchone()[0]
    assert after > before


def test_low_satisfaction_and_unemployment_raise_protest():
    con = fresh()
    con.execute("UPDATE countries SET satisfaction=10, labor_pool=90000 WHERE code='UK'")
    con.commit()
    domestic.advance(con, time.time(), 20)
    assert con.execute("SELECT protest FROM countries WHERE code='UK'").fetchone()[0] > 0


def test_government_change_costs_and_destabilizes():
    con = fresh()
    sat_before = con.execute("SELECT satisfaction FROM countries WHERE code='GER'").fetchone()[0]
    ok, msg = domestic.order_government(con, 1, "GER", "democracy", time.time())
    assert ok, msg
    row = con.execute("SELECT government, satisfaction, protest FROM countries WHERE code='GER'").fetchone()
    assert row["government"] == "democracy"
    assert row["satisfaction"] < sat_before and row["protest"] > 0


def test_nazi_army_bonus_and_state_productivity():
    con = fresh()
    assert abs(economy.army_multiplier(con, "GER") - 1.15) < 1e-9
    row = con.execute("SELECT * FROM countries WHERE code='GER'").fetchone()
    assert economy.prod_multiplier(row) > 0.95


=================================================================
FILE: ww2bot/tests/test_military.py
=================================================================
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import db  # noqa: E402
import diplomacy  # noqa: E402
import economy  # noqa: E402
import military  # noqa: E402
from clock import SECONDS_PER_GAME_DAY  # noqa: E402


def fresh():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "m.db")
    con = db.connect()
    economy.seed(con)
    con.execute("UPDATE countries SET owner_id=1 WHERE code='GER'")
    con.execute("UPDATE countries SET owner_id=2 WHERE code='FRA'")
    con.execute("UPDATE countries SET owner_id=3 WHERE code='USSR'")
    # فناوری زرهی پایه برای ساخت تانک
    con.execute("INSERT INTO country_tech (country, tech) VALUES ('GER', 'armor_1')")
    con.execute("INSERT INTO country_tech (country, tech) VALUES ('FRA', 'armor_1')")
    con.commit()
    return con


def build_factory(con, code, kind):
    con.execute("INSERT INTO factories (country, kind, status, days_left, workers) VALUES (?,?,'operational',0,100)",
                (code, kind))
    con.commit()


def finish_build(con, now):
    military.advance(con, now, 10000)


def test_cannot_build_tank_without_factory():
    con = fresh()
    ok, msg = military.start_build(con, "GER", "tank", time.time())
    assert not ok and "کارخونه" in msg


def test_build_then_idle():
    con = fresh()
    build_factory(con, "GER", "armor_factory")
    now = time.time()
    ok, _ = military.start_build(con, "GER", "tank", now)
    assert ok
    assert con.execute("SELECT status FROM units").fetchone()[0] == "building"
    finish_build(con, now)
    assert con.execute("SELECT status FROM units").fetchone()[0] == "idle"


def test_non_aggression_blocks_attack():
    con = fresh()
    now = time.time()
    tid, _ = diplomacy.propose(con, 1, "GER", "FRA", "non_aggression", 24, now)
    diplomacy.accept(con, tid, 2, now)
    build_factory(con, "GER", "armor_factory")
    military.start_build(con, "GER", "infantry", now)
    finish_build(con, now)
    uid = con.execute("SELECT id FROM units").fetchone()[0]
    ok, msg = military.order_move(con, 1, uid, "FRA", now)
    assert not ok and "عدم تعرض" in msg


def test_move_and_battle_defender_wins_when_stronger():
    con = fresh()
    now = time.time()
    build_factory(con, "GER", "armor_factory")
    military.start_build(con, "GER", "tank", now)
    military.start_build(con, "FRA", "infantry", now)
    finish_build(con, now)
    ger_tank = con.execute("SELECT id FROM units WHERE country='GER'").fetchone()[0]
    # دفاع فرانسه: چند پیاده نظام
    for _ in range(3):
        con.execute("INSERT INTO units (country, kind, strength, status, days_left, location, dest, arrive_real, supply)"
                    " VALUES ('FRA','infantry',200,'idle',0,'FRA',NULL,NULL,100)")
    con.commit()
    ok, msg = military.order_move(con, 1, ger_tank, "FRA", now)
    assert ok, msg
    later = now + 100 * SECONDS_PER_GAME_DAY
    reports = military.process_arrivals(con, later)
    assert reports, "باید گزارش جنگ داشته باشه"
    assert any(owner == 2 for owner, _ in reports)


def test_resupply_at_home_adds_supply():
    con = fresh()
    now = time.time()
    build_factory(con, "GER", "armor_factory")
    military.start_build(con, "GER", "infantry", now)
    finish_build(con, now)
    uid = con.execute("SELECT id FROM units").fetchone()[0]
    con.execute("UPDATE units SET supply=10 WHERE id=?", (uid,))
    con.commit()
    ok, _ = military.order_resupply(con, 1, uid, 20, now)
    assert ok
    assert con.execute("SELECT supply FROM units WHERE id=?", (uid,)).fetchone()[0] > 10


=================================================================
FILE: ww2bot/tests/test_occupation.py
=================================================================
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import db  # noqa: E402
import economy  # noqa: E402
import military  # noqa: E402
import occupation  # noqa: E402
from clock import SECONDS_PER_GAME_DAY  # noqa: E402


def fresh():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "o.db")
    con = db.connect()
    economy.seed(con)
    con.execute("UPDATE countries SET owner_id=1 WHERE code='GER'")
    con.execute("UPDATE countries SET owner_id=2 WHERE code='FRA'")
    con.commit()
    return con


def add_units(con, country, location, kind, count):
    for _ in range(count):
        con.execute(
            "INSERT INTO units (country, kind, strength, status, days_left, location, dest, arrive_real, supply)"
            " VALUES (?, ?, ?, 'idle', 0, ?, NULL, NULL, 100)",
            (country, kind, military.UNITS[kind]["strength"], location),
        )
    con.commit()


def test_occupy_without_enemy_sets_mode():
    con = fresh()
    add_units(con, "GER", "FRA", "tank", 1)
    uid = con.execute("SELECT id FROM units").fetchone()[0]
    ok, msg = occupation.order_occupy(con, 1, uid, time.time())
    assert ok, msg
    row = con.execute("SELECT mode, controller FROM countries WHERE code='FRA'").fetchone()
    assert row["mode"] == "occupied" and row["controller"] == "GER"


def test_resistance_grows_without_garrison():
    con = fresh()
    add_units(con, "GER", "FRA", "tank", 1)
    uid = con.execute("SELECT id FROM units").fetchone()[0]
    occupation.order_occupy(con, 1, uid, time.time())
    occupation.advance(con, time.time(), 30)
    assert con.execute("SELECT resistance FROM countries WHERE code='FRA'").fetchone()[0] > 0


def test_settle_needs_garrison_then_independent():
    con = fresh()
    add_units(con, "GER", "FRA", "tank", 1)
    uid = con.execute("SELECT id FROM units").fetchone()[0]
    occupation.order_occupy(con, 1, uid, time.time())
    ok, _, _ = occupation.order_settle(con, 1, "FRA", "independent", time.time())
    assert not ok  # نیروی کافی نیست
    add_units(con, "GER", "FRA", "infantry", 5)  # ۵ × ۲۰۰ = ۱۰۰۰ > ۴۱۰
    ok, msg, _ = occupation.order_settle(con, 1, "FRA", "independent", time.time())
    assert ok, msg
    assert con.execute("SELECT mode, owner_id FROM countries WHERE code='FRA'").fetchone()["mode"] == "independent"


def test_colony_extracts_raw_materials():
    con = fresh()
    add_units(con, "GER", "FRA", "tank", 1)
    add_units(con, "GER", "FRA", "infantry", 5)
    uid = con.execute("SELECT id FROM units WHERE kind='tank'").fetchone()[0]
    occupation.order_occupy(con, 1, uid, time.time())
    ok, msg, _ = occupation.order_settle(con, 1, "FRA", "colony", time.time())
    assert ok, msg
    before_ger = economy.get_stock(con, "GER", "iron")
    occupation.order_policy(con, 1, "FRA", "extract", time.time())
    occupation.advance(con, time.time(), 10)
    assert economy.get_stock(con, "GER", "iron") > before_ger


=================================================================
FILE: ww2bot/tests/test_science.py
=================================================================
import os
import random
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import db  # noqa: E402
import economy  # noqa: E402
import espionage  # noqa: E402
import mining  # noqa: E402
import military  # noqa: E402
import research  # noqa: E402
from clock import SECONDS_PER_GAME_DAY  # noqa: E402


def fresh():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "s.db")
    con = db.connect()
    economy.seed(con)
    con.execute("UPDATE countries SET owner_id=1 WHERE code='GER'")
    con.execute("UPDATE countries SET owner_id=2 WHERE code='FRA'")
    con.commit()
    return con


def add_university(con, code):
    con.execute("INSERT INTO factories (country, kind, status, days_left, workers) VALUES (?,'university','operational',0,500)",
                (code,))
    con.commit()


def test_research_needs_university():
    con = fresh()
    ok, msg = research.start(con, 1, "GER", "engine_1", time.time())
    assert not ok and "دانشگاه" in msg


def test_research_completes_and_unlocks_tank():
    con = fresh()
    add_university(con, "GER")
    now = time.time()
    ok, msg = research.start(con, 1, "GER", "engine_1", now)
    assert ok, msg
    ok, _ = research.start(con, 1, "GER", "armor_1", now)
    assert not ok  # پیش‌نیاز هنوز نیست
    research.advance(con, 400)
    assert "engine_1" in research.researched(con, "GER")
    research.start(con, 1, "GER", "armor_1", now)
    research.advance(con, 400)
    assert "armor_1" in research.researched(con, "GER")

    con.execute("INSERT INTO factories (country, kind, status, days_left, workers) VALUES ('GER','armor_factory','operational',0,100)")
    con.commit()
    ok, msg = military.start_build(con, "GER", "tank", now)
    assert ok, msg


def test_tank_blocked_without_tech():
    con = fresh()
    con.execute("INSERT INTO factories (country, kind, status, days_left, workers) VALUES ('GER','armor_factory','operational',0,100)")
    con.commit()
    ok, msg = military.start_build(con, "GER", "tank", time.time())
    assert not ok and "فناوری" in msg


def test_survey_success_then_mine_produces_until_depleted():
    con = fresh()
    now = time.time()
    ok, _ = mining.start_survey(con, 1, "GER", "crude_oil", now)
    assert ok
    class AlwaysFind:
        def random(self):
            return 0.0
    mining.advance_surveys(con, 400, rng=AlwaysFind())
    deps = mining.deposits(con, "GER")
    assert any(d["resource"] == "crude_oil" for d in deps)

    con.execute("INSERT INTO factories (country, kind, status, days_left, workers, resource) VALUES ('GER','mine','operational',0,1000,'crude_oil')")
    con.commit()
    before = economy.get_stock(con, "GER", "crude_oil")
    economy.advance(con, now + 10 * SECONDS_PER_GAME_DAY)
    assert economy.get_stock(con, "GER", "crude_oil") > before


def test_spy_report_contains_units_and_factories():
    con = fresh()
    now = time.time()
    ok, msg = espionage.start_spy(con, 1, "GER", "FRA", now)
    assert ok, msg
    class NeverCaught:
        def random(self):
            return 0.99
    msgs = espionage.advance(con, now + 1000 * SECONDS_PER_GAME_DAY, rng=NeverCaught())
    reports = [t for u, t in msgs if u == 1]
    assert reports and "گزارش جاسوسی" in reports[0] and "نیروهای ارتش" in reports[0]


def test_spy_caught_notifies_both():
    con = fresh()
    now = time.time()
    espionage.start_spy(con, 1, "GER", "FRA", now)
    class AlwaysCaught:
        def random(self):
            return 0.0
    msgs = espionage.advance(con, now + 1000 * SECONDS_PER_GAME_DAY, rng=AlwaysCaught())
    users = {u for u, _ in msgs}
    assert 1 in users and 2 in users


=================================================================
FILE: ww2bot/tests/test_simulation.py
=================================================================
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import admin  # noqa: E402
import db  # noqa: E402
import economy  # noqa: E402
import engine  # noqa: E402
from clock import SECONDS_PER_GAME_DAY  # noqa: E402
from geography import LAND, SEA  # noqa: E402


def fresh_full():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "sim.db")
    con = db.connect()
    economy.seed(con)
    return con


def test_all_countries_reachable_from_germany():
    con = fresh_full()
    codes = [r["code"] for r in con.execute("SELECT code FROM countries").fetchall()]
    seen, stack = {"GER"}, ["GER"]
    while stack:
        u = stack.pop()
        for g in (LAND, SEA):
            for v, _ in g.get(u, []):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    assert set(codes) <= seen, set(codes) - seen


def test_ten_game_years_stay_sane():
    con = fresh_full()
    claimed = ["GER", "FRA", "USSR", "UK", "JPN", "USA", "ITA", "CHN", "TUR", "IRN"]
    for i, code in enumerate(claimed):
        con.execute("UPDATE countries SET owner_id=? WHERE code=?", (100 + i, code))
        for kind in ("farm", "steel_large", "refinery", "consumer_goods"):
            con.execute("INSERT INTO factories (country, kind, status, days_left, workers) VALUES (?, ?, 'operational', 0, 500)",
                        (code, kind))
    con.commit()

    start = economy.start_real(con)
    t0 = time.time()
    steps = 120                      # هر قدم ۳۰ روز بازی؛ یعنی ده سال
    for i in range(1, steps + 1):
        now = start + i * 30 * SECONDS_PER_GAME_DAY
        engine.tick(con, now)

    elapsed = time.time() - t0
    assert elapsed < 60, f"خیلی کنده: {elapsed:.1f}s"

    rows = con.execute("SELECT * FROM countries").fetchall()
    for r in rows:
        assert 0 <= r["satisfaction"] <= 100, (r["code"], r["satisfaction"])
        assert 0 <= r["protest"] <= 100, (r["code"], r["protest"])
        assert r["population"] > 0, r["code"]
        assert r["labor_pool"] >= 0, r["code"]
    assert con.execute("SELECT MIN(amount) FROM stock").fetchone()[0] >= 0


def test_admin_give_and_free():
    con = fresh_full()
    out = admin.handle(con, "/admin_give GER steel 50")
    assert "اضافه شد" in out
    before = economy.get_stock(con, "GER", "steel")
    con.execute("UPDATE countries SET owner_id=5 WHERE code='FRA'")
    con.commit()
    out = admin.handle(con, "/admin_free FRA")
    assert "آزاد" in out
    assert con.execute("SELECT owner_id FROM countries WHERE code='FRA'").fetchone()[0] is None
    assert economy.get_stock(con, "GER", "steel") == before


=================================================================
FILE: ww2bot/tests/test_trade_flow.py
=================================================================
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["WW2_DB"] = os.path.join(tempfile.mkdtemp(), "test.db")

import db  # noqa: E402
import diplomacy  # noqa: E402
import economy  # noqa: E402
import geography  # noqa: E402
import logistics  # noqa: E402
import trade  # noqa: E402


def fresh():
    # هر تست یه دیتابیس تازه داره تا تست‌ها روی هم اثر نذارن
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "t.db")
    con = db.connect()
    economy.seed(con)
    con.execute("UPDATE countries SET owner_id=1 WHERE code='GER'")
    con.execute("UPDATE countries SET owner_id=2 WHERE code='FRA'")
    con.execute("UPDATE countries SET owner_id=3 WHERE code='USSR'")
    con.commit()
    return con


def test_route_land_and_sea():
    r = geography.best_route("GER", "FRA")
    assert r["mode"] == "land" and r["path"] == ["GER", "FRA"]
    r = geography.best_route("UK", "USSR")
    assert r is not None


def test_route_through_intermediate_needs_treaty():
    con = fresh()
    now = time.time()
    # USSR -> GER -> FRA: GER باید اجازه بده
    plan, err = logistics.plan_shipment(con, "USSR", "FRA", "steel", 10, now)
    if geography.best_route("USSR", "FRA")["mode"] == "land":
        assert plan is None and "اجازه" in err


def test_treaty_then_transit_allowed():
    con = fresh()
    now = time.time()
    tid, err = diplomacy.propose(con, 1, "GER", "USSR", "export_transit", 24, now)
    assert err is None
    ok, _ = diplomacy.accept(con, tid, 3, now)
    assert ok
    assert diplomacy.has_active(con, "GER", "USSR", "export_transit", now + 1)


def test_trade_accept_moves_goods_after_delay():
    con = fresh()
    now = time.time()
    tid, err = trade.create_request(con, 1, "GER", "FRA", "steel", 100, "food", 50, now)
    assert err is None
    ok, msg = trade.accept(con, tid, 2, now)
    assert ok, msg
    # هنوز نرسیده
    assert economy.get_stock(con, "FRA", "steel") == 7000
    later = now + 10 * economy.SECONDS_PER_GAME_DAY + 1
    arrived = logistics.process_arrivals(con, later)
    assert any(r == "steel" for _, r, _ in arrived)


=================================================================
FILE: ww2bot/trade.py
=================================================================
from config import TRADE_DEADLINE_S
from economy import owner_of
from geography import best_route
from logistics import dispatch, plan_shipment


def create_request(con, user_id, from_code, to_code, offer_res, offer_amt, want_res, want_amt, now):
    if owner_of(con, from_code) != user_id:
        return None, "این کشور مال تو نیست"
    if owner_of(con, to_code) is None:
        return None, "کشور طرف مقابل بازیکن نداره، پس نمی‌تونه جواب بده"
    if from_code == to_code:
        return None, "نمی‌شه با خودت تبادل کنی"
    if offer_amt <= 0 or want_amt <= 0:
        return None, "مقدار باید بیشتر از صفر باشه"
    if best_route(from_code, to_code) is None:
        return None, "بین این دو کشور مسیری وجود نداره"
    cur = con.execute(
        "INSERT INTO trades (proposer_country, target_country, offer_res, offer_amt, want_res, want_amt,"
        " status, deadline_real, created_by) VALUES (?, ?, ?, ?, ?, ?, 'pending', ?, ?)",
        (from_code, to_code, offer_res, offer_amt, want_res, want_amt, now + TRADE_DEADLINE_S, user_id),
    )
    con.commit()
    return cur.lastrowid, None


def get_trade(con, trade_id):
    return con.execute("SELECT * FROM trades WHERE id=?", (trade_id,)).fetchone()


def accept(con, trade_id, user_id, now):
    t = get_trade(con, trade_id)
    if t is None or t["status"] != "pending":
        return False, "این درخواست دیگه معتبر نیست"
    if owner_of(con, t["target_country"]) != user_id:
        return False, "این درخواست برای تو نیست"
    if now > t["deadline_real"]:
        con.execute("UPDATE trades SET status='expired' WHERE id=?", (trade_id,))
        con.commit()
        return False, "مهلت پاسخ تموم شده"

    proposer, target = t["proposer_country"], t["target_country"]
    plan_a, err = plan_shipment(con, proposer, target, t["offer_res"], t["offer_amt"], now)
    if err:
        con.execute("UPDATE trades SET status='failed' WHERE id=?", (trade_id,))
        con.commit()
        return False, f"معامله انجام نشد: {err}"
    plan_b, err = plan_shipment(con, target, proposer, t["want_res"], t["want_amt"], now)
    if err:
        con.execute("UPDATE trades SET status='failed' WHERE id=?", (trade_id,))
        con.commit()
        return False, f"معامله انجام نشد: {err}"

    dispatch(con, proposer, target, t["offer_res"], t["offer_amt"], plan_a, now)
    dispatch(con, target, proposer, t["want_res"], t["want_amt"], plan_b, now)
    con.execute("UPDATE trades SET status='accepted' WHERE id=?", (trade_id,))
    con.commit()
    return True, "معامله انجام شد، کالاها در راه‌ان"


def reject(con, trade_id, user_id):
    t = get_trade(con, trade_id)
    if t is None or t["status"] != "pending":
        return False, "این درخواست دیگه معتبر نیست"
    if owner_of(con, t["target_country"]) != user_id:
        return False, "این درخواست برای تو نیست"
    con.execute("UPDATE trades SET status='rejected' WHERE id=?", (trade_id,))
    con.commit()
    return True, "درخواست رد شد"


def expire_requests(con, now):
    """درخواست‌های بی‌جواب رو منقضی می‌کنه. خروجی: لیست پیام‌ها برای بازیکن‌ها"""
    messages = []
    rows = con.execute(
        "SELECT * FROM trades WHERE status='pending' AND deadline_real<?", (now,)
    ).fetchall()
    for t in rows:
        con.execute("UPDATE trades SET status='expired' WHERE id=?", (t["id"],))
        messages.append((t["created_by"], f"درخواست تبادل #{t['id']} منقضی شد."))
    con.commit()
    return messages


=================================================================
FILE: ww2bot/ww2bot.service
=================================================================
[Unit]
Description=WW2 strategy bot for Bale
After=network.target

[Service]
WorkingDirectory=/opt/ww2bot
Environment=BALE_BOT_TOKEN=CHANGE_ME
Environment=WW2_DB=/opt/ww2bot/game.db
Environment=WW2_ADMINS=CHANGE_ME_YOUR_BALE_ID
ExecStart=/usr/bin/python3 /opt/ww2bot/main.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target

