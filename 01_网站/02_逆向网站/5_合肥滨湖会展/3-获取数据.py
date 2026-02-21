import requests
import execjs
import json

url = "https://www.hfhuizhan.com/prod-api/hfhz-pavilion/back/pto/pavilion/listPagePavilionNews"
params = {
    "pageSize": 5,
    "pageNum": 1,
    "platName": "website",
    "typeName": "招采公告"
}
my_headers = {
    "accept": "application/json",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "authorization": "null",
    "cache-control": "no-cache",
    "content-length": "119",
    "content-type": "application/json;charset=UTF-8, application/json;charset=UTF-8",
    "origin": "https://www.hfhuizhan.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.hfhuizhan.com/tenderNotice/tenderNotice",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}

# 请求参数加密
with open("2-加密解密逻辑.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())

# 组装请求参数
enc_params = {
    "data":js.call("fn_encrypt",params)
}

# 发送请求
resp = requests.post(url, headers=my_headers, data=json.dumps(enc_params, separators=(',', ':')))
# print(resp.text)

# 数据解密
plaintext = json.loads(js.call("fn_decerypt", resp.text))
print(plaintext)