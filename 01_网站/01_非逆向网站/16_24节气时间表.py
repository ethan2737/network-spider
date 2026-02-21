import requests
from lxml import etree
from openpyxl import Workbook


my_headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "cookie": "Hm_lvt_a8089a05afa824135df0385de3a2b95a=1749105195; HMACCOUNT=5B421DBF845F6335; __gads=ID=03821875ff08d722:T=1749105195:RT=1749105195:S=ALNI_MY6rtKxS-4VGs8lNoeskK9sCmqYNA; __gpi=UID=0000111dedb8db9c:T=1749105195:RT=1749105195:S=ALNI_MbhRdEhlvQgEOkmjmX6PSkLtqshag; __eoi=ID=8d23e359536ee914:T=1749105195:RT=1749105195:S=AA-AfjYkKx-DLGfLFyoyZH5yektQ; Hm_lpvt_a8089a05afa824135df0385de3a2b95a=1749105297",
    "pragma": "no-cache",
    "priority": "u=0, i",
    "referer": "https://jieqi.chacd.com/1900-3/",
    "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "same-origin",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
}

# 总数据
data = [["年份","立春","雨水","惊蛰","春分","清明","谷雨","立夏","小满","芒种","夏至","小暑","大暑","立秋","处暑","白露","秋分","寒露","霜降","立冬","小雪","大雪","冬至","小寒","大寒"]]

# 循环年份
for year in range(1900, 1910):
    # 循环24节气
    data_year = [year]
    for solar_terms in range(1, 24):
        url = f"https://jieqi.chacd.com/{year}-{solar_terms}/"
        resp = requests.get(url, headers=my_headers)
        # print(resp.text)
        tree = etree.HTML(resp.text)
        solar_terms_time = tree.xpath("//b[@class='mr-1']/text()")[0]
        solar_terms_time = solar_terms_time.strip()
        # print(solar_terms_time)
        data_year.append(solar_terms_time)
        # break
    print(f"已获取{year}年数据！")
    data.append(data_year)
    # break
# print(data)

# 创建工作表
wb = Workbook()
ws = wb.active # 获取活动工作表

# 逐行写入数据
for row in data:
    ws.append(row)

# 保存文件
wb.save("24节气.xlsx")
print("数据保存成功")


