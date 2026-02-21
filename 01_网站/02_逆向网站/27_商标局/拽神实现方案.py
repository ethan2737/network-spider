import time

from DrissionPage import Chromium
from urllib.parse import urlencode
from lxml import etree

# 链接浏览器,获取标签页
browser = Chromium()
tab = browser.latest_tab
# 在标签页中打开网站
tab.get("http://epub.cnipa.gov.cn")
tab.ele("x://ul[@class='uli']/li[1]/a").click()


def get_page_data(page, lastAn):
    # 获取__RequestVerificationToken值，这个之是在页面中返回的
    token = tab.ele("x://*[@name='__RequestVerificationToken']").attr("value")

    # 准备参数
    form_data = {
        "searchCatalogInfo.Pubtype": "1",
        "searchCatalogInfo.Ggr_Begin": "20250606",
        "searchCatalogInfo.Ggr_End": "",
        "searchCatalogInfo.Pd_End": "",
        "searchCatalogInfo.Pn": "",
        "searchCatalogInfo.Ad_End": "",
        "searchCatalogInfo.E72": "",
        "searchCatalogInfo.E51": "",
        "searchCatalogInfo.Abs": "",
        "searchCatalogInfo.E74": "",
        "searchCatalogInfo.E66": "",
        "searchCatalogInfo.E83": "",
        "searchCatalogInfo.E86": "",
        "pageModel.pageNum": page,
        "pageModel.pageSize": "3",
        "sortFiled": "ggr_desc",
        "searchAfter": f"20250606;{lastAn}",
        "showModel": "1",
        "isOr": "False",
        "__RequestVerificationToken": token
    }
    # 将参数进行urlencode
    form_data = urlencode(form_data)
    print("参数准备完毕")

    # 要执行的js代码
    js_code = f"""
        ethan_xhr = new XMLHttpRequest();
        ethan_xhr.open("post", "http://epub.cnipa.gov.cn/Dxb/PageQuery")
        ethan_xhr.setRequestHeader("content-type","application/x-www-form-urlencoded; charset=UTF-8")
        ethan_xhr.send("{form_data}");
    """
    # 启动监听
    tab.listen.start("/Dxb/PageQuery")
    print("启动监听")
    tab.run_js(js_code)
    print("执行js代码")
    for item in tab.listen.steps(1):
        print(item.response.body)
        tree = etree.HTML(item.response.body)
        lastAn = tree.xpath("//*[@id='lastAn']/@value")[0]
        contents = tree.xpath("//div[@class='overview-default']/div")
        for content in contents:
            text = content.xpath("./h1/text()")[0]
            text = text.strip()
            info = content.xpath("./div[6]/dl/dd/p/text()")[0]
            print(text, info)

    tab.listen.stop()
    return lastAn


lastAn = ""
for i in range(1, 3):
    lastAn = get_page_data(i, lastAn)
