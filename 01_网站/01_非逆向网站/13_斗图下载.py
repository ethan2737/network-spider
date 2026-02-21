"""
目标网站:https://www.doutupk.com/article/list/?page=2

逻辑梳理：
1. 每一页有10个分组，每一组中有4张图片
2. 10组图片被包括在<div class='col-sm-9 center-wrap'>这个div里面
3. 在这个div里面，每一个<a>就是一组图片
4. 图片的位置在<a>/<div>[2]//div/img/@data-original
5. data-original属性值才是真的图片地址，而img标签里面的src是懒加载的默认展位图
6. 拿到所有的data-original，进行下载即可。
    1.获取src 使用一个进程，里面可以开启多线程
    2.下载图片，使用一个进程，里面可以开启多线程
    3.进程之间通过队列通信
7. 经过梳理，程序的结构是一个入口、一个主函数、两个方法（获取地址、下载图片）、两个进程，每个进程中开启多线程。

这个网站案例有个简单的反爬措施：
1. 保存图片后打不开
2. 把图片的后缀名修改成txt，里面显示的代码内容提示内容错误……
3. 证明这个请求有问题，需要检查请求头的内容
4. 可以把页面的请求头，换成图片的请求头

"""

import requests
from lxml import etree
from multiprocessing import Process, Queue
from concurrent.futures import ThreadPoolExecutor


def get_img_src(url, headers, session, q):
    """
    获取图片地址的方法
    :return:
    """
    resp = session.get(url, headers=headers)
    tree = etree.HTML(resp.text)
    # 拿到href的列表，4个href是一个列表
    a_list = tree.xpath("//div[@class='col-sm-9 center-wrap']/a")
    for a in a_list:
        # 从列表中循环中每一个href
        for each_src in a.xpath(".//img/@data-original"):
            q.put(each_src)
            print(f"{each_src}已装填进管道！")
    # 队列结束标识符
    q.put("over!")


def download_img(src):
    """
    下载图片的方法
    :return:
    """
    # 请求图片地址
    download_session = requests.session()
    download_headers = {
        "accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "dnt": "1",
        "host": "img.doutupk.com",
        "pragma": "no-cache",
        "sec-ch-ua": "\"Not)A;Brand\";v=\"99\", \"Google Chrome\";v=\"127\", \"Chromium\";v=\"127\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "image",
        "sec-fetch-mode": "no-cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36"
    }
    filename = src.split("/")[-1]
    download_resp = download_session.get(src, headers=download_headers)
    with open(f"./斗图/{filename}", "wb") as f:
        f.write(download_resp.content)
    print(f"{filename}保存完成！")


def get_img_src_process(q, url, headers, session):
    """
    获取图片地址的进程
    :return:
    """
    print("*****图片提取进程启动*****")
    with ThreadPoolExecutor(3) as t:
        # 开启线程池，把获取图片地址的任务放入线程池，用三个线程执行任务
        t.submit(get_img_src, url, headers, session, q)


def download_img_process(q):
    """
    下载图片的进程
    :return:
    """
    with ThreadPoolExecutor(20) as t:
        print("*****图片下载进程启动*****")
        while 1: # 循环从队列中拿图片地址
            src = q.get()
            if src == "over!":# 判断结束标识符
                break
            # 启用线程池，用10个线程执行下载任务

            t.submit(download_img, src)


def main():
    """
    主方法，执行整个程序
    :return:
    """
    # 斗图主页地址
    url = "https://www.doutupk.com/article/list/?page=1"
    headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "cookie": "_agep=1743390183; _agfp=a5e2fbcb6f08b963254c541e9132e111; _agtk=55beb9907523904a4075dcaffeaf35e2; Hm_lvt_2fc12699c699441729d4b335ce117f40=1747437677; HMACCOUNT=8BAF0E59DF6DCC39; XSRF-TOKEN=eyJpdiI6IjZ6aGJWRmIrQzMrQm9LSWR2UWc5U0E9PSIsInZhbHVlIjoiVFhONnpIeDVXVjdDMW5SNFp1SzEzdGhJUlFCM1I4NjBmWUR3TGtRdWE2aDB5Tzh4R1hJUUpIRSthSldIeUVnRCIsIm1hYyI6ImExYmZiMjI5NmI5NzdiNjVlODNmYWE0Njg4ZWYwZDlkMmUwOGY4ZWQ5YWI0Nzg3YjAzZWJjN2VjYjcyNDVkZmEifQ%3D%3D; doutula_session=eyJpdiI6IkdqT2srWXVDeWVSSlFDZjl2TWxhV2c9PSIsInZhbHVlIjoib2pOR0ZydlZFZU80UEptMjJSSXBDQ1JTM3VKa0p3a0hcL3Awd2pFNHBEekd1bXVtOThTcjMzOHVHRFNqbWI5OTEiLCJtYWMiOiI5ODc5MmU2NTI4MmE1YWMwZTI4MTU4YzQ0ZGUyYzFhY2QwMDY1MjcxOTk1YWIxNmYyNGQ5MTFlN2E1NTllNGE4In0%3D; Hm_lpvt_2fc12699c699441729d4b335ce117f40=1747438013",
        "host": "www.doutupk.com",
        "pragma": "no-cache",
        "referer": "https://www.doutupk.com/article/list/?page=2",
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
    session = requests.session()
    # 创建队列
    q = Queue()
    # 创建2个进程
    get_process = Process(target=get_img_src_process, args=(q, url, headers, session))
    download_process = Process(target=download_img_process, args=(q,))
    # 启动进程
    get_process.start()
    download_process.start()


if __name__ == '__main__':
    """程序入口：启动程序"""
    main()
