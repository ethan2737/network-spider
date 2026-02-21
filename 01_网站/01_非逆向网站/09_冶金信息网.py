"""
网址: http://www.metalinfo.cn/mi.html
目标数据:
    标题, 内容, 发布时间, 来源

这个网站的特点：
1. 数据不在页面源代码中，是通过异步请求加载的
2. 详情页的数据也是不在页面源代码中，也是通过异步请求加载的
3. 详情页的url由两部分组成，一个是 rid 第一次访问数据返回的，另外一个是 tid 首页页面源代码中存在，拼接而成
4. 详情页的url实际作用是避免防盗链触发反爬
"""


import requests

page = int(input("输入页码："))
for i in range(1, page):
    url = "http://www.metalinfo.cn/json/search/list"
    tid = "4de50205386c41af94409fdf8d2e1118"
    my_headers = {
        "accept": "application/json, text/javascript, */*; q=0.01",
        "accept-encoding": "gzip, deflate",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "content-length": "86",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "cookie": "JSESSIONID=6A16B1F20D696F1BD96E58043E26D827; Hm_lvt_204973c50a7ce5a180c8edd164761976=1747297345; HMACCOUNT=2CF2C0AD6BFE051D; Hm_lpvt_204973c50a7ce5a180c8edd164761976=1747297471",
        "host": "www.metalinfo.cn",
        "origin": "http://www.metalinfo.cn",
        "pragma": "no-cache",
        "referer": "http://www.metalinfo.cn/mi.html",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest"
    }
    my_data = {
        "pageSize": "20",
        "current": i,
        "resourceType": "r_news",
        "facetFilter": "{}",
        "order": "desc",
        "sort": "sort_time"
    }
    first_resp = requests.post(url, data=my_data, headers=my_headers)
    dic = first_resp.json()
    for i in dic["result"]["records"]:
        title = i["title"]
        real_time = i["real_time"]
        source = i["source"]
        rid = i["rid"]
        # print(title, real_time, source, rid)
        # 这里准备的详情页url是为了解决请求子页面内容时，防盗链检测
        detail_page_url = f"http://www.metalinfo.cn/news/{rid}.html?rtype=r_news&columnId={tid}"
        # 详情页的数据不是在页面源代码中的，而是通过Ajax加载的
        # http://www.metalinfo.cn/json/resource/detail
        detail_url = "http://www.metalinfo.cn/json/resource/detail"
        my_params = {
            "rid": rid,
            "rtype": "r_news",
            "columnId": tid
        }
        detail_headers = {
            "accept": "application/json, text/javascript, */*; q=0.01",
            "accept-encoding": "gzip, deflate",
            "accept-language": "zh-CN,zh;q=0.9",
            "cache-control": "no-cache",
            "connection": "keep-alive",
            "cookie": "JSESSIONID=6A16B1F20D696F1BD96E58043E26D827; Hm_lvt_204973c50a7ce5a180c8edd164761976=1747297345; HMACCOUNT=2CF2C0AD6BFE051D; Hm_lpvt_204973c50a7ce5a180c8edd164761976=1747298575",
            "host": "www.metalinfo.cn",
            "pragma": "no-cache",
            "referer": detail_page_url,
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
            "x-requested-with": "XMLHttpRequest"
        }

        resp = requests.get(detail_url, params=my_params, headers=detail_headers)
        content_dic = resp.json()
        doc_content = content_dic["result"]["records"][0]["doc_content"]
        print(title, real_time + "\n" + doc_content + "\n")

