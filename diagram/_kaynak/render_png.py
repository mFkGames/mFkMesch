"""SVG -> PNG (Edge headless). Kullanım: python render_png.py ../sistem_kablolama.svg"""
import sys, os, re, subprocess, tempfile, pathlib
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
for svg in sys.argv[1:]:
    svg = os.path.abspath(svg)
    head = open(svg, encoding="utf-8").read(400)
    w, h = map(int, re.search(r'viewBox="0 0 (\d+) (\d+)"', head).groups())
    html = pathlib.Path(tempfile.gettempdir()) / "mfk_render.html"
    html.write_text(f'<html><body style="margin:0;background:#0f172a"><img src="{pathlib.Path(svg).as_uri()}" style="width:{w}px;height:{h}px;display:block"></body></html>', encoding="utf-8")
    png = svg[:-4] + ".png"
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w},{h}", f"--screenshot={png}", html.as_uri()], check=True, capture_output=True)
    print("PNG:", png)
