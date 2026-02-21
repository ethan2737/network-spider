import requests
import execjs
from lxml import etree

url = "https://ec.chng.com.cn/channel/home/#/"
my_headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
}

# 使用session请求
session = requests.session()


def first_req():
    """
    从HTML页面中解析出TS代码片段
    :return:
    """
    resp1 = session.get(url, headers=my_headers)
    # print(resp1.text)
    obj_html = etree.HTML(resp1.text)
    func_code = obj_html.xpath("//script[1]/text()")[0]
    return func_code


def second_req(func_code):
    with open("2-核心算法.js", mode="r", encoding="utf-8") as f:
        js_code = f.read().replace("!'func_code'", func_code)
    # 保存一份环境代码方便报错后进行调试
    open("test.js", mode="w", encoding="utf-8").write(js_code)
    js = execjs.compile(js_code)
    cookie = js.call("get_cookie")
    print(cookie)
    # 处理cookies
    cookies = {
        cookie['name']: cookie['value']
    }
    resp2 = session.get(url, headers=my_headers, cookies=cookies)
    print(resp2.status_code)
    resp2.encoding = "utf-8"
    print(resp2.text)


if __name__ == '__main__':
    func_code = first_req()
    second_req(func_code)
