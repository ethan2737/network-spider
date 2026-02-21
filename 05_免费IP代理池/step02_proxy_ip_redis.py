"""
该模块负责免费代理IP池数据存储
从网页获取的免费代理IP存储到Redis中
使用IP时，从Redis中取出数据

"""
from redis import Redis
import random


# 6 创建一个Redis类
class ProxyRedis:
    def __init__(self):  # 6.1 初始化链接数据库
        self.red = Redis(
            host="localhost",
            port=6379,
            db=1,
            password="",
            decode_responses=True  # 是否需要解码
        )

    # 6.2 向数据库增加IP数据
    def add_ip(self, ip):
        if not self.red.zrank("proxy_ip", ip):
            # zset存储数据，初始ip50分
            self.red.zadd("proxy_ip", {ip: 50})
            print(f"采集到了一个新IP{ip}，已经存储到Redis")
        else:
            print(f"采集到了一个新IP{ip},已经存在，丢弃！")

    # 10.2 获取数据的方法
    def get_all_ips(self):
        return self.red.zrange("proxy_ip", 0, -1)  # 取出所有IP

    # 12.7 IP可用，设置满分
    def set_max_score(self, ip):
        return self.red.zadd("proxy_ip", {ip: 100})  # 满分

    # 12.9 ip不可用，减分
    def desc_score(self, ip):
        self.red.zincrby("proxy_ip", -10, ip)  # 减10分
        # 如果减到0分，删除IP
        score = self.red.zscore("proxy_ip", ip)
        if score == 0:
            self.red.zrem("proxy_ip", ip)

    # 13.7 获取可用IP
    def get_usable_ip(self):
        # 首选选择满分的ip,就是从100分到100分, 0到-1全拿
        ips = self.red.zrangebyscore("proxy_ip", 100, 100, 0, -1)
        if not ips:
            # 没有满分的，随机拿一个就行，都一样
            ips = self.red.zrangebyscore("proxy_id", 1, 100, 0, -1)
        return random.choice(ips)  # 从里面随机选择一个返回
