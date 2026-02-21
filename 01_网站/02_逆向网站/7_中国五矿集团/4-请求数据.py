import requests
import execjs


def get_public_key(session):
    """
    获取公钥
    :param session:
    :return: 返回公钥
    """
    public_key_url = "https://ec.minmetals.com.cn/open/homepage/public"
    public_resp = session.post(public_key_url)
    public_key = public_resp.text
    return public_key


def encrypt_param(args, key):
    """
    调用JavaScript代码加密参数
    :param args: 待加密的参数
    :param key: 公钥
    :return: 返回加密后的参数
    """
    with open("3-完整加密逻辑.js", mode="r", encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)
    cipher_param = js.call("fn", args, key)
    return cipher_param


def get_data(session, args):
    """
    请求目标数据
    :param session:
    :param args: 加密后的参数
    :return:
    """
    data_page_url = "https://ec.minmetals.com.cn/open/homepage/zbs/by-lx-page"
    data_resp = session.post(data_page_url, data=args)
    data = data_resp.json()['list']
    for content in data:
        mc = content['mc']
        rq = content['rq']
        dwmc = content['dwmc']
        print(mc, rq, dwmc)
        print()


def main():
    session = requests.session()
    session.headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        # 这个网站的请求头有个反爬，检测content-length,默认给的是0
        # 但是我们给了参数，不可能是0
        # 所以 content-length要干掉，并且给上 content-type
        "content-type": "application/json",
        "cookie": "SUNWAY-ESCM-COOKIE=a28424be-233d-4861-85ff-771bb18ec684; __jsluid_s=9db51e762e40e41a1bb0e7d861a42dc2; JSESSIONID=6E848656F6FAB964D09CA566D547DB16",
        "host": "ec.minmetals.com.cn",
        "origin": "https://ec.minmetals.com.cn",
        "pragma": "no-cache",
        "referer": "https://ec.minmetals.com.cn/open/home/purchase-info?tabIndex=0",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }
    # 获取公钥
    public_key = get_public_key(session)
    # 准备参数
    param = {
        "businessClassfication": "",
        "dwmc": "",
        "inviteMethod": "",
        "lx": "ZBGG",
        "mc": "",
        "pageIndex": "3"
    }
    # 参数加密
    cipher_param = encrypt_param(param, public_key)
    # 获取数据
    get_data(session, cipher_param)


if __name__ == '__main__':
    main()
