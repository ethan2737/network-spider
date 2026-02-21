"""
该网站为瑞数6加密

"""

from DrissionPage import Chromium
from lxml import etree
import json
from urllib.parse import quote

browser = Chromium()
tab = browser.latest_tab
tab.get("https://qikan.cqvip.com/Qikan/Search/Advance?from=index")
tab.ele(".layui-btn adv-search behavior-advancesearch").click()


def get_page_data(i):
    # 准备参数
    page = i
    form_data = {
        "ObjectType": 1,
        "SearchKeyList": [],
        "SearchExpression": "",
        "BeginYear": "",
        "EndYear": "",
        "JournalRange": "",
        "DomainRange": "",
        "PageSize": "10",
        "PageNum": page,
        "Sort": "0",
        "ClusterFilter": "",
        "SType": "",
        "StrIds": "",
        "UpdateTimeType": "",
        "ClusterUseType": "Article",
        "IsNoteHistory": 1,
        "AdvShowTitle": "空检索",
        "ObjectId": "",
        "ObjectSearchType": "0",
        "ChineseEnglishExtend": "0",
        "SynonymExtend": "0",
        "ShowTotalCount": "0",
        "AdvTabGuid": "14e63857-833b-5ea2-209d-24ba4c0e7305"
    }
    form_data = json.dumps(form_data, separators=(',', ':'))
    form_data_str = quote(form_data)  # 将json字符串进行URLencode

    # 发送Ajax请求
    js_code = f"""
        ethan_xhr = new XMLHttpRequest();
        ethan_xhr.open("post", "https://qikan.cqvip.com/Search/SearchList")
        // 这里需要注意，请求头中的内容需要自己添加
        ethan_xhr.setRequestHeader("content-type","application/x-www-form-urlencoded; charset=UTF-8")
        ethan_xhr.send("searchParamModel={form_data_str}");
    
    """

    # 设置监听,过滤掉其他的请求
    tab.listen.start("Search/SearchList")
    # 运行js代码
    tab.run_js(js_code)
    # 等待数据
    for item in tab.listen.steps(1):  # 这里只有一个响应数据，是因为只发送一次请求
        resp_text = item.response.body  # 响应内容是HTML，所以是文本
        # 解析内容即可
        tree = etree.HTML(resp_text)
        dls = tree.xpath("//div[@id='detail']/dl")
        for dl in dls:
            title = dl.xpath("./dt/a/text()")[0]
            print(title)

    # 拿完数据后，结束监听
    tab.listen.stop()


for i in range(1, 5):
    get_page_data(i)
