import execjs
import json
import requests


def main(page, js):
    url = "https://app.swguancha.com/client/v1/cPublic/consumer/baseInfo"
    params = {
        "size": 16,
        "current": page,
        "propertyCode":
            [
                "DISTRICT_PROP_GJ025_RJDQSCZZ",
                "DISTRICT_PROP_GJ117_NMSYGGQDCYYCLS",
                "DISTRICT_PROP_GJ001_NMHJRK"
            ],
        "dimensionTime": "2019",
        "levelType": 2
    }
    my_headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "content-length": "174",
        "content-type": "application/json;charset=UTF-8",
        "devicetype": "1",
        "host": "app.swguancha.com",
        "origin": "https://www.swguancha.com",
        "pragma": "no-cache",
        "referer": "https://www.swguancha.com/",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }
    # 参数转换成json字符串
    data = json.dumps(params, separators=(',', ':'))
    resp = requests.post(url, data=data, headers=my_headers)
    cipher_data = resp.text
    # 调用js代码解密
    decrypt_data = js.call("fn", cipher_data)
    # 提取数据内容
    for city in decrypt_data['data']['data']:
        city_ame = city['cityName']
        ren_kou = city['simpleVOList'][0]['propertyValue']
        gdp = city['simpleVOList'][1]['propertyValue']
        print(f"名称：{city_ame}\t\t人口：{ren_kou}万人\t\t人均GDP：{gdp}元")


if __name__ == '__main__':
    with open("2-解密逻辑.js", mode='r', encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)
    for i in range(1, 5):
        main(i, js)
