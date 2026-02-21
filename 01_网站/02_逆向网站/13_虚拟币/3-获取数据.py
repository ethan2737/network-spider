import requests
import execjs


def main():
    url = "https://api.mytoken.info/ticker/currencyranklist"
    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "origin": "https://mytokencap.com",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://mytokencap.com/",
        "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "cross-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    }

    # 加载js代码
    with open("2-加密解密逻辑.js", mode="r", encoding="utf-8") as f:
        js = execjs.compile(f.read())
    data = js.call("fn")

    params = {
        "pages": "2,1",
        "sizes": "100,100",
        "subject": "market_cap",
        "language": "en_US",
        "legal_currency": "USD",
        "code": data['code'],
        "timestamp": data['timestamp'],
        "platform": "web_pc",
        "v": "0.1.0",
        "mytoken": ""
    }

    response = requests.get(url, headers=headers, params=params)
    print(response.text)


if __name__ == '__main__':
    main()
