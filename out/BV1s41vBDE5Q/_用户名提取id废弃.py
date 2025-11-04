# save as find_bili_space.py
import requests
import urllib.parse

def find_bilibili_space(username_at: str, pick_best=True, timeout=8):
    """
    输入: username_at: like "@fb9e265e-7ed8-4"
    返回: list of dicts: [{'uname': '显示名', 'mid': 1188004959, 'space': 'https://space.bilibili.com/1188004959'}, ...]
    pick_best: 如果 True，尝试优先返回 uname 精确匹配的结果或第一个结果
    """
    if username_at.startswith('@'):
        keyword = username_at[1:]
    else:
        keyword = username_at

    # URL encode
    q = urllib.parse.quote_plus(keyword)

    # B 站用户搜索接口（web端分类搜索，search_type=bili_user）
    url = f"https://api.bilibili.com/x/web-interface/search/type?search_type=bili_user&keyword={q}&page=1"

    headers = {
        "User-Agent": "curl/7.79 (python requests)",
        # 可以加 Referer 或其它头，减少被风控概率
        "Referer": "https://www.bilibili.com/"
    }

    r = requests.get(url, headers=headers, timeout=timeout)
    r.raise_for_status()
    j = r.json()

    results = []
    if j.get("code") != 0 or not j.get("data"):
        return results

    # data.result 里通常是用户列表（每项含 'mid', 'uname' 等）
    for item in j["data"].get("result", []):
        mid = item.get("mid") or item.get("id")  # 不同版本字段名不同
        uname = item.get("uname") or item.get("name") or item.get("title")
        if mid:
            results.append({"uname": uname, "mid": int(mid), "space": f"https://space.bilibili.com/{mid}"})

    if not results:
        return results

    if pick_best:
        # 优先精确匹配 uname（完全相等），否则返回第一个候选
        for ritem in results:
            if ritem["uname"] == keyword:
                return [ritem]
        # 无精确匹配，返回第一个
        return [results[0]]
    return results

if __name__ == "__main__":
    example = "@fb9e265e-7ed8-4"
    out = find_bilibili_space(example)
    if out:
        for o in out:
            print(o["uname"], o["space"])
    else:
        print("未找到用户（可能用户名太短/特殊字符或被风控/接口变化）")
