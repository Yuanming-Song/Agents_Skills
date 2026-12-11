"""Render slides of a Slides-type artifact deck to PNG with headless Firefox.

Usage: preview.py <project_dir> [slide_id ...] [--sheet] [--step=N]
  --step=N: show click steps (class="fragment", data-fragment-index) up to N only; default shows all of them.
  <project_dir> holds deck.json, deck.css and slides/<id>.html (e.g. ~/deck_src/<deck>/project).
  No slide ids: render every slide in deck.json "order".
  --sheet: also write 4-up contact sheets (sheet_1.png ...) of the rendered slides.
Output: ~/deck_preview/<id>.png. Images referenced as /_blob/<id> must exist as ~/deck_preview/_blob/<id>.

The Firefox snap cannot read hidden directories or /tmp, so everything is written under ~/deck_preview.
VIEW below is the page recipe from the Slides type's viewer reference; re-check it there if a render looks unlike the page.
"""
import json, pathlib, subprocess, sys
STEP = next((int(a[7:]) for a in sys.argv[1:] if a.startswith("--step=")), 10**6)
args = [a for a in sys.argv[1:] if a != "--sheet" and not a.startswith("--step=")]; SHEET = "--sheet" in sys.argv
if not args: sys.exit(__doc__)
P = pathlib.Path(args[0]).expanduser(); OUT = pathlib.Path.home() / "deck_preview"; (OUT / "_blob").mkdir(parents=True, exist_ok=True)
VIEW = """* { margin: 0 }
body { font: 32px/1.2 sans-serif }
body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate }
section[hidden], aside, noscript { display: none !important }
h1 { font-size: 96px; font-weight: 600 }
h2 { font-size: 64px; font-weight: 600 }
h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
x-shape, x-icon, x-embed { display: block }
x-shape[kind="arrow-right"] { clip-path: polygon(0 30%, 62% 30%, 62% 0, 100% 50%, 62% 100%, 62% 70%, 0 70%); }
x-shape[kind="arrow-down"] { clip-path: polygon(30% 0, 70% 0, 70% 62%, 100% 62%, 50% 100%, 0 62%, 30% 62%); }
"""
css = (P / "deck.css").read_text()
ids = args[1:] or json.loads((P / "deck.json").read_text())["order"]
for sid in ids:
    sec = (P / "slides" / f"{sid}.html").read_text().replace('"/_blob/', '"_blob/')
    def _fr(m):
        t = m.group(0); k = __import__("re").search(r'data-fragment-index="(\d+)"', t)
        return t.replace('fragment"', 'fragment visible"', 1) if int(k.group(1) if k else 0) <= STEP else t
    sec = __import__("re").sub(r'<[^>]*\bclass="[^"]*\bfragment"[^>]*>', _fr, sec)
    missing = [b for b in __import__("re").findall(r'"_blob/([0-9a-f]+)"', sec) if not (OUT / "_blob" / b).exists()]
    (OUT / f"{sid}.html").write_text(f"<!doctype html><meta charset=utf-8><style>{VIEW}</style><style>{css}</style><body>{sec}</body>")
    subprocess.run(["firefox", "--headless", "--window-size=1920,1080", f"--screenshot={OUT}/{sid}.png", f"file://{OUT}/{sid}.html"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    print(sid, "ok" if (OUT / f"{sid}.png").exists() else "FAILED", ("missing images: " + ", ".join(missing)) if missing else "")
if SHEET:
    from PIL import Image
    for i in range(0, len(ids), 4):
        sheet = Image.new("RGB", (1932, 1092), "#333")
        for k, sid in enumerate(ids[i:i + 4]):
            sheet.paste(Image.open(OUT / f"{sid}.png").convert("RGB").resize((960, 540), Image.LANCZOS), ((k % 2) * 972, (k // 2) * 552))
        sheet.save(OUT / f"sheet_{i // 4 + 1}.png"); print(f"sheet_{i // 4 + 1}.png", ids[i:i + 4])
