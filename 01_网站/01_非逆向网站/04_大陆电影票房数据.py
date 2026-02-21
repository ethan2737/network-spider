"""
使用xpath提取历年中国大陆电影票房
网址：http://www.boxofficecn.com/boxofficecn


"""
import requests
from lxml import etree
import time
from urllib.parse import urljoin

url = "http://www.boxofficecn.com/boxofficecn"
headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
}

with open("2025-1994年票房信息.csv", "w", encoding="utf-8") as f:
    resp = requests.get(url, headers=headers)
    code = resp.text
    tree = etree.HTML(code)
    trs = tree.xpath("//table[@id='tablepress-1']/tbody/tr[position()<5]")
    for tr in trs:
        years = tr.xpath("./td/a/text()")
        href = tr.xpath("./td/a/@href")
        for src in href:
            child_url = urljoin(url, src)
            time.sleep(1)
            child_resp = requests.get(child_url, headers=headers)
            child_tree = etree.HTML(child_resp.text)
            child_trs = child_tree.xpath("//table/tbody/tr")[1:]

            for c_tr in child_trs:
                if c_tr.xpath(".//td/text()"):
                    rank = c_tr.xpath("./td[1]/text()")[0]
                    years = c_tr.xpath("./td[2]/text()")
                    if years:
                        years = years[0]
                    else:
                        years = "缺失数据"
                    name = c_tr.xpath("./td[3]//text()")
                    if name:
                        name = name[0]
                    else:
                        name = "缺失数据"
                    box_office = c_tr.xpath("./td[4]/text()")
                    if box_office:
                        box_office = box_office[0]
                    else:
                        box_office = "缺失数据"
                    print(rank, years, name, box_office)
                    f.write(f"{rank}, {years}, {name}, {box_office}\n")

            print(f'====={child_url.split("boxoffice")[-1].replace("/", "")}提取提取完成=========')

    print("大陆历年票房数据提取完成！")