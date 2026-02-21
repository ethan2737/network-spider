"""
步骤：
1. 访问排行榜接口，获取排行榜歌曲Id以及对应的Id名称
2. 拼接歌曲接口地址，获取歌曲下载地址
3. 请求下载地址保存音频文件
4. 将m4a格式转换成mp3格式

"""
import time
import requests
import execjs
import os
from pydub import AudioSegment

def convert_m4a_to_mp3(m4a_path, mp3_path):
    """
    讲m4a文件转换成mp3格式
    :param m4a_path: m4a文件路径
    :param mp3_path: mp3文件路径
    :return:
    """
    try:
        # 加载m4a文件
        audio = AudioSegment.from_file(m4a_path, format="m4a")
        # 导出mp3格式
        audio.export(mp3_path, format="mp3")
        print(f">>>格式转换完成：{mp3_path}")
        # 删除原始的m4a文件
        os.remove(m4a_path)
        print(f">>>已删除原始文件：{m4a_path}")
        print()
    except Exception as e:
        print(f"转换失败{str(e)}")


def get_cipher_param(data):
    # 获取参数加密
    with open("2-核心参数加密逻辑.js", mode="r", encoding="utf-8") as f:
        js = execjs.compile(f.read())
    result = js.call("yunMusic", data)
    return result


def download_music(m_info):
    # 确保下载目录存在
    if not os.path.exists("./download_music"):
        os.makedirs("./download_music")

    # 获取单首歌曲信息
    for song in m_info:
        id = song["id"]
        print(f">>>正在下载Id为：{id}的歌曲")
        # 下载歌曲
        song_api_url = "https://music.163.com/weapi/song/enhance/player/url/v1"
        my_headers = {
            "accept": "*/*",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "zh-CN,zh;q=0.9",
            "cache-control": "no-cache",
            "content-length": "512",
            "content-type": "application/x-www-form-urlencoded",
            "cookie": "NTES_P_UTID=UVe8iCKypehpl5Y63mVIMRbjJ23eyT9v|1749172823; NTES_PASSPORT=.VRcKvll6c.9Hy6AahJzzax4eblJhdtd_PNzBr9LYCPKYtclYUOmhkqZ5Lh8.Ospg4mfGg9.6nzOLjaJeoFT3o5_jzaEkOfQso2Yjiq3jXkBCjl3QqETaMykBflzgtGWTCL_A1ouS3snoE49xtzOctGSQwmmtgoIgI91moco1IJ6bJePG8dDYgxWGjnh7vIK8; P_INFO=eric_dawei@163.com|1749172823|1|mail163|00&99|null&null&null#tij&null#10#0#0|185123&0||eric_dawei@163.com; nts_mail_user=eric_dawei@163.com:-1:1; _iuqxldmzr_=32; _ntes_nnid=3b03d90fb6e87befca818a867bd74f98,1751661724613; _ntes_nuid=3b03d90fb6e87befca818a867bd74f98; NMTID=00OM_s9gY22dmxLKEgVj71lZ9KGkJMAAAGX1yzIiA; WEVNSM=1.0.0; WNMCID=ychqox.1751661726845.01.0; ntes_utid=tid._.cZeSs6gnvxtFVlFUURbDauZ7WeS8xnDG._.0; sDeviceId=YD-iklz%2BAJVK45AE1QUVEKTeqMuTKCsxyCW; __snaker__id=LjsOYFig1zwUvqGl; WM_TID=iDn5W7dVK0dFFBRVFAbCb7dqDfWs1Zq6; MUSIC_U=0005E3EC580D945095BEBD66741C698B94C89FD015510F0F55AF6640C24667D44F947ED7B9B256051C4DCE9FAF26197AD03EB89F5FB1272625CBAB0B26D0849D003AD21CF2AD0DCE5AB4C63748ED5562E6798B935F3D9D504BAEA1EED1E26B10D7A146BB76D999B44130F63AE2EF899579C9B91678F7E6A7F0762A98775C4078914C899747FC43A48A46223067103B251E89EFD155C3B5F05CB833CB852AD549DE69D42F6AF4E0C74F86C33D69C05CEA58564B64230A2212DCA6496B14C75DF72B2A8A5F3CD2C79EAFFC661E6DE4B4529BB92C5D7D276FC455BEC847D77AD3C0EFCA495008F01644DA836441D9847C02DCD14F45A20AF4626928272AEF78E03F8CEDC0F31C59D881E947929B862FFD2DE77296221E397D45B1095629F0356DC2A1401583C6CE891AA9C9C9EF7AB88B87F027F774C108B1285D9F333353A66DA3D6614E3D10B2404231060A9EE0E06EE2DC8CF9A7D4358993754C859DA2D59B0D5F; __csrf=ac6913edb7423b57054c81dcfeaf9d81; ntes_kaola_ad=1; gdxidpyhxdE=DDOz2Hwe%2BbNOd84hRUnCgl9BDwACL3zbOH%2BCINbSriyzfcwKTeN3oKPWCciv0gXSH%2F8CXjTvDO0arRO9%2FP%2B%2BbId%2FnXYzzskirtCIVxnIrEANaeKBnGSsbhIhrBH1nyCMBT0Xv2rsK9MK734Y5UwH92LRh3CaRlJK%5CyI9xokTn3m0yjBK%3A1751667190361; WM_NI=ZkthnWX5DUepW9mA6ACNIjnRr3f8SWIRqZu16HR%2BHSnTM7LTB1rDU3hGfRbIhFivlY3hxpJS4GxHQfDE0yTFz9KaGEpNm0yJZSoGdC1v%2Bf7T7GTD02aaMgyiX3xip2x9Z2Y%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eed1f46ab0bbf9abb37d97bc8ea6d14e969f8a86c245b694a5baea4af188978ab82af0fea7c3b92a9ab5bc89ed5d9ceb8cb6e87c95e7a3a2b54b8192878bed5ab2edaad9d25d8b8ebfbbf83bf6989ecccb59ae8c83d8cf6082efbea5d839ac99aab3e143ac9aa797ef53f1b8b891c959f899b8a9d46e889b009ad74ebae78582c64fb492a3d1fc429a8da1a8e749f3aae587b660f5999ca5b33aa3bf8388fc639cedb88af33abce796d3dc37e2a3; playerid=40881187; JSESSIONID-WYYY=IDJY5hzvxYapciJ%5Cf4nYGd93Dkw81N7Xpk0X%2Fv8%2BH2vIv7JXlJBxQgUH4eqT%2F7Jk9Eky5UFD69QU7ivNtFS9lFmCeV%2Bdg7aU43DlH2ck%2FF3mEZaGkryOBdJdNqP5iAagx38vNv93NM9d%5CxRRdelKRPaV7E5VbYjm%2F9Akwn%5CcEXmmFR%2Fp%3A1751760266622",
            "origin": "https://music.163.com",
            "pragma": "no-cache",
            "priority": "u=1, i",
            "referer": "https://music.163.com/",
            "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"Windows\"",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
        }
        params = {
            "csrf_token": "6df35da1349f93192f952a508a35b289"
        }
        # 带加密的明文参数
        plaintext = {
            "ids": f"[{id}]",
            "level": "exhigh",
            "encodeType": "aac",
            "csrf_token": "6df35da1349f93192f952a508a35b289"
        }
        result = get_cipher_param(plaintext)
        # 解析加密后的参数
        my_data = {
            "params": result["encText"],
            "encSecKey": result["encSecKey"]
        }

        # 发送请求获取歌曲地址
        song_resp = requests.post(song_api_url, headers=my_headers, params=params, data=my_data)
        song_data = song_resp.json()
        # 提取下载url
        download_url = song_data['data'][0]["url"]
        if download_url:
            download_one_resp = requests.get(download_url)
            # 保存M4A文件
            m4a_filename = f"./download_music/{id}.m4a"
            with open(m4a_filename, mode="wb") as f:
                f.write(download_one_resp.content)
            print(f">>>{id}下载完成! 开始转换格式，请稍等……" + "\n")
            time.sleep(1)

            # 转换为 mp3 格式
            mp3_filename = f"./download_music/{id}.mp3"
            convert_m4a_to_mp3(m4a_filename, mp3_filename)
        else:
            print("音乐失效，检查音乐列表！")


