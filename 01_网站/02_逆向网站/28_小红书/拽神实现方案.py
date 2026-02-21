from DrissionPage import Chromium

browser = Chromium()
tab = browser.latest_tab
tab.get("https://www.xiaohongshu.com/explore")

# 借助js完成乡下滚动
js_code = """
    for (let i=0; i<999; i++) clearInterval(i);
    setInterval(function fn(){
        window.scrollBy(0, 2000);
    }, 3000);
"""

# 执行js代码，相当于在console中运行代码
tab.run_js(js_code)

# 监听数据包，获取数据
tab.listen.start("api/sns/web/v1/homefeed")
# 当有这个请求出现的时候，拿到数据
for item in tab.listen.steps():
    # 程序会阻塞在这里，直到数据出现
    print(item.response.body)
    # 这里已经拿到了数据，字典解析就可以了


