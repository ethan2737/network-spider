"""
使用xpath提取当当网图书信息
1. 标题
2. 现价格
3. 原价格
4. 作者
5. 出版社
6. 评论数量
7. 评价内容

注意：有的时候网站上标签id 或者 class 都是那种全数字或者字母数字的组合，尽量不要使用这种取定位
有时，这种属性可能动态的，当前页面是这样，下一个页面可能就是别的样子了。尽量找全是英文字符的。

"""

import requests
from lxml import etree

url = "https://category.dangdang.com/cp01.01.02.00.00.00.html"
my_headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "connection": "keep-alive",
    "cookie": "search_passback=277100891a762cd277952568000000008f1665006a952568; ddscreen=2; dest_area=country_id%3D9000%26province_id%3D111%26city_id%20%3D0%26district_id%3D0%26town_id%3D0; __permanent_id=20250515151921109596909266486934802; __visit_id=20250515151921110205697722855344972; __out_refer=; __trace_id=20250515151921110174339748784274777; pos_6_start=1747293561217; pos_9_end=1747293562033; pos_6_end=1747293562089; ad_ids=5442774%2C88943820%7C%231%2C1",
    "host": "category.dangdang.com",
    "pragma": "no-cache",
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
tree = etree.HTML(resp.text)
lis = tree.xpath("//div[@id='search_nature_rg']/ul/li")
for li in lis:
    title = "".join(li.xpath("./p[@name='title']/a/text()"))[0:8] # 太长了取前7个字
    detail = "".join(li.xpath("./p[@class='detail']/text()"))[0:8]
    now_price = "".join(li.xpath(".//span[@class='search_now_price']/text()"))
    pre_price = "".join(li.xpath(".//span[@class='search_pre_price']/text()"))
    discount = "".join(li.xpath(".//span[@class='search_discount']/text()"))
    comment_num = "".join(li.xpath(".//p[@class='search_star_line']/a/text()"))
    author = "".join(li.xpath(".//p[@class='search_book_author']/span[1]/a[1]/text()"))
    press = "".join(li.xpath(".//p[@class='search_book_author']/span[3]/a/text()"))
    print(author, title, pre_price, now_price, discount, press, detail, comment_num)
