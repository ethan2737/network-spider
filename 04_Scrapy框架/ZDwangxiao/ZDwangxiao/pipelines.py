# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html
# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import os
from lxml import etree
import scrapy
from scrapy.pipelines.images import ImagesPipeline


class ZdwangxiaoPipeline:
    def process_item(self, item, spider):
        file_name = item['file_name']
        file_path = item['file_path']
        question_info = item['question_info']
        # 1.文件夹：判断文件夹路径是否存在，不存在则创建
        if not os.path.exists(file_path):
            os.makedirs(file_path)

        # 2.文件的保存形式：markdown格式，支持HTML标签，可以正常显示文本及图片
        with open(file_path + "/" + file_name + ".md", "a", encoding="utf-8") as f:
            f.write(question_info)
        print(f"==== {file_name}写入完成！！！")
        return item


# 完成题目中图片的下载
# 更改图片的url，更换成本地路径
class ZdwangxiaoImagePipeline(ImagesPipeline):
    def get_media_requests(self, item, info):
        file_name = item['file_name']
        file_path = item['file_path']
        # 给请求对象，图片下载地址
        html = etree.HTML(item['question_info'])
        srcs = html.xpath("//img/@src")
        for src in srcs:
            yield scrapy.Request(
                url=src,
                meta={
                    "file_path": file_path,  # 文件夹
                    "file_name": file_name,  # 文件夹
                    "url": src,  # 文件名
                }
            )

    def file_path(self, request, response=None, info=None, *, item=None):
        # 返回保存路径
        file_path = request.meta['file_path']
        file_name = request.meta['file_name']
        url = request.meta['url']
        # 图片保存的文件夹
        img_path = file_path + "/" + file_name + "_img"
        # 文件名
        img_name = url.split("/")[-1]
        return img_path + "/" + img_name

    def item_completed(self, results, item, info):
        # result 里面放的就是图片下载的情况，列表中放的是元组
        # item中所有的图片下载完成后，需要更换成本地路径
        if results:
            for status, local in results:
                if status:  # 下载成功
                    url = local['url']
                    path = local['path']
                    # 计算本地存储路径（相对路径）
                    local_path = "./" + "/".join(path.split('/')[-2:])
                    # 把网络路径替换成本地路径
                    item['question_info'] = item['question_info'].replace(url, local_path)
        return item # 给后续管道传递内容，先下载图片，后保存文件
