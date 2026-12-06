#!/usr/bin/env python3
"""Завантажує фото пристроїв у assets/devices/<ключ>.<ext>.

Джерела (src + alternates) беруться з DEVICE_PHOTOS в index.html.
Якщо файл для ключа вже є (наприклад, ти поклав свій) — він не перезаписується.
Якщо жодне джерело не відповіло — ключ пропускається, сайт покаже SVG-ілюстрацію.
Використання: python3 scripts/fetch_photos.py
"""
import re, sys, urllib.request, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "devices"
OUT.mkdir(parents=True, exist_ok=True)
html = (ROOT / "index.html").read_text(encoding="utf-8")

start = html.index("const DEVICE_PHOTOS={")
end = html.index("function selectedDevicePhoto")
block = html[start:end]

entries = {}
for m in re.finditer(r'^\s*(\w+):\{src:"([^"]+)"(.*)$', block, re.M):
    key, src, rest = m.groups()
    if key.startswith("generic"):
        continue
    alts = []
    am = re.search(r'alternates:\[(.*?)\]', rest)
    if am:
        alts = re.findall(r'"([^"]+)"', am.group(1))
    entries[key] = [u for u in [src] + alts if u.startswith("http")]
# комутатор з головної сторінки
sw = re.search(r'DEVICE_PHOTOS\.sw=\{src:"([^"]+)"', block)
if sw:
    entries["sw"] = [sw.group(1)]

EXT = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp"}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
ok, failed = [], []

for key, urls in entries.items():
    if any((OUT / f"{key}.{e}").exists() for e in ("jpg", "png", "webp", "jpeg")):
        print(f"[skip] {key}: файл уже є")
        ok.append(key)
        continue
    done = False
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "image/*,*/*;q=0.8"})
            with urllib.request.urlopen(req, timeout=25) as r:
                ctype = r.headers.get("Content-Type", "").split(";")[0].strip().lower()
                data = r.read()
            if ctype not in EXT or len(data) < 3000:
                raise ValueError(f"не схоже на фото ({ctype}, {len(data)} B)")
            (OUT / f"{key}.{EXT[ctype]}").write_bytes(data)
            print(f"[ ok ] {key}: {url}")
            ok.append(key); done = True
            break
        except Exception as e:
            print(f"[fail] {key}: {url} -> {e}")
    if not done:
        failed.append(key)

# демо-гіфка для головної сторінки
DEMO = OUT.parent / "demo.gif"
DEMO_URL = "https://i.ibb.co/cc0SSVn3/2026-12-0615-30-34-ezgif-com-speed.gif"
if DEMO.exists():
    print("[skip] demo.gif: файл уже є")
else:
    try:
        req = urllib.request.Request(DEMO_URL, headers={"User-Agent": UA, "Accept": "image/*,*/*;q=0.8"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        if not data.startswith(b"GIF8"):
            raise ValueError("це не GIF")
        DEMO.write_bytes(data)
        print(f"[ ok ] demo.gif ({len(data)//1024} KB)")
    except Exception as e:
        print(f"[fail] demo.gif -> {e}")

print(f"\nГотово: {len(ok)} з {len(entries)}. Без фото: {', '.join(failed) or '—'}")
sys.exit(0)  # не валимо деплой, якщо частина джерел недоступна
