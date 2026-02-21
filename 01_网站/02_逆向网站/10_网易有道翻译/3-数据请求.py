import requests
import execjs


def encrypt(word):
    with open("2-加解密逻辑.js", mode="r", encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)
    my_data = js.call('k', word)
    return my_data


def decryption(data):
    with open("2-加解密逻辑.js", mode="r", encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)
    decryption_data = js.call("O", data)
    return decryption_data


def main():
    url = "https://dict.youdao.com/webtranslate"
    my_headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "content-length": "316",
        "content-type": "application/x-www-form-urlencoded",
        "cookie": "i18n_redirected=zh; OUTFOX_SEARCH_USER_ID_NCOO=807812714.7844841; __yadk_uid=doZgUwF0MyTUGsZmVC4skr4p3dZL8XJF; OUTFOX_SEARCH_USER_ID=-1484854425@36.106.89.238; rollNum=true; DICT_DOCTRANS_SESSION_ID=OGFmNjljZDItNTY0Zi00ZmRiLWJjOGItZjA3NWU3OTlmZGY2; _uetsid=5c3911f0466b11f0b5e0dbcbdb8976ca; _uetvid=5c394060466b11f0bfb8c1261dca397a; _uetmsclkid=_uet96ca180d179514973c687fc45face258",
        "host": "dict.youdao.com",
        "origin": "https://fanyi.youdao.com",
        "pragma": "no-cache",
        "referer": "https://fanyi.youdao.com/",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }
    word = input("请输入你要查询的单词：")
    my_data = encrypt(word)
    resp = requests.post(url, data=my_data, headers=my_headers)
    resp_data = decryption(resp.text)
    print(resp_data)


if __name__ == '__main__':
    main()
