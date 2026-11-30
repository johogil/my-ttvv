
import requests
import logging
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

# =====================================
# 基本配置
# =====================================

JSON_URL = "http://141.164.53.195/live/korea-live.json"

OUTPUT1 = Path("korea.m3u8")    # DIYP 格式
OUTPUT2 = Path("korea2.m3u8")   # 标准 M3U 格式

TIMEOUT = 30

# 排除的播放地址关键词
EXCLUDE_KEYWORDS = [
    "wavve",
    "file-1253962976.cos"
]

# =====================================
# 日志配置
# =====================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# =====================================
# URL 判断
# =====================================

def is_excluded(url):
    url_lower = url.lower()

    return any(
        keyword in url_lower
        for keyword in EXCLUDE_KEYWORDS
    )


def is_valid_url(url):
    if not isinstance(url, str):
        return False

    url = url.strip()

    if not url:
        return False

    if not url.lower().startswith(("http://", "https://")):
        return False

    if is_excluded(url):
        return False

    return True


def is_m3u8(url):
    if not is_valid_url(url):
        return False

    return ".m3u8" in url.lower()


def is_php(url):
    if not is_valid_url(url):
        return False

    path = urlparse(url).path.lower()

    return path.endswith(".php")


def is_channel_url(url):
    if not is_valid_url(url):
        return False

    return (
        "channel=" in url.lower()
        or is_m3u8(url)
        or is_php(url)
    )


# =====================================
# 提取 JSON 中的播放地址
# =====================================

def get_urls(uris):
    urls = []

    if isinstance(uris, list):
        candidates = uris

    elif isinstance(uris, dict):
        candidates = list(uris.values())

    elif isinstance(uris, str):
        candidates = [uris]

    else:
        return []

    for url in candidates:
        if not isinstance(url, str):
            continue

        url = url.strip()

        if is_channel_url(url):
            if url not in urls:
                urls.append(url)

    return urls


# =====================================
# DIYP：只提取 M3U8
# =====================================

def extract_diyp(uris):
    urls = get_urls(uris)

    for url in urls:
        if is_m3u8(url):
            return url

    return None


# =====================================
# 标准 M3U：优先 M3U8，其次 PHP
# =====================================

def extract_standard(uris):
    urls = get_urls(uris)

    # 优先选择 M3U8
    for url in urls:
        if is_m3u8(url):
            return url

    # 其次选择 PHP
    for url in urls:
        if is_php(url):
            return url

    # 最后兼容 channel= 类型
    for url in urls:
        if "channel=" in url.lower():
            return url

    return None


# =====================================
# 获取 JSON
# =====================================

def fetch_json():

    headers = {
        "User-Agent": "Mozilla/5.0 IPTV-Sync/1.0",
        "Accept": "application/json"
    }

    response = requests.get(
        JSON_URL,
        headers=headers,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    response.encoding = "utf-8"

    data = response.json()

    if not isinstance(data, list):
        raise ValueError("JSON 数据格式错误，预期为数组")

    if not data:
        raise ValueError("JSON 数据为空，取消更新")

    return data


# =====================================
# 生成 M3U 文件内容
# =====================================

def build_playlist(data):

    lines1 = ["#EXTM3U"]
    lines2 = ["#EXTM3U"]

    count1 = 0
    count2 = 0

    # 防止重复频道
    seen1 = set()
    seen2 = set()

    for item in data:

        if not isinstance(item, dict):
            continue

        name = item.get("name", "")

        if not isinstance(name, str):
            continue

        name = name.strip()

        uris = item.get("uris")

        if not name or not uris:
            continue

        # -----------------------------
        # DIYP 格式
        # -----------------------------

        url1 = extract_diyp(uris)

        if url1:

            key1 = (name, url1)

            if key1 not in seen1:

                lines1.append(f"{name},{url1}")

                seen1.add(key1)
                count1 += 1

        # -----------------------------
        # 标准 M3U 格式
        # -----------------------------

        url2 = extract_standard(uris)

        if url2:

            key2 = (name, url2)

            if key2 not in seen2:

                lines2.append(f"#EXTINF:-1,{name}")
                lines2.append(url2)

                seen2.add(key2)
                count2 += 1

    return lines1, lines2, count1, count2


# =====================================
# 安全写入文件
# =====================================

def save_file(path, lines):

    temp_path = path.with_suffix(path.suffix + ".tmp")

    try:

        content = "\n".join(lines) + "\n"

        temp_path.write_text(
            content,
            encoding="utf-8",
            newline="\n"
        )

        temp_path.replace(path)

    finally:

        if temp_path.exists():
            temp_path.unlink()


# =====================================
# 主程序
# =====================================

def run():

    logging.info("开始获取韩国 IPTV 数据")

    try:

        data = fetch_json()

        lines1, lines2, count1, count2 = build_playlist(data)

        # 两种格式都没有有效频道时，不覆盖旧文件
        if count1 == 0 and count2 == 0:
            raise ValueError("没有找到有效频道，保留旧文件")

        # 先生成临时文件，再替换正式文件
        save_file(OUTPUT1, lines1)
        save_file(OUTPUT2, lines2)

        logging.info("DIYP 频道数量: %s", count1)
        logging.info("标准 M3U 频道数量: %s", count2)

        logging.info("生成文件: %s", OUTPUT1)
        logging.info("生成文件: %s", OUTPUT2)

        logging.info("韩国 IPTV 同步成功")

    except Exception:

        logging.exception("韩国 IPTV 同步失败")

        raise


if __name__ == "__main__":
    run()
