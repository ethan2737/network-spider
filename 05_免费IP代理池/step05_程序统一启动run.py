"""
此模块作用：将整个程序串联起来，统一通过此程序启动
将各个模块的run()方法导入
通过多进程启动

"""
from multiprocessing import Process
from step01_collections_ip import run as col_run
from step03_verify_ip import run as verify_run
from step04_api接口 import run as api_run


# 14.1 启动方法
def run():
    # 14.2 创建采集IP进程
    p1 = Process(target=col_run)
    # 14.3 创建检验IP进程
    p2 = Process(target=verify_run)
    # 14.4 提供API进程
    p3 = Process(target=api_run)

    # 14.5启动进程
    p1.start()
    p2.start()
    p3.start()


# 14 程序入口
if __name__ == '__main__':
    run()
