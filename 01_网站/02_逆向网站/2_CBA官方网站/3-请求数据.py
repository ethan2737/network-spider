import requests
import execjs


def main():
    # 发送请求
    url = "https://data-server.cbaleague.com/api/teams/29136/seasons/2024/players"
    my_headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "cookie": "Hm_lvt_c61966058bd0c31ce4de210f2b4379fe=1750561287,1751834311; Hm_lpvt_c61966058bd0c31ce4de210f2b4379fe=1751834311; HMACCOUNT=B1F4B9307CE67C03",
        "isencrypt": "encrypt",
        "origin": "https://www.cbaleague.com",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://www.cbaleague.com/",
        "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    }
    resp = requests.get(url, headers=my_headers)
    # 这里需要注意，返回的数据是被双引号包裹的，需要去除，否则解密会报错，无法解密
    enc_data = resp.text.strip('"')

    # 调用解密逻辑
    with open("2-解密逻辑.js", mode="r", encoding="utf-8") as f:
        js = execjs.compile(f.read())
    players = js.call("a5e", enc_data)

    # 解析数据
    teamCnName = players[0]['teamCnName']
    print(f"《《《{teamCnName}球员信息》》》")
    for player in players:
        name = player['cnAliasShow']
        age = player['age']
        height = player['height']
        weight = player['weight']
        position = player['position']
        birthDate = player['birthDate']
        print(f"姓名：{name}\t年龄：{age}\t身高：{height}cm\t生日：{birthDate}体重：{weight}\t位置：{position}")

if __name__ == '__main__':
    main()