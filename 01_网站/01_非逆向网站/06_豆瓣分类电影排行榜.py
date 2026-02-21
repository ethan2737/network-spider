"""
数据是异步加载的，get请求，参数通过params传递
数据是json格式
参数变化只有start，第一次请求是0，第二次请求是20，第三次请求是40，所以每次增加20

"""
import requests
import time

page = 0
for i in range(0, 3):
    url = "https://movie.douban.com/j/chart/top_list"
    my_headers = {
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "cookie": "bid=QTg39CWC5CE; _vwo_uuid_v2=D4514531A3D8ACB45EF79A51E2A07FF6E|b5894ebed45478ed89ebd99b262314f8; viewed=\"25779298_30175598\"; ll=\"108289\"; _pk_id.100001.4cf6=8d596157a6f57a30.1742277281.; __yadk_uid=BUulP63mVk7XrK7fGcqZUbr1qlA3aJZn; __utmz=30149280.1742282340.5.3.utmcsr=movie.douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/top250; _ga=GA1.1.2119681683.1740620248; _ga_RXNMP372GL=GS1.1.1742282400.1.1.1742282424.36.0.0; __utmz=223695111.1746567586.3.2.utmcsr=douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1747263835%2C%22https%3A%2F%2Fwww.douban.com%2F%22%5D; __utma=30149280.2119681683.1740620248.1746567583.1747263835.7; __utmc=30149280; __utma=223695111.385304335.1742277281.1746567586.1747263835.4; __utmc=223695111",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://movie.douban.com/typerank?type_name=%E7%88%B1%E6%83%85&type=13&interval_id=100:90&action=",
        "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest"
    }
    my_params = {
        "type": "13",
        "interval_id": "100:90",
        "action": "",
        "start": page,
        "limit":"",
    }

    resp = requests.get(url, params=my_params, headers=my_headers)
    data = resp.json()
    for film in data:
        rank = film["rank"]
        title = film["title"]
        actors = ",".join(film["actors"][:2])
        regions = film["regions"][0]
        release_date = film["release_date"]
        score = film["score"]
        print(f"电影名称：{title}, 排名：{rank}, 主演：{actors}, 地区：{regions}, 上映时间：{release_date}, 评分：{score}")

    page += 20
    print(f"第{i + 1}页拿完了，睡一会在说……")
    time.sleep(3)

