import requests
import execjs

def get_analysis(args):
    with open("2-加解密逻辑.js", mode="r", encoding="utf-8") as f:
        js_code = f.read()
    js = execjs.compile(js_code)
    cipher_params = js.call("fn", args)
    return cipher_params


def main():
    url = "https://api.qimai.cn/indexV2/getIndexRank"
    my_headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "connection": "keep-alive",
        "cookie": "PHPSESSID=m61casfpakn5o5us9o4b6l3e3h; qm_check=A1sdRUIQChtxen8pI0dANi8zcX5zHBl+YnEhLyZIPxw8WkVRVRl9bApQVkdASAFKBQcCAX0BBxFFIg4aHRoOBnMDARlGR2dQOVdICAolAGgCHBl0B3xUV05KVFsZXVJRWxsKFghJVktYVElWBRVP; gr_user_id=d42d53df-0e67-4341-a281-3194044c01af; synct=1749557891.852; syncd=-45470118; ada35577182650f1_gr_session_id=7bce9c59-e8f1-4c36-a920-a14a92fe04c8; ada35577182650f1_gr_session_id_sent_vst=7bce9c59-e8f1-4c36-a920-a14a92fe04c8",
        "host": "api.qimai.cn",
        "origin": "https://www.qimai.cn",
        "pragma": "no-cache",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }

    # 生成analysis要有的参数
    data = {
        "setting": "0",
        "genre": "36"
    }
    params = {
        "baseURL": "https://api.qimai.cn",
        "url": "/indexV2/getIndexRank",
        "params": data
    }

    cipher_params = get_analysis(params)
    # 发请求
    resp = requests.post(url, params=cipher_params, headers=my_headers)
    for data in resp.json()['data']:
        brand_name = data['brand_name']
        print(brand_name)
        for name in data['app_list']:
            app_name = name['app_name']
            print(app_name)
        print()


if __name__ == '__main__':
    main()
