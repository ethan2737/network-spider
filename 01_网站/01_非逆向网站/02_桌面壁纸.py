"""
练习BS4解析
1.解析主页套图url，发送请求获取子页面url
2.找到子页面中的图片src，请求图片内容，下载保存

实现功能：
1、支持选择分类下载
2、支持分页下载
3、要求下载图集中的所有图片

"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import time


def get_img_album_url(url, headers):
    # 第一次请求
    first_resp = requests.get(url, headers=headers)
    first_resp.encoding = "gbk"
    first_soup = BeautifulSoup(first_resp.text, "html.parser")
    a_list = first_soup.find("ul", attrs={"class": "pic-list2 clearfix"}).find_all("a")[1:]
    for a in a_list:
        href = a.get("href")
        second_url = urljoin(url, href)  # url与href拼接，得到第二次请求的url
        # print(second_url)
        time.sleep(1)
        get_img_album_list(url, second_url, headers)


def get_img_album_list(url, second_url, headers):
    # 第2次请求：访问壁纸详情页
    second_resp = requests.get(second_url, headers=headers)
    second_resp.encoding = "gbk"
    second_soup = BeautifulSoup(second_resp.text, "html.parser")
    # 找到图集列表的url
    a_2_list = second_soup.find("ul", attrs={"id": "showImg"}).find_all("a")
    for a2 in a_2_list:
        a2_href = a2.get("href")
        third_url = urljoin(url, a2_href)
        # print(third_url)
        time.sleep(1)
        get_bing_img(third_url, headers)


def get_bing_img(third_url, headers):
    # 第三次请求：下载高清大图
    third_resp = requests.get(third_url, headers=headers)
    third_resp.encoding = "gbk"
    third_soup = BeautifulSoup(third_resp.text, "html.parser")
    tag_img = third_soup.find("img", attrs={"id": "bigImg"})
    img_src = tag_img.get("src")
    # print(img_src)
    time.sleep(1)
    download_img(img_src, headers)


def download_img(img_src, headers):
    # 下载图片
    download_img_resp = requests.get(img_src, headers=headers)
    file_name = img_src.split("/")[-1]
    file_path = "download"
    if not os.path.exists(file_path):
        os.makedirs(file_path)
    with open(f"{file_path}/{file_name}", "wb") as f:
        f.write(download_img_resp.content)
    print(f"{file_name}下载完成！")


def main():
    print("(1:风景) (2:美女) (3:创意) (4:汽车) (5:体育)")
    classification_choice = int(input("请选择你要下载的分类编号："))
    classification_dic = {
        "1": "fengjing",
        "2": "meinv",
        "3": "chuangyi",
        "4": "qiche",
        "5": "tiyu",
    }
    # 请求头
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/136.0.0.0 Safari/537.36",
        "cookie": "ip_ck=5MSD7/vyj7QuMzMyODE1LjE3NDMxNDQxMjQ%3D; Adshow=3; z_pro_city=s_provice%"
                  "3Dtianjin%26s_city%3Dtianjin; userProvinceId=3; userCityId=627; userCountyId=0; "
                  "userLocationId=75831; lv=1747103335; vn=3; Hm_lvt_ae5edc2bc4fc71370807f6187f0a2dd0"
                  "=1744789269,1747103336; HMACCOUNT=2CF2C0AD6BFE051D; cpaJumpBtn=1; z_day=icnmo11564%"
                  "3D1%26ixgo20%3D1; Hm_lpvt_ae5edc2bc4fc71370807f6187f0a2dd0=1747106736; questionnaire"
                  "_pv=1747094403",
        "referer": "https://desk.zol.com.cn/pc/",
    }
    page = int(input("请输入要下载的页码："))
    if page == 1:
        # 首页url
        url = f"https://desk.zol.com.cn/{classification_dic['%s' % classification_choice]}/"
        # 获取图集url
        get_img_album_url(url, headers)
    else:
        url = f"https://desk.zol.com.cn/{classification_dic['%s' % classification_choice]}/{page}.html"
        # 获取图集url
        get_img_album_url(url, headers)


if __name__ == '__main__':
    main()
