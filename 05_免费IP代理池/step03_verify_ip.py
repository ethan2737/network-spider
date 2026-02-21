"""
用来做IP校验的
拿到所有IP地址后，发送请求：
如果可以用，就是ok的，分值调整到100
如果不可用或者超时，就是ok的，分值减10


"""
# 9导入数据库模块
import time
from step02_proxy_ip_redis import ProxyRedis
# 11 检测可定是批量的检测，所以使用协程
import asyncio
import aiohttp
# 查看报错信息
import traceback


# 12.2 协程任务
async def check_work(ip, sem, pr):
    # 12.5 异常处理
    try:
        # 12.4 设置等待时间和请求头
        timeout = aiohttp.ClientTimeout(10)
        my_headers = {
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "zh-CN,zh;q=0.9",
            "cache-control": "no-cache",
            "connection": "keep-alive",
            "cookie": "BIDUPSID=6DBC772F807F1B8E317E6CD527B0CE7E; PSTM=1747790349; BAIDUID=6DBC772F807F1B8E157A733DCEFBC71E:FG=1; BD_HOME=1; BD_UPN=12314753; BAIDUID_BFESS=6DBC772F807F1B8E157A733DCEFBC71E:FG=1; BA_HECTOR=80840la1aga48h8gak25212581ak2m1k2qage25; ZFY=t745uRAat6N0yEw1bNAxTZ7eZW2zIF2:BhpqDV52383g:C",
            "host": "www.baidu.com",
            "pragma": "no-cache",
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
        # 12.3 协程发起请求
        async with sem:
            async with aiohttp.ClientSession(timeout=timeout, headers=my_headers) as session:
                # 对校验网站，直接挂载代理访问
                async with session.get("http://www.baidu.com", proxy="http://" + ip) as resp:
                    await resp.content.read()
                    if resp.status in [200, 302]:  # 判断响应的状态码即可
                        print("ip可用，设置为100分")
                        # 12.6 IP可用，设置满分，到step02中补充方法
                        pr.set_max_score(ip)
                    else:
                        print("ip不可用，减10分")
                        # 12.8 IP不可用，减分，到step02中补充方法
                        pr.desc_score(ip)
    except Exception as e:
        # 如果IP报错了，也是不可用
        print("ip不可用，减10分")
        pr.desc_score(ip)
        # print(traceback.format_exc()) # 如果全是正确或者全是错误可以查看报错信息


# 12.1 创建协程函数
async def check_all_ips(ips, pr):
    # 设置信号量，控制并发量
    sem = asyncio.Semaphore(20)
    tasks = []
    for ip in ips:
        # 封装协程任务成对象，所以接着去创建任务对象
        tk = asyncio.create_task(check_work(ip, sem, pr))
        tasks.append(tk)
    await asyncio.wait(tasks)


# 8 启动函数
def run():
    time.sleep(10)  # 校验的启动要晚于采集
    # 10 创建数据库对象
    pr = ProxyRedis()
    while 1:
        # 10.1 从数据库中取数据，到step02中补充取数据的方法
        ips = pr.get_all_ips()
        # 12 启动协程时间循环，补充协程对象
        asyncio.run(check_all_ips(ips, pr))
        time.sleep(60 * 5)  # 每隔5分钟检测一次


# 7 程序入口
if __name__ == '__main__':
    run()
