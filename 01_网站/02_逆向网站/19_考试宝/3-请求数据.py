"""
这个网站的请求步骤：
1. 先找到计算sign的位置
2. 然后请求https://www.kaoshibao.com/api/system/setPassphrase这个接口获取密钥
3. 再请求数据接口，获取数据内容
4. 得到响应数据，配合第一次请求的密钥进行解密

这里密钥先做了固定，因为发现请求的数据是不变的。

"""


import requests
import execjs
import json


url = "https://www.kaoshibao.com/api/questions/lists"

with open("2-加密解密算法.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())

ret = js.call("sign_")

my_headers = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "client-identifier": "eb528ec8-5ad0-4905-8022-103f989e378a",
    "content-length": "54",
    "content-type": "application/json;charset=UTF-8",
    "cookie": "UM_distinctid=197b8b0fa6977-0a6d0bdeb9873a8-26011151-e1000-197b8b0fa6a7a1; Hm_lvt_975400bd703f587eef8de1efe396089d=1751150296,1753008723,1753049269; HMACCOUNT=B1F4B9307CE67C03; uu=eb528ec8-5ad0-4905-8022-103f989e378a; Hm_lpvt_975400bd703f587eef8de1efe396089d=1753050341; CNZZDATA1278923901=1612461673-1751150296-%7C1753050341",
    "origin": "https://www.kaoshibao.com",
    "platform": "web",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.kaoshibao.com/online/paper/detail/?paperid=16882563",
    "request-id": "6de31c03-72df-429d-a07f-03e40450a839",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sign": ret["Sign"],
    "timestamp": ret['TimeStamp'],
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    "version": "2.4.2",
}

data = {
    "page": "2",
    "paperid": "16882563",
    "size": "10",
    "type": "all"
}

resp = requests.post(url, headers=my_headers, data=json.dumps(data, separators=(",",":")))
# print(resp.text)


plaintext = js.call("decrytp_data", resp.text)
print(json.loads(plaintext))
