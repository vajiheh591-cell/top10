"""داده‌های ساختگی پیش‌نمایش را در demo/ می‌سازد و به data/ دست نمی‌زند."""
import csv
from pathlib import Path
d = Path(__file__).parent / "demo"; d.mkdir(exist_ok=True)
groups = [("آرایشگاه زنانه", "سالن نمونه", "رنگ و کوتاهی مو، کار با وقت قبلی"),
          ("مکانیک خودرو", "تعمیرگاه نمونه", "تنظیم موتور و تعویض روغن، عیب‌یابی با دستگاه")]
with open(d / "businesses.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow("id district category name address phone notes score checked_on sponsored sample".split())
    n = 0
    for cat, name, note in groups:
        for i, letter in enumerate(["الف","ب","پ","ت","ث","ج","چ","ح","خ","د"]):
            n += 1
            w.writerow([n, 15, cat, f"{name} {letter}", f"منطقه ۱۵، خیابان نمونه، پلاک {i+1}", "021-00000000", note, 90-i*3, "1405/10/02", 0, 1])
with open(d / "pages.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow("date district category slug title".split())
    w.writerow(["2026-12-24", 15, "آرایشگاه زنانه", "salon-15", "۱۰ آرایشگاه زنانه منتخب منطقه ۱۵"])
    w.writerow(["2026-12-25", 15, "مکانیک خودرو", "mechanic-15", "۱۰ مکانیک خودرو منتخب منطقه ۱۵"])
