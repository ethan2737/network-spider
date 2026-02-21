import subprocess
from functools import partial
subprocess.Popen = partial(subprocess.Popen, encoding="utf-8")
import requests
from lxml import etree
import execjs
import json


class OuZhi:

    def __init__(self):
        self.url = "https://www.ouyeel.com/search-ng/queryResource/index"
        self.my_headers = {
            "accept": "application/json, text/plain, */*",
            "accept-language": "zh-CN,zh;q=0.9",
            "cache-control": "no-cache",
            "connection": "keep-alive",
            "pragma": "no-cache",
            "sec-ch-ua": "\"Not;A=Brand\";v=\"99\", \"Google Chrome\";v=\"139\", \"Chromium\";v=\"139\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\"",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
        }
        self.js_code = open("2-核心算法.js", mode="r", encoding="utf-8", errors="ignore").read()
        self.session = requests.session()

    def get_cookie1(self):
        code = self.session.get(url=self.url, headers=self.my_headers)
        html = etree.HTML(code.text)
        ts = html.xpath("//script[1]/text()")[0]
        open("demo.js", mode="w", encoding="utf-8").write(self.js_code.replace("'ts_data'", ts))
        cookie = execjs.compile(self.js_code.replace("'ts_data'", ts)).call("get_cookie")
        return {
            cookie.split("=")[0]: cookie.split("=")[1]
        }

    def get_cookie2(self, cookie, i):
        data = {
            "criteriaJson": '{"pageIndex:"' + str(i) + ',"pageSize":50,"industryComponent":null,"channel":null,"productType":null,"sort":null,"warehouseCode":null,"key_search":null,"is_central":null,"searchField":null,"companyCode":null,"inquiryCategory":null,"inquirySpec":null,"provider":null,"shopCode":null,"packCodes":null,"steelFactory":null,"resourceIds":null,"providerCode":null,"jsonParam":{"keywordAnalyseResult":null},"excludeShowSoldOut":null,"pageIndex":1,"maxPage":50}'
        }
        response = self.session.post(
            "https://www.ouyeel.com/search-ng/commoditySearch/queryCommodityResult",
            cookies=cookie,
            headers=self.my_headers,
            data=data
        )
        print(response.text)
        for item in json.loads(response.json()['resultList']):
            lists = dict()
            lists["company"] = item['providerName']
            lists['title'] = item['manufactureName']
            lists['textureType'] = item['productName']
            if item.get('resourceObj', -1) != -1:
                if item.get('resourceObj').get('weight', -1) != -1:
                    lists['weight'] = str(item.get('resourceObj').get('weight')) + "吨/件"
                else:
                    if item.get('weight', -1) != -1:
                        lists['weight'] = str(item.get('weight')) + "吨/件"
                    else:
                        lists['weight'] = str(item.get('totalWeight')) + "吨/件"
            print(lists)

    def main(self):
        # 分页
        for i in range(1, 3):
            cookie = self.get_cookie1()
            self.get_cookie2(cookie, 1)


if __name__ == '__main__':
    ouzhi = OuZhi()
    ouzhi.main()
