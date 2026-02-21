import json
import execjs
import requests


url = "https://cmsauth.baowugroup.com/v1/web/api/content/list?domainId=12"
params = {
    "pageNo": 1,
    "pageSize": 12,
    "condition": {
        "nodeId": 436
    }
}

# 获取加密参数
with open("2-加密解密逻辑.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())
req_headers = js.call("fn", params)
# print(req_headers)


# 设置请求头
headers = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "connection": "keep-alive",
    "content-length": "53",
    "content-md5": req_headers['Content-Md5'],
    "content-type": "application/json;charset=UTF-8",
    "host": "cmsauth.baowugroup.com",
    "origin": "https://www.baosteel.com",
    "pragma": "no-cache",
    "referer": "https://www.baosteel.com/",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "cross-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    "x-date": req_headers['x-date'],
    "x-nonce": req_headers['x-nonce'],
    "x-signature": req_headers['x-signature'],
    "x-user": "0/56f5cff3cad14853a44782c2c689ab2a"
}

response = requests.post(
    url,
    headers=headers,
    data=json.dumps(params, separators=(',', ':'))
)
print(response.text)