def get_rank_info(args):
    # 获取排行榜歌曲Id和名称
    rank_api_url = "https://music.163.com/weapi/v6/playlist/detail"
    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "content-type": "application/x-www-form-urlencoded",
        "nm-gcore-status": "1",
        "origin": "https://music.163.com",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://music.163.com/discover/toplist?id=19723756",
        "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    }
    cookies = {
        "NTES_P_UTID": "UVe8iCKypehpl5Y63mVIMRbjJ23eyT9v|1749172823",
        "NTES_PASSPORT": ".VRcKvll6c.9Hy6AahJzzax4eblJhdtd_PNzBr9LYCPKYtclYUOmhkqZ5Lh8.Ospg4mfGg9.6nzOLjaJeoFT3o5_jzaEkOfQso2Yjiq3jXkBCjl3QqETaMykBflzgtGWTCL_A1ouS3snoE49xtzOctGSQwmmtgoIgI91moco1IJ6bJePG8dDYgxWGjnh7vIK8",
        "P_INFO": "eric_dawei@163.com|1749172823|1|mail163|00&99|null&null&null#tij&null#10#0#0|185123&0||eric_dawei@163.com",
        "nts_mail_user": "eric_dawei@163.com:-1:1",
        "_iuqxldmzr_": "32",
        "_ntes_nnid": "3b03d90fb6e87befca818a867bd74f98,1751661724613",
        "_ntes_nuid": "3b03d90fb6e87befca818a867bd74f98",
        "NMTID": "00OM_s9gY22dmxLKEgVj71lZ9KGkJMAAAGX1yzIiA",
        "WEVNSM": "1.0.0",
        "WNMCID": "ychqox.1751661726845.01.0",
        "ntes_utid": "tid._.cZeSs6gnvxtFVlFUURbDauZ7WeS8xnDG._.0",
        "sDeviceId": "YD-iklz%2BAJVK45AE1QUVEKTeqMuTKCsxyCW",
        "__snaker__id": "LjsOYFig1zwUvqGl",
        "WM_TID": "iDn5W7dVK0dFFBRVFAbCb7dqDfWs1Zq6",
        "MUSIC_U": "0005E3EC580D945095BEBD66741C698B94C89FD015510F0F55AF6640C24667D44F947ED7B9B256051C4DCE9FAF26197AD03EB89F5FB1272625CBAB0B26D0849D003AD21CF2AD0DCE5AB4C63748ED5562E6798B935F3D9D504BAEA1EED1E26B10D7A146BB76D999B44130F63AE2EF899579C9B91678F7E6A7F0762A98775C4078914C899747FC43A48A46223067103B251E89EFD155C3B5F05CB833CB852AD549DE69D42F6AF4E0C74F86C33D69C05CEA58564B64230A2212DCA6496B14C75DF72B2A8A5F3CD2C79EAFFC661E6DE4B4529BB92C5D7D276FC455BEC847D77AD3C0EFCA495008F01644DA836441D9847C02DCD14F45A20AF4626928272AEF78E03F8CEDC0F31C59D881E947929B862FFD2DE77296221E397D45B1095629F0356DC2A1401583C6CE891AA9C9C9EF7AB88B87F027F774C108B1285D9F333353A66DA3D6614E3D10B2404231060A9EE0E06EE2DC8CF9A7D4358993754C859DA2D59B0D5F",
        "__csrf": "ac6913edb7423b57054c81dcfeaf9d81",
        "ntes_kaola_ad": "1",
        "gdxidpyhxdE": "DDOz2Hwe%2BbNOd84hRUnCgl9BDwACL3zbOH%2BCINbSriyzfcwKTeN3oKPWCciv0gXSH%2F8CXjTvDO0arRO9%2FP%2B%2BbId%2FnXYzzskirtCIVxnIrEANaeKBnGSsbhIhrBH1nyCMBT0Xv2rsK9MK734Y5UwH92LRh3CaRlJK%5CyI9xokTn3m0yjBK%3A1751667190361",
        "WM_NI": "ZkthnWX5DUepW9mA6ACNIjnRr3f8SWIRqZu16HR%2BHSnTM7LTB1rDU3hGfRbIhFivlY3hxpJS4GxHQfDE0yTFz9KaGEpNm0yJZSoGdC1v%2Bf7T7GTD02aaMgyiX3xip2x9Z2Y%3D",
        "WM_NIKE": "9ca17ae2e6ffcda170e2e6eed1f46ab0bbf9abb37d97bc8ea6d14e969f8a86c245b694a5baea4af188978ab82af0fea7c3b92a9ab5bc89ed5d9ceb8cb6e87c95e7a3a2b54b8192878bed5ab2edaad9d25d8b8ebfbbf83bf6989ecccb59ae8c83d8cf6082efbea5d839ac99aab3e143ac9aa797ef53f1b8b891c959f899b8a9d46e889b009ad74ebae78582c64fb492a3d1fc429a8da1a8e749f3aae587b660f5999ca5b33aa3bf8388fc639cedb88af33abce796d3dc37e2a3",
        "JSESSIONID-WYYY": "wwClUi9euV5FY%5CF4GC4uWMYb3l21uwlgrsJcitnVV2fTlPkgVXpKgr5G697Q5FnoWb9Q8PtAriChfzcApvbARYKsVA%2BC%5CFjKsU8CH9GRCJMbUjZnjBF25vgiN7AnlXuQ2sj0dP5mB%5C%5CtpmrVukFtkaWT%2FGb5k5x%5C2PkgAxSyNaFbBcmm%3A1751755504545",
        "playerid": "23974117"
    }
    params = {
        "csrf_token": "6df35da1349f93192f952a508a35b289"
    }
    # 解析加密后的参数
    my_data = {
        "params": args["encText"],
        "encSecKey": args["encSecKey"]
    }
    # 获取响应数据
    rank_resp = requests.post(rank_api_url, headers=headers, cookies=cookies, params=params, data=my_data)
    rank_data = rank_resp.json()
    # print(rank_data)

    # 解析歌曲名称与id
    tracks = rank_data['playlist']['trackIds']
    music_list = []
    for song in tracks:
        song_id = song['id']
        music_info = {
            "id": song_id
        }
        music_list.append(music_info)
    # print(music_list)
    return music_list


def main():
    # 排行榜加密参数
    for i in ["12975921913", "13416830624"]:
        rank_data = {
            "id": i,
            "offset": 0,
            "total": True,
            "limit": 1000,
            "n": 1000,
            "csrf_token": "6df35da1349f93192f952a508a35b289"
        }
        # 调用方法
        rank_enc_params = get_cipher_param(rank_data)
        music_list = get_rank_info(rank_enc_params)
        download_music(music_list)


if __name__ == '__main__':
    main()
