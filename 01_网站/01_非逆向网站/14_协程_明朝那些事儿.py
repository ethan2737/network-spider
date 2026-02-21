"""
实现方案解析：
1. 已明确数据在页面源代码中
2. 拿到主页的页面源代码
3. 在源代码中解析出
    卷名 == scroll、
    章节名 == chapter、
    章节对应的url == href、
    章节内容 == text
4. 下载内容
    使用协程下载章节

"""
# 导入工具库
import requests
from lxml import etree
import asyncio
import aiohttp
import aiofiles
import os

# 共享请求头
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/134.0.0.0 Safari/537.36",
}


def get_page_source(url):
    """获取页面源代码"""
    data = []  # 准备空列表，用来存储数据，数据格式[{'卷名':'第一卷','章节':'章节名','url':'url地址'}]
    resp = requests.get(url, headers=headers)
    resp.encoding = "UTF-8"
    page_source = resp.text  # 页面源代码
    tree = etree.HTML(page_source)  # 解析内容
    scrolls = tree.xpath('//div[@class="mulu"]')  # 7卷中的每一卷，放在列表中
    for scroll in scrolls:
        trs = scroll.xpath(".//table/tr")  # table中的每一行
        scroll = trs[0].xpath(".//a/text()")  # 第一行tr是卷名
        scroll = "".join(scroll).strip().replace("：", "_")  # 把卷名做格式化处理，直接拿到字符串,不能直接使用冒号，在window系统中会报错
        for tr in trs[1:]:
            tds = tr.xpath(".//td")  # 所有的列
            for td in tds:
                chapter = td.xpath(".//text()")  # 拿到章节名字
                chapter_url = td.xpath(".//a/@href")  # 拿到章节的链接地址
                chapter = "".join(chapter).strip().replace(" ", "_")  # 拼接后直接拿到字符串
                chapter_url = "".join(chapter_url)
                # 把数据以字典的方式存起来
                dic = {
                    "卷名": scroll,
                    "章节": chapter,
                    "章节地址": chapter_url,
                }
                # 放入上面准备的数据列表中返回
                data.append(dic)
    # 返回值
    return data


async def download_one(url, file_path):
    """定义协程任务：下载章节"""
    print(f"开始下载{url}正文内容……")
    try:
        # 1. 创建异步会话
        async with aiohttp.ClientSession() as session:
            # 2. 发起异步请求,等待获得响应
            async with session.get(url, headers=headers) as resp:
                if resp.status == 200:
                    # 3. 拿到章节正文源代码
                    chapter_text = await resp.text(encoding="utf-8")
                    # 解析正文内容
                    tree = etree.HTML(chapter_text)
                    text = tree.xpath('//div[@class="content"]//p/text()')
                    text = "".join(text).strip().replace("\n", "").replace("\t", "").replace(" ", "")
                    # 异步写入文件
                    async with aiofiles.open(file_path, mode="w", encoding="utf-8") as f:
                        # 等待写入文件
                        await f.write(text+"\n")
                else:
                    print(f"请求失败,状态码：{resp.status}")
    except aiohttp.InvalidUrlClientError as e:
        print(f"无效的url:{url},错误：{e},已跳过")
        with open("./无效的url.txt",mode="a",encoding="utf-8") as f:
            f.write(url+"\n")
    except Exception as e1:
        print(f"其他错误：{e1}")
    # 提示内容
    print(f"恭喜你{file_path}下载完成")


async def download_file_path(lst):
    """构造文件的下载路径,创建协程任务"""
    # 1. 构建协程任务池
    tasks = []
    # 从数据中取出卷名
    for data in lst:
        scroll = data["卷名"]  # 在字典中去卷名
        chapter = data["章节"]  # 在字典中去章节名
        chapter_url = data["章节地址"]  # 在字典中去章节地址 --> 使用协程去下载里面的内容
        # 判断文件夹是否存在
        if not os.path.exists(scroll):
            # 如果不存在则创建文件夹
            os.makedirs(scroll)

        # 拼接文件的保存路径
        file_path = f"{scroll}/{chapter}.txt"
        # 把协程对象封装成任务对象，放入任务池中统一管理
        tasks.append(asyncio.create_task(download_one(chapter_url, file_path)))
    # 统一等待任务结束
    await asyncio.wait(tasks)


def main():
    """主方法，调用各种功能"""
    # 下载数据的url地址
    url = "https://www.mingchaonaxieshier.com/"
    # 把返回值赋值给章节列表
    chapter_list = get_page_source(url)
    # 启动事件循环,执行协程任务
    asyncio.run(download_file_path(chapter_list))


if __name__ == '__main__':
    """程序入口"""
    main()
