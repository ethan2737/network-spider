import json

import requests
import execjs

# 请求接口
url = "https://www.qcc.com/api/search/searchMulti"

# 分页数据
page = int(input("请输入要获取的页数："))
word = input("请输入要查询的关键词：")

# 获取动态加密参数
with open("2-加密解密逻辑.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())
header = js.call("fn_cipher", word, page)

# 请求头
my_headers = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-length": "50",
    "content-type": "application/json",
    "cookie": "QCCSESSID=f5319ab8f245b8729f28e44833; qcc_did=708a6304-3348-47ee-b341-0115842d2951; UM_distinctid=1981f476294b59-0ce09810cf2bea-26011151-1fa400-1981f476295927; _c_WBKFRo=cP6u3Gz17CZTt0IFABq5SOcuJvF6PYzXQ6kIpUYw; _nb_ioWEgULi=; tfstk=gkTKdDO9vAD3ypTdsBogZpYboYliIcAeKpRbrTX3Vdp9GIyhVMDFehpWQMXQ-XSRVKv2tyXoTgNeWKUu-voeNzQlPxDmoqAUTa7SnNEigWFFZ_CQR8f711_lwqW_n6OeTaPN9KO2UBPJ9bmPRa955G15wa1QP_GO1_X_R_aCNRGOQOw7Fg_S5G1f9y_5PLOs6_W1FasBFCG5sYB_OT4Jv3AgbEw7DzzyW6Idezfuy_8LogBXaOUShFCKFtOCBza5HUkFtCdnprRG8UJAip0_JKd27dC6h4HOzd-WF_psu8bemp8VXLiIKB_dwi_5X7aW6wtODe7jlRCwfBxW8pF8P68HogBVXbaPqNTccn9LajR1R_9P0UD489OWgE-ckVqClCKWH3IzxEYvmsycH_qI6fEz4M1ZzdEPOsbHmFCOnX384uSZ_1Bm6fEz4M1N6tcKwurPbf5..; acw_tc=1a0c380c17528747866961873e006867361d44eacefab26f68748dc43585b4; CNZZDATA1254842228=434123238-1752871429-https%253A%252F%252Fwww.baidu.com%252F%7C1752875006",
    # 把计算后的参数装填到请求头中
    header['key']: header['value'],
    "origin": "https://www.qcc.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.qcc.com/web/search?key=%E5%B0%8F%E7%B1%B3",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    "x-pid": "ab56972031c1e75b86b9b02f2fe86ddf",
    "x-requested-with": "XMLHttpRequest"
}

# 请求参数
data = {
    "searchKey": word,
    "pageIndex": page,
    "pageSize": 20
}

# 发送请求
resp = requests.post(url, data=json.dumps(data, separators=(',', ':')), headers=my_headers)
content = resp.json()['Result']
for company_info in content:
    company_name = company_info['Name']
    Address = company_info['Address']
    print(f"公司名称：{company_name}"+"\n", f"公司地址：{Address}")
