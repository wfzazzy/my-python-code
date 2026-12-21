from pathlib import Path
import json
import requests

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)

url = "https://api.github.com/repos/wfzazzy/my-python-code"
try:
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    data = r.json()
except requests.exceptions.Timeout:
    print("超时了，稍后再试")
except requests.exceptions.RequestException as e:
    print("请求失败：", e)
else:
    print("状态码:", r.status_code)
    print("仓库:", data["full_name"])
    print("更新时间:", data["pushed_at"])
    (DATA / "repo.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print("已存到 data/repo.json")