from DrissionPage import Chromium

browser = Chromium()
tab = browser.latest_tab
tab.get("https://www.zhipin.com/?ka=header-home-logo")
tab.ele('.ipt-search').input('售前工程师')
tab.ele('.btn btn-search').click()
# 获取全部职位职位信息
jobs = tab.ele('.rec-job-list').eles('.job-card-box')
for job in jobs:
    job.ele('.job-name').click()
    # 提取职位名称、薪资、岗位介绍
    name = tab.ele('.job-detail-info').ele(".job-name").text
    title = tab.ele('x://div[@class="job-detail-body"]/h3').text
    title_desc = tab.ele('x://div[@class="job-detail-body"]/p').text
    title_desc = title_desc.replace("kanzhun","").replace("boss","").replace("来自BOSS直聘","")
    print(name + "\n" + title_desc)
    print()




