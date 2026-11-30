
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

SOURCE_URL = (
    "https://raw.githubusercontent.com/"
    "daguanjian/tv-m3u8/main/korea2.m3u8"
)

OUTPUT_FILE = Path("korea.m3u")

def main():
    request = urllib.request.Request(
        SOURCE_URL,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read()

    text = content.decode("utf-8-sig")

    if not text.lstrip().startswith("#EXTM3U"):
        raise ValueError("上游文件不是有效的 M3U 文件")

    # 确保文件以 UTF-8 编码保存
    OUTPUT_FILE.write_text(text, encoding="utf-8")

    print("同步成功！")
    print("文件：", OUTPUT_FILE)
    print("更新时间：", datetime.now(timezone.utc).isoformat())

if __name__ == "__main__":
    main()
