"""
1、先加载页面，获取cookie
2、向getImageCaptcha发送请求，获取验证码
3、识别并显示验证码；
4、用户填写用户名、验证码、密码，点击登录；
5、向getTime发请求，获取服务器时间
6、服务器返回时间
7、密码和服务器时间拼接并加密后，向passwordLogin发送请求
8、服务器返回登录状态是成功还是失败

"""
import json
import requests
import base64
import ddddocr
import execjs


def get_cookie_id(session):
    """
    获取cookie中的sessionid
    :param session:
    :return: sessionid
    """
    login_page_url = "https://user.wangxiao.cn/login?url=https%3A%2F%2Fks.wangxiao.cn%2F"
    resp = session.get(login_page_url)
    # print(resp.cookies)
    return resp.cookies


def get_verify_code(session):
    """
    获取验证码
    :param session: 保持会话，使用SessionId
    :return: 验证码
    """
    verify_code_url = "https://user.wangxiao.cn/apis//common/getImageCaptcha"
    verify_code_resp = session.post(verify_code_url,
                                    data={"content-type": "application/json;charset=UTF-8"})  # 这里注意请求头有反爬
    code_dic = verify_code_resp.json()
    data = code_dic['data'].split(",")[-1]
    verify_code = base64.b64decode(data)
    return verify_code


def discern_verify_code(code):
    """
    识别验证码
    :param code:
    :return: 验证码内容
    """
    ocr = ddddocr.DdddOcr(show_ad=False)
    verify_code_ret = ocr.classification(code)
    # print(verify_code_ret)
    return verify_code_ret


def get_server_time(session):
    """
    获取服务器时间
    :param session: sessionid
    :return:
    """
    get_time_url = "https://user.wangxiao.cn/apis//common/getTime"
    get_time_resp = session.post(get_time_url, data={"content-type": "application/json;charset=UTF-8"})
    server_time = get_time_resp.json()["data"]
    # print(server_time)
    return server_time


def call_js_code():
    """调用js代码完成加密"""
    f = open("2-加密逻辑.js", mode="r", encoding="utf-8")
    js_code = f.read()
    f.close()
    js = execjs.compile(js_code)
    return js


def login_requests(session, js, time, code):
    # 组织参数：密码和时间拼接后加密
    password = "eric5123"
    password_cipher = js.call("encryptFn", password + str(time))
    payload_data = {
        "imageCaptchaCode": code,
        "password": password_cipher,
        "userName": "18512275123"
    }
    payload_data = json.dumps(payload_data, separators=(',', ':'))
    login_url = "https://user.wangxiao.cn/apis//login/passwordLogin"
    login_resp = session.post(login_url, data=payload_data, headers={"content-type": "application/json;charset=UTF-8"})
    # print(login_resp.text)

    # 重新计算Cookie值
    login_data = login_resp.json()['data'] # 在返回值中取得data信息，对它做一些列处理
    session.cookies['userInfo'] = json.dumps(login_data, separators=(',', ':'))
    session.cookies['token'] = login_data['token']
    session.cookies['UserCookieName'] = login_data['userName']
    session.cookies['OldUsername2'] = login_data['userNameCookies']
    session.cookies['OldUsername'] = login_data['userNameCookies']
    session.cookies['OldPassword'] = login_data['passwordCookies']
    session.cookies['UserCookieName_'] = login_data['userName']
    session.cookies['OldUsername2_'] = login_data['userNameCookies']
    session.cookies['OldUsername_'] = login_data['userNameCookies']
    session.cookies['OldPassword_'] = login_data['passwordCookies']
    session.cookies[login_data['userName'] + '_exam'] = login_data['sign']


def get_data_request(session):
    # 尝试获取数据，能拿到数据，才能说整体流程跑通了，直接拿考试练习的习题
    list_questions_url = "https://ks.wangxiao.cn/practice/listQuestions"
    payload_data = '{"practiceType":"2","sign":"zyzlys","subsign":"fbc67704e96c149eff14","examPointType":"","questionType":"","top":"100"}'
    my_headers = {
        "content-type": "application/json; charset=UTF-8",
        "host": "ks.wangxiao.cn",  # 注意请求头中检测了这个，一开始的是user.wangxiao.cn，到这里是ks.wangxiao.cn
    }
    list_questions_resp = session.post(list_questions_url, data=payload_data, headers=my_headers)
    # 解析数据
    title = list_questions_resp.json()['title']
    print(title)
    datas = list_questions_resp.json()['Data'][0]['questions']
    for data in datas:
        content = data['content']
        print(content)



def main():
    # 创建Session
    session = requests.session()
    # 获取cookie中的sessionid
    get_cookie_id(session)
    # 获取验证码
    verify_code = get_verify_code(session)
    # 识别验证码
    verify_code_ret = discern_verify_code(verify_code)
    # 获取服务器时间
    server_time = get_server_time(session)
    # 调用js代码
    js = call_js_code()
    # 发送请求，进行登录
    login_requests(session, js, server_time, verify_code_ret)
    # 获取数据
    get_data_request(session)


if __name__ == '__main__':
    main()
