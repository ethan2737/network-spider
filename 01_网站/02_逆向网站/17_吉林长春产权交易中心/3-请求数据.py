"""
稍后把代码通过类进行封装

"""

import requests
import execjs

url = "https://ccprec.com/honsanCloudAct"
my_headers = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "connection": "keep-alive",
    "content-length": "834",
    "content-type": "text/xml;charset=UTF-8",
    "host": "ccprec.com",
    "origin": "https://ccprec.com",
    "pragma": "no-cache",
    "referer": "https://ccprec.com/projectSecPage/",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}

with open("2-加密与解密算法.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())


for page in range(1,5):
    # 请求参数
    params = {
        "id": "rtwfj5kszyohmkbe",
        "projectKey": "honsan_cloud_ccprec",
        "clientKey": "rtwfj0u2cn4mwxpg",
        "token": None,
        "clientDailyData": {},
        "acts": [
            {
                "id": "rtwfj5ksi80f29h3",
                "fullPath": "/ccprec.com.cn.web/client/sw/sw_item",
                "args": [
                    page,
                    20,
                    "1"
                ]
            }
        ]
    }

    cipher_params = js.call("encrypt", params)

    # 发送请求
    resp = requests.post(url, headers=my_headers, data=cipher_params)

    # 响应数据解密
    plaintext = js.call("decryption", resp.text)
    data = plaintext['results'][0]['args'][0]['list']
    for item in data:
        item_name = item['item_name']
        list_price = item['list_price']
        print(item_name, f"{list_price}万")