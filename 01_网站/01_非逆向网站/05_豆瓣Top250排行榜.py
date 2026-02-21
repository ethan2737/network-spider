
import requests
from lxml import etree
page = 0

for i in range(0, 10):
    url = f"https://movie.douban.com/top250?start={page}&filter="

    my_headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-encoding": "gzip, deflate, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "cookie": "bid=QTg39CWC5CE; _vwo_uuid_v2=D4514531A3D8ACB45EF79A51E2A07FF6E|b5894ebed45478ed89ebd99b262314f8; viewed=\"25779298_30175598\"; ll=\"108289\"; _pk_id.100001.4cf6=8d596157a6f57a30.1742277281.; __yadk_uid=BUulP63mVk7XrK7fGcqZUbr1qlA3aJZn; __utmz=30149280.1742282340.5.3.utmcsr=movie.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/top250; _ga=GA1.1.2119681683.1740620248; _ga_RXNMP372GL=GS1.1.1742282400.1.1.1742282424.36.0.0; __utmz=223695111.1746567586.3.2.utmcsr=douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; ap_v=0,6.0; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1747263835%2C%22https%3A%2F%2Fwww.douban.com%2F%22%5D; _pk_ses.100001.4cf6=1; __utma=30149280.2119681683.1740620248.1746567583.1747263835.7; __utmb=30149280.0.10.1747263835; __utmc=30149280; __utma=223695111.385304335.1742277281.1746567586.1747263835.4; __utmb=223695111.0.10.1747263835; __utmc=223695111",
        "pragma": "no-cache",
        "priority": "u=0, i",
        "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "none",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
    }

    resp = requests.get(url, headers=my_headers)
    resp.encoding = "utf-8"
    # print(resp.text)
    tree = etree.HTML(resp.text)
    lis = tree.xpath("//ol[@class='grid_view']/li")
    # print(len(lis))
    for item in lis:
        title = item.xpath("./div[@class='item']//a/span[1]/text()")[0]
        movie_info = item.xpath("./div[@class='item']//div[@class='bd']/p/text()")[0]
        movie_info = movie_info.strip()
        score = item.xpath("./div[@class='item']//div[@class='bd']/div/span[2]/text()")[0]
        number_of_evaluators = item.xpath("./div[@class='item']//div[@class='bd']/div/span[4]/text()")[0]
        print(title, movie_info, score, number_of_evaluators)
    print(f"=====第{i + 1}页提取完成=====")
    page += 25
