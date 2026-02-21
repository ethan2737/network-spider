import requests
import execjs


def main():
    print("======欢迎使用空气质量查询API=====")
    city = input("请输入你要查询的城市：")
    url = "https://www.aqistudy.cn/apinew/aqistudyapi.php"
    my_headers = {
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "content-length": "252",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "cookie": "Hm_lvt_6088e7f72f5a363447d4bafe03026db8=1749006856,1749595801,1749677656; HMACCOUNT=B1F4B9307CE67C03; Hm_lpvt_6088e7f72f5a363447d4bafe03026db8=1749690675",
        "host": "www.aqistudy.cn",
        "origin": "https://www.aqistudy.cn",
        "pragma": "no-cache",
        "referer": "https://www.aqistudy.cn/html/city_realtime.php?v=2.3",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest"
    }
    # 调用加密和解密逻辑
    with open("4-加密解密逻辑.js", mode="r", encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)
    param = {
        "city": city
    }
    # 参数加密
    encrypt_param = js.call("fn", param)
    # 发请求
    resp = requests.post(url, data={"h1zlb1QoZ": encrypt_param}, headers=my_headers, verify=False) # 使用了Charles调试后，会验证证书报错，这里把验证证书禁用掉
    # 数据解密
    decryptions_data = js.call("da", resp.text)
    city_name = decryptions_data["result"]['data']['aqi']['city']
    monitor_time = decryptions_data["result"]['data']['aqi']['time']
    pm2_5 = decryptions_data["result"]['data']['aqi']['pm2_5']
    pm10 = decryptions_data["result"]['data']['aqi']['pm10']
    level = decryptions_data["result"]['data']['aqi']['level']
    quality = decryptions_data["result"]['data']['aqi']['quality']
    print("查询结果：")
    print(f"城市：{city_name}\n监测时间：{monitor_time}\nPM10:{pm10}\nMP2.5:{pm2_5}\n等级：{level}\n空气质量：{quality}")


if __name__ == '__main__':
    main()
