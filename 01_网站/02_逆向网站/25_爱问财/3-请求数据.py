import json
import requests
import execjs

url = "http://iwencai.com/customized/chart/get-robot-data"
payload = {"source":"Ths_iwencai_Xuangu","version":"2.0","query_area":"","block_list":"","add_info":"{\"urp\":{\"scene\":1,\"company\":1,\"business\":1},\"contentType\":\"json\",\"searchInfo\":true}","question":"2024-12-16股票","perpage":50,"page":1,"secondary_intent":"stock","log_info":"{\"input_type\":\"typewrite\"}","rsh":"Ths_iwencai_Xuangu_ba2yc0dj7ov6xexzioqlxti9uvslxjqz"}
my_headers = {
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "connection": "keep-alive",
    "content-length": "373",
    "content-type": "application/json",
    "cookie": "cid=e43821506aec2ae340978e3918c4d4d41750040463; u_ukey=A10702B8689642C6BE607730E11E6E4A; u_uver=1.0.0; u_dpass=zfD8jjwyIlkgKdP2PokdBLOV3o%2FXAg0qad8%2BkMhLY1z9zWbGVS322eF8vgAR2Y5cHi80LrSsTFH9a%2B6rtRvqGg%3D%3D; u_did=4BE9429CDE1B4302A90D73B161860908; u_ttype=WEB; other_uid=Ths_iwencai_Xuangu_ba2yc0dj7ov6xexzioqlxti9uvslxjqz; ta_random_userid=rx9hglh9a5",
    "host": "iwencai.com",
    "origin": "http://iwencai.com",
    "pragma": "no-cache",
    "referer": "http://iwencai.com/unifiedwap/result?w=2024-12-16%E8%82%A1%E7%A5%A8&querytype=stock&addSign=1750107076817",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
}

with open("2-爱问财源码.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())

# 切割字符串，取出hexin-v的值
hexin_v = js.call("get_cookie").split(";")[0].split("=")[1]
# print(hexin_v)

# 将hexin-v的值放入请求头和cookie中
my_headers['hexin-v'] = hexin_v
my_headers['cookie'] += "v=" + hexin_v

resp = requests.post(url, data=json.dumps(payload,separators=(',', ':')), headers=my_headers)
print(resp.json())

# 此网站到此位置，仅仅是练习补环境，数据是有问题
# 这个网站会检测服务器返回的时间，并且第二页又增加了很多检测的内容




