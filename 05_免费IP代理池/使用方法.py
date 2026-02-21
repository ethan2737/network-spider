import requests


def get_proxy_ip():
    """从代理池服务器地址获取ip"""
    url = "http://127.0.0.1:10086/get_ip"
    resp = requests.get(url)
    return "http://" + resp.text + "/"


def test_free_proxy_ip():
    url = "http://www.baidu.com/"
    my_headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "cookie": "BIDUPSID=7D3CFF4FB088C1475E69C17E04F1F3D3; PSTM=1747796593; BAIDUID=7D3CFF4FB088C14712E867B4A94CA111:FG=1; BD_HOME=1; H_PS_PSSID=60277_61027_62325_62968_63041_63140_63195_63163_63210_63220_63226_63241_63247_63254_63074_63326; delPer=0; BD_CK_SAM=1; PSINO=1; BD_UPN=12314753; H_PS_645EC=2552rqiYMB7PaE%2FHLvtLNa0NrXF7cBA6Fyr732Tq78UAx26zmiqmnCspX2w; BAIDUID_BFESS=7D3CFF4FB088C14712E867B4A94CA111:FG=1; BDORZ=B490B5EBF6F3CD402E515D22BCDA1598; BA_HECTOR=a0852k248hag2ha400810k242k040k1k2qgjj24; ZFY=VXGYgnySnMTtH9aCEI50Uox:BurnASCqvgl6:BKp:B5fyc:C",
        "host": "www.baidu.com",
        "pragma": "no-cache",
        "referer": "https://www.baidu.com/link?url=HuqQSfMrcO0SodLlG2C8JjJaH0hL3np8JkQ_bUGMYItlsLzduw_QTG7aC3j6Ub5r&wd=&eqid=da85a63d000d55a600000003682d4271",
        "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "same-origin",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
    }
    session = requests.session()
    ip = get_proxy_ip()  # 拿到IP地址
    print("ip内容", ip)
    # 构造代理IP
    my_proxy_ip = {
        "http": ip,
        "https": ip,
    }
    resp = session.get(url, headers=my_headers, proxies=my_proxy_ip)  # 挂载IP
    if resp.status_code in [200, 302]:
        print("ip可用，以访问到网页内容")
    else:
        print("ip不可用，无法访问页面内容")


if __name__ == '__main__':
    test_free_proxy_ip()
