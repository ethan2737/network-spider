"""
利用xpath提取猪八戒店铺信息：
网址：https://www.zbj.com/fw/?k=saas

1.价格
2.标题
3.名称

"""
import time
import requests
from lxml import etree

for page in range(2, 14):
    cycle_num = (page - 2) // 4  # 计算循环次数
    cycle_index = (page - 2) % 4  # 当前周期内位置

    ad = [30, 53, 76, 96][cycle_index] + cycle_num * 53
    sr = [41, 78, 116, 156][cycle_index] + cycle_num * 41

    url = f"https://www.zbj.com/fw/?k=saas&p={page}&osStr=ad-{ad},np-0,rf-0,sr-{sr},mb-0,cr-0,ocpc-0,cpc-0,cro-0,lk-0"

    # url = "https://www.zbj.com/fw/?k=saas"
    headers = {
        "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
    }
    resp = requests.get(url, headers=headers)
    code = resp.text
    tree = etree.HTML(code)
    divs = tree.xpath("//div[@class='search-result-list-service']/div")
    for div in divs:
        price = div.xpath(".//div[@class='price']/span/text()")
        if price:
            price = price[0]
        else:
            price = ""
        brief_introduction = div.xpath(".//div[@class='name-pic-box']/a/span/text()")
        if brief_introduction:
            brief_introduction = brief_introduction[0]
        else:
            brief_introduction = ""
        company = div.xpath(".//div[@class='shop-info text-overflow-line']/text()")
        if company:
            company = company[0]
        else:
            company = ""
        sales = ":".join(div.xpath(".//div[@class='sales']//text()"))
        if not sales:
            sales = "销量：0"
        comment = ":".join(div.xpath(".//div[@class='comment']//text()"))
        if not comment:
            comment = "好评：0"

        # print(f"{company:<30} {price:<10} {brief_introduction:<50} {sales:<15} {comment:<15}") #左对齐并占用 N 个字符宽度
        print(company, price, brief_introduction,sales,comment)
    time.sleep(3)



