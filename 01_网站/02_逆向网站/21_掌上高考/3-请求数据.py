import requests
import execjs
import json


url = "https://api.zjzw.cn/web/api"
my_headers = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-length": "167",
    "content-type": "application/json",
    "origin": "https://www.gaokao.cn",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.gaokao.cn/",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}
params = {
    "keyword": "",
    "level1": 1,
    "level2": 10,
    "level3": "",
    "page": 2,
    "size": 20,
    "sort": "",
    "uri": "apidata/api/gkv3/special/lists",
}

# 创建空列表存储符合条件的键值对
query_parts = []

# 遍历字典所有项
for key, value in params.items():
    # 应用过滤条件
    if value != "" or key in ["keyword", "sort", "level3"]:
        # 格式化键值对
        pair = f"{key}={value}"
        query_parts.append(pair)

# 用 & 连接所有部分
query = '&'.join(query_parts)

# 再拼接上url
key = url.split("//")[-1] + "?" + query

# 计算 signsafe
with open("2-加密算法.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())
sign_safe = js.call("w", key)

# 装填params
params['signsafe'] = sign_safe

# 发送请求
resp = requests.post(url, headers=my_headers, params=params, data=json.dumps(params, separators=(",",":")))
print(resp.text)

