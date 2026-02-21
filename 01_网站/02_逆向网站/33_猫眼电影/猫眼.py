import requests
import json

class MaoYan():
    def __init__(self):

        self.headers = {
            "accept": "*/*",
            "accept-language": "zh-CN,zh;q=0.9",
            "cache-control": "no-cache",
            "content-type": "text/plain;charset=UTF-8",
            "origin": "https://piaofang.maoyan.com",
            "pragma": "no-cache",
            "priority": "u=1, i",
            "referer": "https://piaofang.maoyan.com/",
            "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\"",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "cross-site",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
        }
        self.url = "https://catfront.dianping.com/batch"
        self.params = {
            "v": "1",
            "sdk": "1.10.0",
            "pageId": "owl-421c03e6-aad2-a954-e698-29f0-1751341264467",
            "X-FOR-WITH": "PPI4T1FYotsLHMIjF5myhYcwIHW0SJgDby9OKIl4xe4nmLf1dkQ0bksYQXFVNfQfyb8CvSoselZoHJeTH8xIrrGeD0/QBq/Jg7yeSGEdVFqQPOVWclItrZgaW25tfrWxpaeLrl8fp45t0lJ8G0XhLsiuNe7OqsMFLz8batGp5mox8+jdOTAcArAEmjXyaICSO/IEZ4b6PJB+vBb7PfeoAw=="
        }
        self.data = {
            "region": "",
            "operator": "",
            "network": "4g",
            "container": "",
            "os": "",
            "unionId": "197c41200a5c8-04b0fab50af458-26011151-1fa400-197c41200a527",
            "infos": [
                {
                    "resourceUrl": "https://piaofang.maoyan.com/dashboard/getTVData?startTime=00%3A00&endTime=24%3A00&uuid=197c41200a5c8-04b0fab50af458-26011151-1fa400-197c41200a527&timeStamp=1751341402618&User-Agent=TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEzOC4wLjAuMCBTYWZhcmkvNTM3LjM2&index=513&channelId=40009&sVersion=2&signKey=47e64f2fdd8b82f9ea1e029a6e7acc7a&WuKongReady=h5",
                    "connectType": "https",
                    "type": "ajax",
                    "timestamp": "1751341404271",
                    "requestbyte": "0",
                    "responsebyte": "19530",
                    "responsetime": "168",
                    "project": "com.sankuai.movie.bigdata.npf",
                    "pageUrl": "https://piaofang.maoyan.com/dashboard/tv-viewing",
                    "realUrl": "https://piaofang.maoyan.com/dashboard/tv-viewing",
                    "statusCode": "200|",
                    "firstCategory": "",
                    "logContent": "",
                    "traceid": ""
                }
            ]
        }
        self.data = json.dumps(data, separators=(',', ':'))
        response = requests.post(url, headers=headers, params=params, data=data)

        print(response.text)
        print(response)