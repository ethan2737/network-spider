import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning
# 禁用SSL警告
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

headers = {
    "Host": "app.xkb.com.cn",
    "User-Agent": "okhttp/4.9.1"
}
url = "https://app.xkb.com.cn/%2Ffundapis%2Fstatic%2Fres%2F9%2Fd%2F4%2Fdoc430097_plain.json"
response = requests.get(url, headers=headers, verify=False)

title = response.json()['docTitle']
content = response.json()['content']
contentPic = response.json()['contentPic'][0]

print(title)
print(content)
print(contentPic)