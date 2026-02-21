"""
练习的网站:https://www.nangua2025.com/vodplay/37759-1-1.html
这个网站相对比较复杂，是两层m3u8，并且ts的文件名是被修改过的。

找这种网站的逻辑：搜索正在热映的电影或者电视剧，直接可以播放的都差不多

网站显示视频的逻辑：
1. 如果是短视频，一般网站通过<video src="xxxxx.mp4"></video>标签直接把视频嵌入wangye
2. 中、长视频一般是通过<iframe>框架标签引入播放地址，所以在页面中是看不到src的，需要进入到<iframe>框架内部找

网站挂载长视频的逻辑：
1. 把视频资源进行切片处理，切成几秒钟一个的小片段，xxx.ts
2. 通过m3u8文件，把这些 ts 切片保存在一起
3. 播放的时候，直接拉取m3u8文件，就相当于获取到了视频的所有资源
4. 分段下载播放即可

"""
import asyncio
import aiohttp
import aiofiles
import requests
import re
from urllib.parse import urljoin
import os

# 全局请求
session = requests.session()
head = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "cookie": "history=%5B%7B%22name%22%3A%22%E5%BA%B7%E7%86%99%E7%8E%8B%E6%9C%9D%22%2C%22pic%22%3A%22https%3A%2F%2Fimg999.51weizhang.cn%2Fupload%2Fvod%2F20221013-15%2Fcba8b5d7036bc258223b6cf1b9c93efd.jpg%22%2C%22link%22%3A%22%2Fvodplay%2F37759-1-1.html%22%2C%22part%22%3A%22%E7%AC%AC01%E9%9B%86%22%7D%5D",
    "pragma": "no-cache",
    "priority": "u=0, i",
    "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "none",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
}
session.headers = head


def get_first_m3u8(url):
    # 第一次请求，获取第一层m3u8文件
    first_resp = session.get(url)
    first_resp.encoding = first_resp.apparent_encoding
    print(first_resp.text)
    pattern = re.compile(r'"link_pre":"","url":"(?P<m3u8_1>.*?)",')
    # 等到了第一层m3u8文件的请求地址
    m3u8_1 = pattern.search(first_resp.text).group("m3u8_1")
    m3u8_1 = m3u8_1.replace("\\", "").strip()
    # print(m3u8_1)
    return m3u8_1  # 返回这个地址


def download_m3u8(url):
    # 第二次请求：请求m3u8地址，把响应内容写入文件
    second_resp = session.get(url)
    with open("./数据存储/03_视频音频数据/01_videos/index1.m3u8", "wb") as f:
        f.write(second_resp.content)
    print("=== index1.m3u8 文件下载完成")


def whether_next_m3u8():
    # 读取已经下载的index.m3u8文件
    with open("./数据存储/03_视频音频数据/01_videos/index1.m3u8", "r", encoding="utf-8") as f:
        for line in f:  # 逐行读取内容
            if line.startswith("#EXT-X-STREAM-INF:"):
                return f.readline().strip()  # 如果是以上面的字符串开头，就读取下一行
    # 如果不是就返回False，证明没有下一层
    return False


async def download_all_ts(m3u8_1):
    # 协程信号量
    sem = asyncio.Semaphore(100)
    tasks = []
    f2 = open("./数据存储/03_视频音频数据/01_videos/finally.m3u8", "w", encoding="utf-8")
    with open("./数据存储/03_视频音频数据/01_videos/index1.m3u8", "r", encoding="utf-8") as f1:

        for line in f1:
            line = line.strip()
            if line.startswith("#"):  # 如果已#开头，就过滤掉
                # 在新文件里保留源文件的内容
                f2.write(line)
                f2.write("\n")
                continue
            print(m3u8_1)
            if not line.startswith("https"):  # 如果不是以协议开头，就做拼接
                ts_url = urljoin(m3u8_1, line)

            file_name = ts_url.split("/")[-1]
            f2.write(file_name)
            f2.write("\n")
            # 创建协程任务对象
            tasks.append(asyncio.create_task(download_one_ts(ts_url, file_name, sem)))
        await asyncio.wait(tasks)
    # 刷新并关闭
    f2.flush()
    f2.close()


async def download_one_ts(ts_url, file_name, sem):
    print(f"=== {file_name}开始下载")
    # 开启信号量
    async with sem:
        while True:  # 报错后的重试逻辑
            try:
                # 加入等待超时，让效率更高
                timeout = aiohttp.ClientTimeout(total=10)  # 超过10秒报错
                async with aiohttp.ClientSession(headers=head, timeout=timeout) as session_download:
                    async with session_download.get(ts_url) as response:
                        content = await response.content.read()
                        async with aiofiles.open(f"./数据存储/03_视频音频数据/01_videos/{file_name}", "wb") as f:
                            await f.write(content)
                            break
            except Exception as e:  # 捕获报错信息，重试
                print(f"=== {file_name}下载失败，开始重试")
    print(f"=== {file_name}下载完毕")


def merge():
    print("=== 开始合并视频")
    with open("./数据存储/03_视频音频数据/01_videos/finally.m3u8", "r", encoding="utf-8") as f1, \
            open("./数据存储/03_视频音频数据/ok/new_finally.m3u8", "w", encoding="utf-8") as f2:
            for line in f1:
                old_line = line.strip()
                new_line = old_line.replace(".jpeg",".ts")
                f2.write(new_line + "\n")
                if line.startswith("#"):
                    continue

                # 复制并重命名文件
                with open("./数据存储/03_视频音频数据/01_videos/" + old_line, "rb") as f3,\
                    open("./数据存储/03_视频音频数据/ok/" + new_line, "wb") as f4:
                    f4.write(f3.read())
                    f4.seek(0)
                    f4.write(b"\xff\xff\xff\xff")
    print("jpeg处理完毕！")

    os.chdir("./数据存储/03_视频音频数据/ok") # 让程序进入ok文件夹
    # 执行合并命令
    result = os.popen("ffmpeg -i new_finally.m3u8 -c copy 1.mp4").read()
    print(result)
    # 退出文件夹
    os.chdir("../../")
    print("合并成功!")




def main():
    # 视频地址
    url = "https://www.nangua2025.com/vodplay/37759-1-1.html"
    # 获取m3u8文件地址并下载文件到本地
    m3u8_1 = get_first_m3u8(url)
    print("=== 已获取m3u8文件地址：准备下载")
    download_m3u8(m3u8_1)
    print("=== 已下载m3u8文件：判断是否有第二层地址")
    # 判断是否还有下一层m3u8地址
    m3u8_2 = whether_next_m3u8()
    print(f"=== 判断完成：{m3u8_2}")
    while m3u8_2:  # 如果有下一层，增需要拼接地址，请求并下载内容
        m3u8_2 = urljoin(m3u8_1, m3u8_2)
        download_m3u8(m3u8_2)
        print("=== 第二层m3u8下载完成")
        # 继续判断是否还有下一层
        print("=== 继续判断是否有下一层")
        m3u8_2 = whether_next_m3u8()
        print(f"=== 判断完成：{m3u8_2}")
    # 启动协程事件循环下载所有 ts 文件
    asyncio.run(download_all_ts(m3u8_1))
    # 合并视频
    merge()


if __name__ == '__main__':
    main()
