"""
请求数据的步骤：
1. 完整基本的数据请求，看是否可以获取到数据
2. 获取到完整的数据后，将代码封装
3. 封装成类的步骤：
    3.1 封窗框架：创建类、创建程序入口
    3.2 初始化爬虫参数：url地址、请求头、请求参数等
    3.3 定义主函数、获取数据、解析数据等方法

"""

import requests
import execjs
import json


class JanZhuJanGuan:
    def __init__(self):
        # 初始化网址、请求头、参数
        self.url = "https://jzsc.mohurd.gov.cn/APi/webApi/dataservice/query/comp/list"
        self.my_headers = {
            "accept": "application/json, text/plain, */*",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "zh-CN,zh;q=0.9",
            "accesstoken": "cache-control",
            "no-cache": "connection",
            "keep-alive": "cookie",
            "Hm_lvt_b1b4b9ea61b6f1627192160766a9c55c=1752958734;": "Hm_lpvt_b1b4b9ea61b6f1627192160766a9c55c=1752958734; HMACCOUNT=B1F4B9307CE67C03",
            "host": "jzsc.mohurd.gov.cn",
            "pragma": "no-cache",
            "referer": "https://jzsc.mohurd.gov.cn/data/company",
            "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\"",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "timeout": "30000",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
            "v": "231012"
        }
        self.params = {"pg": "0", "pgsz": "15", "total": "450"}

    def save_data(self):
        """
        保存数据：本地或者数据库
        :return:
        """
        pass


    def data_parse(self, data):
        """
        解析数据
        :param data:
        :return:
        """
        dic = json.loads(self.decryption(data))
        for item in dic['data']['list']:
            qy_fr_name = item['QY_FR_NAME']
            qy_name = item['QY_NAME']
            print(qy_name, qy_fr_name)

    def decryption(self, data):
        """
        调用JS代码解密
        :param data:
        :return:
        """
        with open("2-解密逻辑.js", mode="r", encoding="utf-8") as f:
            js = execjs.compile(f.read())
        ret = js.call("fn_decrypt", data)
        return ret

    def get_data(self):
        """
        获取相应数据
        :return:
        """
        for page in range(0, 3):
            print(f"第{page + 1}批数据")
            self.params = {"pg": page, "pgsz": "15", "total": "450"}
            resp = requests.get(self.url, params=self.params, headers=self.my_headers)
            data = resp.text
            self.data_parse(data)

    def main(self):
        """
        主函数
        :return:
        """
        self.get_data()


if __name__ == '__main__':
    jian_zhu = JanZhuJanGuan()
    jian_zhu.main()
