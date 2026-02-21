"""
豆瓣电影精彩评论：
1. 评论的内容只有一部分在页面源代码中
2. 点击展开按钮，数据是通过js加载过来
3. 加载过来的数据是json，但是评论内容还是在HTML内，需要再次解析

这个有点小瑕疵，有的数据不全，有机会可以完善下
"""
import re
import time

import requests
from lxml import etree

url = "https://movie.douban.com/review/best/"
my_headers = {
    "accept": "application/json, text/javascript, */*; q=0.01",
    "accept-encoding": "gzip, deflate, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "cookie": "bid=QTg39CWC5CE; _vwo_uuid_v2=D4514531A3D8ACB45EF79A51E2A07FF6E|b5894ebed45478ed89ebd99b262314f8; viewed=\"25779298_30175598\"; ll=\"108289\"; _pk_id.100001.4cf6=8d596157a6f57a30.1742277281.; __yadk_uid=BUulP63mVk7XrK7fGcqZUbr1qlA3aJZn; __utmz=30149280.1742282340.5.3.utmcsr=movie.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/top250; _ga=GA1.1.2119681683.1740620248; _ga_RXNMP372GL=GS1.1.1742282400.1.1.1742282424.36.0.0; __utmz=223695111.1746567586.3.2.utmcsr=douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; __utmc=30149280; __utmc=223695111; ap_v=0,6.0; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1747271411%2C%22https%3A%2F%2Fwww.douban.com%2F%22%5D; _pk_ses.100001.4cf6=1; __utma=30149280.2119681683.1740620248.1747263835.1747271411.8; __utmb=30149280.0.10.1747271411; __utma=223695111.385304335.1742277281.1747263835.1747271411.5; __utmb=223695111.0.10.1747271411",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://movie.douban.com/review/best/",
    "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
    "x-requested-with": "XMLHttpRequest"
}
resp = requests.get(url, headers=my_headers)
tree = etree.HTML(resp.text)
divs = tree.xpath("//div[@class='review-list chart ']/div")
for div in divs:
    cid = div.xpath("./@data-cid")[0] # 直接取当前行的div的属性值
    title = div.xpath(".//h2/a/text()")[0]
    full_url = f"https://movie.douban.com/j/review/{cid}/full"
    full_resp = requests.get(full_url, headers=my_headers)
    html = full_resp.json()["body"]
    tree1 = etree.HTML(html)
    remark = tree1.xpath("//div[@class='review-content clearfix']/p//text()")[0]
    remark = re.sub(r"\s", "", remark)
    print(title + "\n" + remark)
    print("**********************")
    time.sleep(3)



