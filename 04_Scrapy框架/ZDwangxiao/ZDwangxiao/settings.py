# Scrapy settings for ZDwangxiao project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

BOT_NAME = "ZDwangxiao"

SPIDER_MODULES = ["ZDwangxiao.spiders"]
NEWSPIDER_MODULE = "ZDwangxiao.spiders"
LOG_LEVEL = "WARNING"


# Crawl responsibly by identifying yourself (and your website) on the user-agent
#USER_AGENT = "ZDwangxiao (+http://www.yourdomain.com)"

# Obey robots.txt rules
ROBOTSTXT_OBEY = False

# Configure maximum concurrent requests performed by Scrapy (default: 16)
#CONCURRENT_REQUESTS = 32

# Configure a delay for requests for the same website (default: 0)
# See https://docs.scrapy.org/en/latest/topics/settings.html#download-delay
# See also autothrottle settings and docs
DOWNLOAD_DELAY = 2
# The download delay setting will honor only one of:
#CONCURRENT_REQUESTS_PER_DOMAIN = 16
#CONCURRENT_REQUESTS_PER_IP = 16

# Disable cookies (enabled by default)
COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
#TELNETCONSOLE_ENABLED = False

# Override the default request headers:
DEFAULT_REQUEST_HEADERS = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "connection": "keep-alive",
    "cookie": "pc_837607048_exam=fangchan; acw_tc=dcb5a79a17478618215103200e027af3472013892432778ff877904e60; acw_sc__v3=682e41d778dc634a9186110a017c533a260a5b0e; tfstk=gVUEnpbs8wQe4SkKxPgy0EiMTF3Ky4WbxzMSZ7VoOvD3dvZwE8w_dLZCv8raERMHy6HIZ5w7ZkGS-8_rES3n2kMSdYuzw-51hZ_b9W3--t6fll8PDigntYYot_miGjfst-vmi40-rt66fUmdu4enq6YTK5fZNbGot8DnS1lSg4YnqexMIAHiremoZdxigjAnZD2us1l-IY0or80G_bhceWVk7jihNNjMbMArqDk0tA846Pl3vHFEQa_87loEnUkwrU4ZT7kbsYYVVxqxdmM7INTEz5czdAwcoFui0oFSaJ7e-2ZgXy3Q5tJn02HimumNtwVZ8voqscAJA2rupzoLYQCYs22TDxnhXOhaRrirHcJGK5NZKmrzdOLodoPgQma6CEg8Bu2oaRvF4dp-s6Y7ykJk4Dct_x1N_SOCvntIOutX23nikfkfOXtJ2Dct_x1N_3K-jjhZh6GC.; autoLogin=true; userInfo=%7B%22userName%22%3A%22pc_837607048%22%2C%22token%22%3A%2297881cc4-cab2-41c3-bcbd-471c34fd2f6c%22%2C%22headImg%22%3Anull%2C%22nickName%22%3A%22185****5123%22%2C%22sign%22%3A%22fangchan%22%2C%22isBindingMobile%22%3A%221%22%2C%22isSubPa%22%3A%220%22%2C%22userNameCookies%22%3A%222Esav3P3jwQfwyxGW%2B19Mw%3D%3D%22%2C%22passwordCookies%22%3A%227WhgcD5Mry2hXbl9fCMzaQ%3D%3D%22%7D; token=97881cc4-cab2-41c3-bcbd-471c34fd2f6c; UserCookieName=pc_837607048; OldUsername2=2Esav3P3jwQfwyxGW%2B19Mw%3D%3D; OldUsername=2Esav3P3jwQfwyxGW%2B19Mw%3D%3D; OldPassword=7WhgcD5Mry2hXbl9fCMzaQ%3D%3D; UserCookieName_=pc_837607048; OldUsername2_=2Esav3P3jwQfwyxGW%2B19Mw%3D%3D; OldUsername_=2Esav3P3jwQfwyxGW%2B19Mw%3D%3D; OldPassword_=7WhgcD5Mry2hXbl9fCMzaQ%3D%3D",
    #"host": "ks.wangxiao.cn",  # 图片下载检测这个内容，需要把它去掉
    "pragma": "no-cache",
    "referer": "https://ks.wangxiao.cn/TestPaper/examdetail?iid=44972",
    "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "same-origin",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
}

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
#SPIDER_MIDDLEWARES = {
#    "ZDwangxiao.middlewares.ZdwangxiaoSpiderMiddleware": 543,
#}

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#DOWNLOADER_MIDDLEWARES = {
#    "ZDwangxiao.middlewares.ZdwangxiaoDownloaderMiddleware": 543,
#}

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
#EXTENSIONS = {
#    "scrapy.extensions.telnet.TelnetConsole": None,
#}

# Configure item pipelines
# See https://docs.scrapy.org/en/latest/topics/item-pipeline.html
ITEM_PIPELINES = {
   "ZDwangxiao.pipelines.ZdwangxiaoPipeline": 300,
   "ZDwangxiao.pipelines.ZdwangxiaoImagePipeline": 299,
}

# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
#AUTOTHROTTLE_ENABLED = True
# The initial download delay
#AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
#AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
#AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
#AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
#HTTPCACHE_ENABLED = True
#HTTPCACHE_EXPIRATION_SECS = 0
#HTTPCACHE_DIR = "httpcache"
#HTTPCACHE_IGNORE_HTTP_CODES = []
#HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Set settings whose default value is deprecated to a future-proof value
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"
MEDIA_ALLOW_REDIRECTS = True
IMAGES_STORE = "./"
