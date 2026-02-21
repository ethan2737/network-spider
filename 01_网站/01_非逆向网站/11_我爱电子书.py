"""
目标网站: http://www.woaidu.cc/login.php?jumpurl=

需求:
1. 完成登陆操作, 看到书架中的内容
2. 案例涉及内容Session和cookie保持会话
3. 过验证码
    1. 使用ddddocr
    2. 使用三方平台 图鉴

"""

# # 方式一：先使用账户密码登录，进入我的书架页面，请求我的书架url
# import requests
#
# url = "http://www.woaige.net/bookcase.php"
# # 此时，登录所需要的信息已经在请求头的cookie中
# my_headers = {
#     "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
#     "accept-encoding": "gzip, deflate",
#     "accept-language": "zh-CN,zh;q=0.9",
#     "cache-control": "no-cache",
#     "connection": "keep-alive",
#     "cookie": "Hm_lvt_2df76952c7491058d07d6f137bbc0868=1747359234; HMACCOUNT=2CF2C0AD6BFE051D; username=User; t=75066845286826979d93a5c; Hm_lpvt_2df76952c7491058d07d6f137bbc0868=1747359735",
#     "host": "www.woaige.net",
#     "pragma": "no-cache",
#     "referer": "http://www.woaige.net/book/1285061/",
#     "upgrade-insecure-requests": "1",
#     "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
# }
# # 直接请求地址即可
# resp = requests.get(url, headers=my_headers)
# # 在返回的数据中搜索“我的心动女邻居”，这就是书架上的书
# print(resp.text)


# 方式二：访问登录页面 -> 登录 -> 访问书架 -> 请求书架地址 -> 获取书架内容
# 此方式使用Session保持会话，使用ddddocr过掉验证码
import base64
import json

import requests
import ddddocr

# 创建会话，保存请求头信息到Session中
session = requests.Session()
session.headers = {
    "accept": "image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8",
    "accept-encoding": "gzip, deflate",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "connection": "keep-alive",
    "dnt": "1",
    "host": "www.woaige.net",
    "pragma": "no-cache",
    "referer": "http://www.woaige.net/book/1255314/",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
}

# 识别验证码
code_url = "http://www.woaige.net/code.php?0.8272758415126823"
code_resp = session.get(code_url)
# 查看Cookies中是否有c=……开头的值，这是校验验证码用的
print(session.cookies)
# 识别图片方式一：ddddocr
dd = ddddocr.DdddOcr(show_ad=False)
# 读取图片
result = dd.classification(code_resp.content)
print(result)

# 识别方式二：付费平台图鉴
# 下载识别码图片
# with open("code.jpg", "wb") as f:
#     f.write(code_resp.content)
#
#
# def base64_api(uname, pwd, img, typeid):
#     with open(img, 'rb') as f:
#         base64_data = base64.b64encode(f.read())
#         b64 = base64_data.decode()
#     data = {"username": uname, "password": pwd, "typeid": typeid, "image": b64}
#     result = json.loads(requests.post("http://api.ttshitu.com/predict", json=data).text)
#     if result['success']:
#         return result["data"]["result"]
#     else:
#         # 注意：返回 人工不足等 错误情况 请加逻辑处理防止脚本卡死 继续重新 识别
#         return result["message"]
#     return ""
#
#
# result = base64_api(uname='18512275123', pwd='Eric5123', img="code.jpg", typeid=1)
# print(result)

# 组织登录信息，发送登录请求
login_url = "http://www.woaige.net/login.php"
my_form_data = {
    "LoginForm[username]": "18512275123",
    "LoginForm[password]": "eric5123",
    "LoginForm[captcha]": result,
    "action": "login",
    "submit": "登  录"
}

login_resp = session.post(login_url, data=my_form_data)
print(login_resp.text)  # 看到首页内容，证明登录成功

# 继续请求书架信息
bookshelf_url = "http://www.woaige.net/bookcase.php"
bookshelf_resp = session.get(bookshelf_url)
print(bookshelf_resp.text)  # 搜索"我的心动女邻居"，可以看到内容
