""""
网站地址:
https://www.shicimingju.com/book/hongloumeng.html

目标数据:从该网站提取红楼梦所有文章的内容
1. 书名
2. 书的介绍
3. 每一回的内容
4. 每一回存成一个文件
"""
import requests
from lxml import etree
from urllib.parse import urljoin
import re


def get_main_information(session, main_url, my_headers):
    """
    提取书名、简介、每一回的url
    :param session:
    :param main_url: 主页url
    :param my_headers: 请求头信息
    :return: 详情页地址
    """
    main_resp = session.get(main_url, headers=my_headers)
    main_resp.encoding = main_resp.apparent_encoding
    tree = etree.HTML(main_resp.text)
    title = tree.xpath("//div[@class='title-h2 bor']/h1/text()")[0]  # 书名
    information = re.sub(r"\s", "", "".join(tree.xpath("//div[@class='infor']//text()")))  # 书的简介
    # 提取每一回的详情url
    href_list = tree.xpath("//div[@class='contbox cont11']/div/a/@href")
    main_dic = {
        "title": title,
        "information": information,
        "href_list": href_list,
    }
    return main_dic


def get_details_information(main_url, session, main_dic, my_headers):
    """
    提取每一回的标题和内容
    :param main_dic:
    :param session:
    :param main_url:
    :param list: 每一回的url地址
    :param my_headers: 请求头
    :return:数据字典
    """
    detail_title_list = []
    detail_main_body = []
    for href in main_dic["href_list"]:
        """循环请求详情页url"""
        detail_url = urljoin(main_url, href)
        detail_resp = session.get(detail_url, headers=my_headers)
        detail_resp.encoding = detail_resp.apparent_encoding
        tree = etree.HTML(detail_resp.text)
        # 提取每一回的标题和内容
        detail_title = tree.xpath("//div[@class='title-h2']/h1/text()")[0]
        main_body = "".join(tree.xpath("//div[@class='text p_pad']//text()"))
        main_body = re.sub(r"\s", "", main_body).replace("&nbsp;", "")
        detail_title_list.append(detail_title)
        detail_main_body.append(main_body)
        print(f"{detail_title}已添加进列表")
    detail_dic = {
        "detail_title_list": detail_title_list,
        "detail_main_body": detail_main_body,
    }
    print("列表装填完成！！！")
    return detail_dic


def download_text(main_dic, detail_dic):
    """
    下载内容
    :return:
    """
    # 下载书名和简介
    with open(f"./数据存储/01_文本数据/红楼梦/{main_dic['title']}.txt", "w", encoding="utf-8") as f1:
        f1.write(main_dic["information"])
        print(f"============{main_dic['title']}写入完成！=============")

    # 下载章回标题和正文内容
    for detail_title, main_body in zip(detail_dic["detail_title_list"], detail_dic["detail_main_body"]):
        with open(f"./数据存储/01_文本数据/红楼梦/{detail_title}.txt", "w", encoding="utf-8") as f2:
            f2.write(main_body)
        print(f"{detail_title}写入完成！！")


def main():
    """
    主函数，定义请求地址和请求头信息
    :return:
    """
    session = requests.session()
    main_url = "https://www.shicimingju.com/book/hongloumeng.html"
    my_headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=0, i",
        "referer": "https://www.shicimingju.com/book/",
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
    # 提取首页的书名、简介、详情页链接
    main_dic = get_main_information(session, main_url, my_headers)
    detail_dic = get_details_information(main_url, session, main_dic, my_headers)
    print("==============准备下载！！！！！=============")
    download_text(main_dic, detail_dic)


if __name__ == '__main__':
    main()
