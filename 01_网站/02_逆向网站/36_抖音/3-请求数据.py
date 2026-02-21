import requests
import execjs

headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://www.douyin.com/user/MS4wLjABAAAAompXkPoYOGsA152dqYoytKycjIZ_aCCxHwGmLX5IsDM?from_tab_name=main",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "uifid": "1b474bc7e0db9591e645dd8feb8c65aae4845018effd0c2743039a380ee64740b5c0743d0a566fe8e1c44c505c3afad899cef613b0bb33818cce5c55eb90f83904bf011e27420fd9eff2874c26415d6cf327e8d5846024327ebd10e207bc3153dbb6ac2dc727ffa2e0f317ca4b629693fccfd3bbc11536aed5df7f389d73e7aeb7a73181389ca3c16475ac3075f49fbe923cbf20c6a87a212077a5524414b475",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}
cookies = {
    "enter_pc_once": "1",
    "UIFID_TEMP": "1b474bc7e0db9591e645dd8feb8c65aae4845018effd0c2743039a380ee64740b5c0743d0a566fe8e1c44c505c3afad89421f1c057176201a4423780c1e8aa6c1fba80f1aee3bde095d4a3e3fac82cc5",
    "x-web-secsdk-uid": "1bce88a0-42e4-48f9-ae91-91ae4e6fdaf0",
    "s_v_web_id": "verify_megqbyho_GrBBsCAD_4Jdr_4ctE_99ky_OwoJ4fdaXnoX",
    "dy_swidth": "1920",
    "dy_sheight": "1080",
    "stream_recommend_feed_params": "%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1920%2C%5C%22screen_height%5C%22%3A1080%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A8%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A50%7D%22",
    "strategyABtestKey": "%221755502903.97%22",
    "passport_csrf_token": "8b26de4af4f1e60c6b636135e6baad0e",
    "passport_csrf_token_default": "8b26de4af4f1e60c6b636135e6baad0e",
    "ttwid": "1%7CLAqJH55K2gyntJwj_m_E2ZxNGthnnr7Y_hgZ2FNeRO4%7C1755502905%7Cbbe8f0bffcbe6639f8e904baadb3c0d6eee439169db21ba10b6bdcd11b37fcd9",
    "fpk1": "U2FsdGVkX1/M4Rm8ufXElKjZzdEnNzXnA302qqabOIvFH3JEMp+6umkq3fkbsZHR1HQpGbfHvu9ppYwOURGN+A==",
    "fpk2": "7ddeda88d0c599cc494da0dece6554d5",
    "__security_mc_1_s_sdk_crypt_sdk": "1d07fb53-41f5-8ff6",
    "bd_ticket_guard_client_data": "eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtcmVlLXB1YmxpYy1rZXkiOiJCS2FyVWhjMHFuRDU4cVpRYjJsb3dEY25uTG1aSkt4ZHh6RC92VHFQTnJYSUg0S053QlZvVlpkWUlXR2tHRTMrclJ6RWEvNVJzZGlBVjNCSXN3b3FVNjQ9IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D",
    "bd_ticket_guard_client_web_domain": "2",
    "gulu_source_res": "eyJwX2luIjoiYTlmMjU3NzAxMWQ2OTIyYjc5NWQ5Zjk3NjY1OWVkOTNkMGQ2NjBjMWZhMmNkYzdjMGI4NmI5YTU2YjlhYmU1OCJ9",
    "sdk_source_info": "7e276470716a68645a606960273f276364697660272927676c715a6d6069756077273f276364697660272927666d776a68605a607d71606b766c6a6b5a7666776c7571273f275e58272927666a6b766a69605a696c6061273f27636469766027292762696a6764695a7364776c6467696076273f275e582729277672715a646971273f2763646976602729277f6b5a666475273f2763646976602729276d6a6e5a6b6a716c273f2763646976602729276c6b6f5a7f6367273f27636469766027292771273f273d3c3532353c37353030303234272927676c715a75776a716a666a69273f2763646976602778",
    "bit_env": "4Uk5a7fncQeP3zIPNznqlWruz_6R65IxQCCsnZmIQNs58sQr8ZbokCoiPop_h8P2AQmt-a2qcHLsBitV1lZ3QmQPluxc8-ZwI1QSBAfLywr3l3HvtZlozGBSKnpJIcI8OrYF7dzH-Ogx-X-xK_ihnrd-OKnbTrXco2B0ngyPwKtX8jKUkkGbuvHOT6v7mq193PzLJJxAjxt-yMauVSA-Qp_WH1oEm3YHP8Cf4SbkR6k2IapLOLnVPxuwvT0XMv6v2aj6H7HPk3xtp7HvPJ1Iih1OYMpJFYuvG5rSdcmct5WwJLe3q2GYoEenyj3GW7mKJ5iSJfYgnBfVe4JvK3O2wwjINfY_gtZ9lAhGPretBqm1WRQKj1RjZQbSWfh--D0zJ46gIommS2ShXgfztdNsv4tKsoZQ3rGRunR7BPyvgd664rbdsH8oqqJ_oPEgjnyc4DckqtS79O_8omFGaBVgbG4b1nPiXWiHhLp0Nb6G0pazZ4M7Y7TPKkC-5ogFCv-I",
    "passport_auth_mix_state": "61he61zpc0vfx7oljwhsr1jbze8304yf",
    "biz_trace_id": "93e97c85",
    "odin_tt": "f97aa8dea2b6579da1129c05268f75a56bfc480b9d26ffdc14b3143acaada839112460045c8c7b8b95eb52ac328d4f5e4035bb5c274ffdf4bbf0e513fb100ed81235ac793577c0f99148e9cab06ff24b",
    "download_guide": "%221%2F20250818%2F0%22",
    "__ac_nonce": "068a2d9d400594614cfb9",
    "__ac_signature": "_02B4Z6wo00f01QCd53AAAIDBN7kjL9QdWlUAvePAACiI61",
    "UIFID": "1b474bc7e0db9591e645dd8feb8c65aae4845018effd0c2743039a380ee64740b5c0743d0a566fe8e1c44c505c3afad899cef613b0bb33818cce5c55eb90f83904bf011e27420fd9eff2874c26415d6cf327e8d5846024327ebd10e207bc3153dbb6ac2dc727ffa2e0f317ca4b629693fccfd3bbc11536aed5df7f389d73e7aeb7a73181389ca3c16475ac3075f49fbe923cbf20c6a87a212077a5524414b475",
    "IsDouyinActive": "true",
    "home_can_add_dy_2_desktop": "%220%22"
}
url = "https://www.douyin.com/aweme/v1/web/aweme/post/?device_platform=webapp&aid=6383&channel=channel_pc_web&sec_user_id=MS4wLjABAAAAompXkPoYOGsA152dqYoytKycjIZ_aCCxHwGmLX5IsDM&max_cursor=0&locate_query=false&show_live_replay_strategy=1&need_time_list=1&time_list_query=0&whale_cut_token=&cut_version=1&count=18&publish_video_strategy_type=2&from_user_page=1&update_version_code=170400&pc_client_type=1&pc_libra_divert=Windows&support_h265=0&support_dash=0&cpu_core_num=8&version_code=290100&version_name=29.1.0&cookie_enabled=true&screen_width=1920&screen_height=1080&browser_language=zh-CN&browser_platform=Win32&browser_name=Chrome&browser_version=138.0.0.0&browser_online=true&engine_name=Blink&engine_version=138.0.0.0&os_name=Windows&os_version=10&device_memory=8&platform=PC&downlink=10&effective_type=4g&round_trip_time=50&webid=7539807488662275619&uifid=1b474bc7e0db9591e645dd8feb8c65aae4845018effd0c2743039a380ee64740b5c0743d0a566fe8e1c44c505c3afad899cef613b0bb33818cce5c55eb90f83904bf011e27420fd9eff2874c26415d6cf327e8d5846024327ebd10e207bc3153dbb6ac2dc727ffa2e0f317ca4b629693fccfd3bbc11536aed5df7f389d73e7aeb7a73181389ca3c16475ac3075f49fbe923cbf20c6a87a212077a5524414b475&verifyFp=verify_megqbyho_GrBBsCAD_4Jdr_4ctE_99ky_OwoJ4fdaXnoX&fp=verify_megqbyho_GrBBsCAD_4Jdr_4ctE_99ky_OwoJ4fdaXnoX&msToken=daENdlJN3TOQWzFbtjDUcy67cauj9vgGSH-B_22rkkhuuIoktmtdNrUsVF4iCoXeiOE7wrR2wpZyV5fwFOxle8JZUVCVyWWloaDQ9kNvmy0i9WxzH6opaWOUmazAQOmHSaYghelZSQd1onTkuEu9OGBTL68ODR1jnw8J116-NcfobvnYzwuORA%3D%3D"
with open("2-补环境逻辑.js", mode="r", encoding="utf-8") as f:
    js = execjs.compile(f.read())

a_b = js.call("get_a_bogus", url)
new_url = url + "&a_bogus=" + a_b
response = requests.get(new_url, headers=headers, cookies=cookies)

print(response.json())