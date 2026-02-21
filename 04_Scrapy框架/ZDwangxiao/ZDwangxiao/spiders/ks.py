import json

import scrapy


class KsSpider(scrapy.Spider):
    name = "ks"
    allowed_domains = ["wangxiao.cn"]
    start_urls = ["https://ks.wangxiao.cn/"]

    def parse(self, resp, **kwargs):
        li_list = resp.xpath("//ul[@class='first-title']/li[5]")
        for li in li_list:
            # 获取一级标题
            first_title = li.xpath("./p/span/text()").extract_first()
            # 获取二级标题以及链接地址
            a_list = li.xpath("./div[@class='send-title']/a")
            for a in a_list:
                # 只要跟中医相关的内容
                if a.xpath("./text()").extract_first() == "中医助理":
                    second_title = a.xpath("./text()").extract_first()
                    href = a.xpath("./@href").extract_first()
                    # 从二级标题进入详情页面，直接是模拟考试，只需要把TestPager替换成exampoint就是考点练习
                    href = href.replace("TestPaper", "exampoint")
                    href = resp.urljoin(href)
                    print(first_title, second_title, href)
                    yield scrapy.Request(
                        url=href,
                        callback=self.parse_subject,
                        meta={  # 通过meta向后传递文件夹名称
                            "first_title": first_title,
                            "second_title": second_title,
                        }
                    )
        print("==== 一级分类解析完成")

    def parse_subject(self, resp):  # 解析科目
        # 拿到通过meta传递的内容
        first_title = resp.meta.get("first_title")
        second_title = resp.meta.get("second_title")
        a_list = resp.xpath("//div[@class='filter-content']/div[@class='filter-item']/a")
        for a in a_list:
            subject_title = a.xpath("./text()").extract_first()
            subject_href = a.xpath("./@href").extract_first()
            subject_href = resp.urljoin(subject_href)
            # print(subject_title, subject_href)
            yield scrapy.Request(
                url=subject_href,
                callback=self.parse_exam_point,
                meta={
                    "first_title": first_title,
                    "second_title": second_title,
                    "subject_title": subject_title,
                }
            )
        print("==== 科目解析完成")

    def parse_exam_point(self, resp):  # 解析考点
        # 到此拿到3层文件夹
        first_title = resp.meta.get("first_title")
        second_title = resp.meta.get("second_title")
        subject_title = resp.meta.get("subject_title")
        # print(first_title, second_title, subject_title)
        # 先取chapter-item
        chapter_item = resp.xpath("//ul[@class='chapter-item']")
        for chapter in chapter_item:
            # section-point-item 是最后一个层级,找出一堆内容
            section_point_items = chapter.xpath(".//ul[@class='section-point-item']")
            # 判断层级结构
            if section_point_items:  # 如果有结构
                for section_point_item in section_point_items:
                    # 轴：ancestor 寻找当前节点的祖先标签，:: 在做进一步筛选，查找是从内到外，显示排列是从外到内
                    ancestors = section_point_item.xpath(
                        "./ancestor::ul[@class='section-item' or @class='chapter-item']")
                    # 前三个路径
                    path_list = [first_title, second_title, subject_title]
                    for anc in ancestors:
                        test_title = anc.xpath("./li[1]//text()").extract()
                        test_title = "".join(test_title).strip()
                        path_list.append(test_title)
                        print(test_title)
                    # 获取文件夹的名称
                    section_point_item_name = section_point_item.xpath("./li[1]//text()").extract()
                    section_point_item_name = "".join(section_point_item_name).strip()
                    # 文件夹的路径,经过斜杠的处理
                    arr = [resolve_xiegang(p) for p in path_list]
                    path = "/".join(arr)
                    section_point_item_name = resolve_xiegang(section_point_item_name)
                    # print(path, section_point_item_name)

                    # 点击【开始做题】按钮，发送请求，获取题目
                    question_url = "https://ks.wangxiao.cn/practice/listQuestions"
                    subsign = section_point_item.xpath("./li[3]/span/@data_subsign").extract_first()
                    sign = section_point_item.xpath("./li[3]/span/@data_sign").extract_first()
                    payload_data = {
                        "practiceType": "2",
                        "examPointType": "",
                        "questionType": "",
                        "top": "100",  # 由于页面上只有30 50 100 直接选最大就完了
                        "sign": sign,
                        "subsign": subsign,
                    }
                    yield scrapy.Request(
                        url=question_url,
                        method="post",
                        # python生成的json有空个，需要处理，separators后面的内容是在源码中复制的，点击dumps查看
                        body=json.dumps(payload_data, separators=(',', ':')),
                        headers={
                            "content-type": "application/json; charset=UTF-8",
                        },
                        callback=self.parse_question,
                        meta={
                            "file_path": path,
                            "file_name": section_point_item_name,
                        }
                    )
                print("==== 考点解析完成")
            else:  # 如果没有层级结构，就直接处理题目即可
                path_list = [first_title, second_title, subject_title]
                arr = [resolve_xiegang(p) for p in path_list]
                path = "/".join(arr)
                section_point_item_name = chapter.xpath("./li[1]//text()").extract()
                section_point_item_name = "".join(section_point_item_name).strip()
                section_point_item_name = resolve_xiegang(section_point_item_name)
                question_url = "https://ks.wangxiao.cn/practice/listQuestions"
                subsign = chapter.xpath("./li[3]/span/@data_subsign").extract_first()
                sign = chapter.xpath("./li[3]/span/@data_sign").extract_first()
                payload_data = {
                    "practiceType": "2",
                    "examPointType": "",
                    "questionType": "",
                    "top": "100",  # 由于页面上只有30 50 100 直接选最大就完了
                    "sign": sign,
                    "subsign": subsign,
                }
                yield scrapy.Request(
                    url=question_url,
                    method="POST",  # post请求 不能用FormRequest
                    # 1. python生成的json有空格, 需要处理
                    body=json.dumps(payload_data, separators=(',', ':')),
                    # 2. 你发送的这个东西是挂载在请求体上的.
                    # 服务器需要知道你传递的是什么格式的数据. 才能正确的解析
                    headers={
                        "content-type": "application/json; charset=UTF-8"
                    },
                    meta={
                        "file_path": path,
                        "file_name": section_point_item_name,
                    },
                    callback=self.parse_question
                )
                print("==== 考点解析完成")

    def parse_question(self, resp): # 解析问题
        file_name = resp.meta.get("file_name")
        file_path = resp.meta.get("file_path")
        # print(file_path, file_name)
        dic = resp.json()
        data = dic.get("Data") # 这个Data是个列表
        if not data:  # 如果data不存在，重试
            retry = resp.request.copy()
            retry.dont_filter = True
            count = retry.meta.get("count", 1)
            if count > 5:
                return  # 表示终止
            retry.meta["count"] = count + 1
            print(f"重试了{count}次，终止请求")
            yield retry  # 返回重试请求
            return  # 阻止后续代码执行

        for item in data: # 一个item就是一个提题型
            materials = item['materials']
            paper_rule = item['paperRule']
            questions = item['questions']
            # 处理题型
            question_info = paper_rule['content'] + "\n"
            if materials: # 如果是材料题
                for mater in materials: # 每一个材料题
                    # 材料本身
                    material = mater['material']
                    material_title = material['title']
                    material_content = material['content']
                    question_info += material_title +"\n"+ material_content + "\n"
                    # 材料对应的题目
                    question_info = question_handle(question_info, mater['questions'])
            else: # 如果是正常题，
                # 处理题目入库， 写入 question_info
                question_info = question_handle(question_info, questions)
            print("=== 题型组装完毕，发送pipeline保存！！")
            yield {
                "file_name":file_name,
                "file_path":file_path,
                "question_info":question_info, # 返回题型字符串
            }


def question_handle(question_info, questions):
    # 正常题
    for i in range(len(questions)):
        q = questions[i] # 使用索引做编号
        q_content = q["content"]
        q_options = q.get("options")
        if not q_options:
            q_options = []
        q_text_analysis = q["textAnalysis"]
        # 记录题目
        question_info += str(i + 1) +"."+ q_content + "\n"
        # 选项
        right_options_list = []
        for opt in q_options:
            opt_name = opt["name"] # 选项
            opt_content = opt["content"] # 选项内容
            opt_is_right = opt["isRight"] # 正确答案
            if opt_is_right:
                right_options_list.append(opt_name)
            # 记录选项
            question_info += opt_name +"."+ opt_content + "\n"
        # 答案
        question_info += "正确答案：[" + "".join(right_options_list) + "] \n"
        # 解析
        question_info += "答案解析：" + q_text_analysis + "\n"
    return question_info


# 处理路径中可能出现的斜杠问题
def resolve_xiegang(s):
    return s.replace("/", "").replace("\\", "").replace(" ", "").replace("\n", "").replace("\t", "").replace("\r", "")
