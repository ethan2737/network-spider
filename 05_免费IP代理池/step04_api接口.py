"""
api接口：让用户可以通过http协议访问免费代理池中的IP
例如：http://xxxx.xxx.xxx/get_ip

搭建服务器使用sanic
需要安装库
pip install sanci
pip install sanci_cors

"""
# 13.2 导入相关的库
import time
from step02_proxy_ip_redis import ProxyRedis
from sanic import Sanic, text
from sanic_cors import CORS  # 解决跨域问题，让访问api不受限制

# 13.3 创建一个web应用程序
app = Sanic("ip")
CORS(app)  # 接触跨域限制

# 13.4 创建数据库对象
red = ProxyRedis()


# 13.5 挂路由，当有人访问该url的时候，执行xxx操作
# 例如：http://127.0.0.1:10086/get_ip
@app.route("get_ip")
def sanic_server(req):
    # 定义一个函数，名字无所谓，这个的功能是拿到一个可用的ip
    # 13.6 获得可用的IP，需要到step02中补充方法
    ip = red.get_usable_ip()
    # 13.8 把返回的内容交给浏览器
    return text(ip)


# 13.1 启动函数
def run():
    time.sleep(20)  # 提供API接口应该晚于采集、校验
    # 13.9 启动web应用程序
    app.run(host="127.0.0.1", port=10086)
    # 最终提供的地址：http://127.0.0.1:10086/get_ip


# 13 程序入口
if __name__ == '__main__':
    run()
