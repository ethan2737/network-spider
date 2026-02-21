import requests
import execjs
from loguru import logger
from lxml import etree

with open("2-加密逻辑.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())

cookie_data = js.call("get_cookie")

headers = {
    "Accept": "text/html, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Pragma": "no-cache",
    "Referer": "https://q.10jqka.com.cn/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "hexin-v": cookie_data,
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "v": cookie_data
}
url = "https://q.10jqka.com.cn/index/index/board/all/field/zdf/order/desc/page/2/ajax/1/"
response = requests.get(url, headers=headers, cookies=cookies)

logger.info(response.status_code)
html = etree.HTML(response.text)
for tr in html.xpath("//table//tr")[1:]:
    tds =[td.xpath('string(.)') for td in tr.xpath("./td")]
    logger.success(tds)

print(response.text)