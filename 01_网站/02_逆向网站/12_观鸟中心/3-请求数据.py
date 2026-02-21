import requests
import subprocess
from functools import partial
subprocess.Popen = partial(subprocess.Popen, encoding="utf-8")
import execjs
from urllib.parse import urlencode


def main():
    url = "https://api.birdreport.cn/front/activity/search"
    my_headers = {
        "accept": "application/json, text/javascript, */*; q=0.01",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "dnt": "1",
        "host": "api.birdreport.cn",
        "origin": "https://www.birdreport.cn",
        "pragma": "no-cache",
        "referer": "https://www.birdreport.cn/",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }
    form_data = {
        "page": 1,
        "limit": 20,
        "serialId": "",
        "username": "",
        "pointName": "",
        "startTime": "2025-06-01",
        "endTime": "2025-06-10"
    }
    urlencode_data = urlencode(form_data)
    with open("2-加密解密逻辑.js", mode="r", encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)

    # 生成参数并加密
    cipher_data = js.call("fn", urlencode_data)
    # 发送请求时需要传递的参数
    req_data = cipher_data["data"]
    # 把生成的参数更新到请求头中 sign/requestID/timestamp
    headers = cipher_data["headers"]
    my_headers.update(headers)

    resp = requests.post(url, data=req_data, headers=my_headers)
    print(resp.json())
    ciphertext = resp.json()['data']
    decryptions_data = js.call("de", ciphertext)
    print(decryptions_data)

    # 提取数据
    for data in list(decryptions_data):
        address = data['address']
        pointName = data['pointName']
        print(address, pointName)



if __name__ == '__main__':
    main()