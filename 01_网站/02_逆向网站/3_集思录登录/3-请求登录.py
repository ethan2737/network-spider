import requests
import execjs
import ddddocr

# 识别验证码
get_code_url = "https://www.jisilu.cn/account/captcha/5026"
code_resp = requests.get(get_code_url)
with open("code.jpg", mode="wb") as f:
    f.write(code_resp.content)

ocr = ddddocr.DdddOcr(show_ad=False)
image = open("code.jpg", mode="rb").read()
code_result = ocr.classification(image)


# 登录接口
url = "https://www.jisilu.cn/webapi/account/login_process/"
user_name = "123456"
password = "123456"

# 调用加密逻辑
with open("2-加密逻辑.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())
cipher_user_name = js.call("jslencode", user_name)
cipher_password = js.call("jslencode", password)

# 请求头
my_headers = {
    "accept": "application/json, text/javascript, */*; q=0.01",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-length": "145",
    "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
    "cookie": "kbzw__Session=2btq4k7dmu6r9ojsa1dq769690; Hm_lvt_164fe01b1433a19b507595a43bf58262=1751841662; HMACCOUNT=B1F4B9307CE67C03; kbz_newcookie=1; Hm_lpvt_164fe01b1433a19b507595a43bf58262=1751841680",
    "origin": "https://www.jisilu.cn",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.jisilu.cn/account/login/",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
    "x-requested-with": "XMLHttpRequest"
}

# 请求参数
data = {
    "return_url": "https://www.jisilu.cn/",
    "user_name": cipher_user_name,
    "password": cipher_password,
    "auto_login": "1",
    "aes": "1",
    "code_verify":code_result
}

resp = requests.post(url, headers=my_headers, data=data)
print(resp.text)
