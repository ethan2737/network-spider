import requests
import json
import execjs
import time


def call_js_code():
    with open("2-加密解密算法.js", mode="r", encoding="utf-8") as f:
        js = execjs.compile(f.read())
    return js


def get_data(url, headers, cookies, js):
    # 获取时间戳
    times = str(int(time.time()))
    cipher_data = js.call("fn_get_data", 5, times)
    data = {
        "data": {
            "data": {
                "encData": cipher_data['encData']
            },
            "appCode": "T98HPCGN5ZVVQBS8LZQNOAEXVI9GYHKQ",
            "version": "1.0.0",
            "encType": "SM4",
            "signType": "SM2",
            "timestamp": times,
            "signData": cipher_data['signData']
        }
    }
    data = json.dumps(data, separators=(',', ':'))
    # 发送请求
    response = requests.post(url, headers=headers, cookies=cookies, data=data)
    plain_text = js.call("fn_dencrypt", response.json())
    print(plain_text)


def main():
    # 数据接口
    url = "https://fuwu.nhsa.gov.cn/ebus/fuwu/api/nthl/api/CommQuery/queryRtalPhacBInfo"
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    }
    cookies = {
        "acw_tc": "276aeddb17532196328407956e57e98712b7379a4033a3447e85e72f0c4f1c",
        "yb_header_active": "-1",
        "amap_local": "120000",
        "yb_header_show": "true"
    }
    js = call_js_code()
    get_data(url, headers, cookies, js)


if __name__ == '__main__':
    main()
