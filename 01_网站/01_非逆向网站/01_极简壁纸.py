# 需要的模块
import os  # 处理文件路径和目录
import aiohttp  # 异步http客户端请求
import asyncio  # 异步IO框架
import json  # 处理JSON

# 请求地址
url = "https://api.zzzmh.cn/v2/bz/v3/getData"

# 请求头
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36",
    "content-type": "application/json;charset=UTF-8",
    "referer": "https://bz.zzzmh.cn/",
}

# 创建下载目录
downloads_folder = "D:\\桌面壁纸"
if not os.path.exists(downloads_folder):
    #  确保目录存在，如果不存在则创建
    os.makedirs(downloads_folder)


async def download_image(session, img_url, filename):
    """
    异步下载方法
    :param session: 使用异步上下文管理发起get请求
    :param img_url: 请求图片的下载地址
    :param filename:文件名
    :return:
    """
    async with session.get(img_url, headers=headers) as resp:
        # 判断响应状态
        if resp.status == 200:
            with open(os.path.join(downloads_folder, filename), "wb") as f:
                f.write(await resp.read())
                print(filename, "--下载成功")
        else:
            print(f"Failed to download {filename}:{resp.status}")


async def create_tak(data, i):
    """
    主异步函数，创建下载任务
    :return:
    """

    # 创建异步客户端请求
    async with aiohttp.ClientSession() as session:
        # 请求参数
        data = json.dumps(data, separators=(",", ":"))
        async with session.post(url, headers=headers, data=data) as response:
            response_json = await response.json()
            """
            通过观察发现，图片的下载地址分别为：
            "https://api.zzzmh.cn/v2/bz/v3/getUrl/37aa5dc36d88444786b6b543845963ba29"
            "https://api.zzzmh.cn/v2/bz/v3/getUrl/4d5b121d880511ebb6edd017c2d2eca219"
            url 的后缀要么是19，要么是29，正好对应list中的"t"值，后最前面的字符串就是 i 值
            """
            pic_id = [item["i"] for item in response_json["data"]["list"]]  # 37aa5dc36d88444786b6b543845963ba
            pic_sort = [item["t"] for item in response_json["data"]["list"]]  # 1或者2
            pic_order = 1
            tasks = []
            for pid, sort in zip(pic_id, pic_sort):  # zip按 pic_id 和 pic_sort 两个列表按元素一一配对，生成元组迭代器，通过for循环进行元组解包
                if sort == 1:
                    img_url = f"https://api.zzzmh.cn/v2/bz/v3/getUrl/{pid}19"
                elif sort == 2:
                    img_url = f"https://api.zzzmh.cn/v2/bz/v3/getUrl/{pid}29"
                filename = f"{i}.{pic_order}.jpg"  # 文件名：页数+图片下载的顺序
                tasks.append(download_image(session, img_url, filename))  # 隐式创建任务对象，与gather共同使用
                pic_order += 1
            await asyncio.gather(*tasks)  # 此处使用了gather,会自动完成协程任务的包括，不再需要上一步显式创建任务对象 asyncio.create_task
            # *tasks *的作用是打散，将tasks列表，解包成task1/task2……，事件循环自动调度任务，并发执行


def main():
    """
    通过不同的方式选择下载桌面壁纸
    :return:
    """
    number = int(input("方式1:范围下载;方式2：固定页数下载，请选择（1 or 2）；"))
    if number == 1:
        page = int(input("请输入要下载的范围目标页码号（如第1-3页）："))
        for i in range(1, page + 1):
            # 请求参数
            data = {
                "category": 0,
                "categoryId": 0,
                "color": 0,
                "current": i,
                "ratio": 0,
                "resolution": 0,
                "size": 24,
                "sort": 0,
            }
            asyncio.run(create_tak(data, i))

    elif number == 2:
        page = int(input("请输入要下载的目标页码号（例如第3页）："))
        data = {
            "category": 0,
            "categoryId": 0,
            "color": 0,
            "current": page,
            "ratio": 0,
            "resolution": 0,
            "size": 24,
            "sort": 0,
        }
        asyncio.run(create_tak(data, page))


if __name__ == '__main__':
    main()
