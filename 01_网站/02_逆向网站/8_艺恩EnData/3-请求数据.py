import json
import requests
import subprocess
from functools import partial
subprocess.Popen = partial(subprocess.Popen, encoding="utf-8")
import execjs


def decryption(data):
    with open("2-加密逻辑.js", mode="r", encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)
    plaintext = js.call("shell", data)
    return json.loads(plaintext) # 这里要返回字典，后面才能解析


def main(page):
    session = requests.session()
    url = "https://www.endata.com.cn/API/GetData.ashx"
    my_headers = {
        "accept": "text/plain, */*; q=0.01",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "content-length": "46",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "host": "www.endata.com.cn",
        "origin": "https://www.endata.com.cn",
        "pragma": "no-cache",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest"
    }
    param = {
        "year": page,
        "MethodName": "BoxOffice_GetYearInfoData"
    }
    resp = session.post(url, data=param, headers=my_headers)
    data = resp.text
    plaintext = decryption(data)
    for data in plaintext['Data']['Table']:
        movie_name = data['MovieName']
        box_office = data['BoxOffice']
        release_time = data['ReleaseTime']
        print(f"{movie_name}\t总票房：{box_office}\t上映时间：{release_time}\n")


if __name__ == '__main__':
    for i in range(2020, 2026):
        main(i)