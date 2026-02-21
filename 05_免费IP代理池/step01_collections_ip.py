"""
该模块负责完成免费代理IP的采集

"""
import json
import time

from lxml import etree
import requests
import re
from threading import Thread
# 6.3 导入存储模块
from step02_proxy_ip_redis import ProxyRedis


# 5 此时你会发现，在两个类中存储数据的方法是一模一样的
# 这样的话是不是可以通过类的继承，把存储数据封装成基类，分别让两个采集类继承
class IPAbstract(Thread):
    def __init__(self):
        super().__init__()  # 初始化父类
        self.pr = ProxyRedis()  # 6.4 创建储存对象

    # 5.1 保存数据的方法
    def save_ip(self, ips):
        # 6.5 执行新增操作
        for ip in ips:
            self.pr.add_ip(ip)


# 3. 采集方法kuaidaili
# 3.1 把原来的采集方法kuaidaili 封装成类 KuaiIp:
class KuaiIp(IPAbstract):
    def __init__(self):  # 3.4 把参数都通过类初始化
        super().__init__()  # 继承父类方法
        self.session = requests.session()
        self.session.headers = {
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "zh-CN,zh;q=0.9",
            "cache-control": "no-cache",
            "cookie": "_ga=GA1.1.1786808148.1742872788; _gcl_au=1.1.1419158666.1742872788; _ss_s_uid=949314c4c900c3bd550caba781dd054a; channelid=0; sid=1746307592546336; _ga_DC1XM0P4JL=GS2.1.s1747777159$o9$g1$t1747777177$j42$l0$h0",
            "pragma": "no-cache",
            "priority": "u=0, i",
            "referer": "https://www.kuaidaili.com/free/inha/",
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

    def run(self):  # 3.3 通过类方法启动类方法，实现分页逻辑
        for i in range(1, 10):
            data = self.get_one_page_ip(i)  # 返回的数据给data
            self.save_ip(data)  # 3.5 保存数据
            print("=== 快代理等待采集下一页")
            time.sleep(5) # 这里可以加上等待，如果页面没有加载完，会导致提取不到内容而报错

    # 3.2 把原来的采集方法kuaidaili() 改名成 get_one_page_ip()
    def get_one_page_ip(self, page=1):

        if page == 1:
            url = "https://www.kuaidaili.com/free/intr/"
        else:
            url = f"https://www.kuaidaili.com/free/intr/{page}"
        resp = self.session.get(url)
        print("=== 快代理开始解析数据")
        pattern = re.compile(r"const fpsList = (?P<ip>.*?);", re.S)
        ips = pattern.search(resp.text).group("ip")  # 拿到的是字符串
        # print(ips)
        ips_list = json.loads(ips)  # 把字符串处理成字典
        result = []
        for ip_dic in ips_list:
            proxy_ip = ip_dic["ip"] + ":" + ip_dic["port"]
            print(proxy_ip)
            result.append(proxy_ip)
        return result
        # 程序写到此处，基本功能完成，但是会发现后续的什么分页逻辑、存储逻辑还没有实现，
        # 如果就这么写下去，会特别长，完全可以使用面相对象的方式，封装成类


# 4. ip89采集方法就跟快代理的模式一样了
class Ip_89(IPAbstract):
    # 4.1 初始化参数
    def __init__(self):
        super().__init__()  # 继承父类方法
        self.session = requests.session()
        self.session.headers = {
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "zh-CN,zh;q=0.9",
            "cache-control": "no-cache",
            "cookie": "Hm_lvt_f9e56acddd5155c92b9b5499ff966848=1747779025; HMACCOUNT=8BAF0E59DF6DCC39; Hm_lpvt_f9e56acddd5155c92b9b5499ff966848=1747779033",
            "pragma": "no-cache",
            "priority": "u=0, i",
            "referer": "https://www.89ip.cn/",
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

    # 4.2 启动方法
    def run(self):
        for i in range(1, 10):
            data = self.get_one_page_ip(i)
            self.save_ip(data)
            print("=== 89代理等待采集下一页")
            time.sleep(5)

    # 4.3 采集每一页的数据
    def get_one_page_ip(self, page):
        url = f"https://www.89ip.cn/pvq/index_{page}.html"
        resp = self.session.get(url)
        # print(resp.text)
        tree = etree.HTML(resp.text)
        print("=== 89代理开始解析数据")
        trs = tree.xpath("//table[@class='layui-table']/tbody/tr")
        result = []
        for tr in trs:
            ip = tr.xpath("./td[1]/text()")
            port = tr.xpath("./td[2]/text()")
            ip = "".join(ip).strip()
            port = "".join(port).strip()
            proxy_ip = ip + ":" + port
            print(proxy_ip)
            result.append(proxy_ip)
        return result


# 2. 主程序
def run():
    # while 1:  实际情况应该每隔多久采集一次，这里就不放开了
    # 2.1 快代理采集 --> 3.6 由原来的函数启动编程类对象启动
    # kuaidaili()
    KuaiIp().run()
    # 2.2 IP89采集--> 4.4 由原来的函数启动编程类对象启动
    # ip_89_caiji()
    Ip_89().run()
    # time.sleep(60 * 3)


# 1. 程序入口
if __name__ == '__main__':
    run()
