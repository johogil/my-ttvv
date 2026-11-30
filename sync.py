
import urllib.request
from pathlib import Path

SOURCE = (
    "https://raw.githubusercontent.com/"
    "daguanjian/tv-m3u8/main/korea.m3u8"
)

OUTPUT = Path("korea.m3u")

req = urllib.request.Request(
    SOURCE,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(req, timeout=30) as response:
    content = response.read()

text = content.decode("utf-8-sig")

if not text.lstrip().startswith("#EXTM3U"):
    raise ValueError("源文件不是有效的 M3U 列表")

OUTPUT.write_text(text, encoding="utf-8")

print("M3U 更新成功")
