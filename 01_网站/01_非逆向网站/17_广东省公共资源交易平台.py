"""
网址：https://ygp.gdzwfw.gov.cn/#/44/jygg
数据：公告信息
接口：https://ygp.gdzwfw.gov.cn/ggzy-portal/search/v2/items
暂无逆向参数

"""
import json
import time
import requests

for i in range(1,4):
    url = "https://ygp.gdzwfw.gov.cn/ggzy-portal/search/v2/items"
    my_headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "content-length": "210",
        "content-type": "application/json",
        "cookie": "_horizon_sid=1ba7bcab-82fb-49ec-bd70-7e022438f9a4; _horizon_uid=daecde30-073d-4eea-9673-3e29846c8411",
        "host": "ygp.gdzwfw.gov.cn",
        "origin": "https://ygp.gdzwfw.gov.cn",
        "pragma": "no-cache",
        "referer": "https://ygp.gdzwfw.gov.cn/",
        "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
        "x-dgi-req-app": "ggzy-portal",
        "x-dgi-req-nonce": "EUkm0MfELvUHdmCR",
        "x-dgi-req-signature": "6e2f93af72950c257faf33d34e5035a686616f143fc9805474b3de6d64b564d4",
        "x-dgi-req-timestamp": "1752785007426"
    }
    data = {
        "type": "trading-type",
        "openConvert": False,
        "keyword": "",
        "siteCode": "44",
        "secondType": "A",
        "tradingProcess": "",
        "thirdType": "[]",
        "projectType": "",
        "publishStartTime": "",
        "publishEndTime": "",
        "pageNo": i,
        "pageSize": 10
    }
    resp = requests.post(url, data=json.dumps(data, separators=(',', ':')), headers=my_headers)
    content = resp.json()
    for data in content['data']['pageData']:
        noticeTitle = data["noticeTitle"]
        print(noticeTitle + "\n")
    time.sleep(2)
