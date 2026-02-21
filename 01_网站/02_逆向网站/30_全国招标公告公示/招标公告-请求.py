import requests

cookies = {
    'acw_tc': 'ac11000117515763632532135e005604f8c4e45f49a0466bb8dba24b343185',
    'Hm_lvt_b966fe201514832da03dcf6cbf25b8a2': '1751576363',
    'HMACCOUNT': 'B1F4B9307CE67C03',
    'Hm_lpvt_b966fe201514832da03dcf6cbf25b8a2': '1751576420',
    'ssxmod_itna': 'eqjx0QGQW4uGG0KGCDyDYda8GRDIaxBP01CD+xQyP08D6mDBbqQFBiPi=qBaeDnixYtka87qDsM4xiNDAc40iDC3WdsD02G=4aQATHReaIQ0F+j5Lm002K7N+qCqCHN9b2cehuvzZzs52PxhCaYDCPDExGk=mDhhDiibx0rD0eDPxDYDG+WD7PDoxDrG4oDjmgvwF8ITRxDKx0kDY5Dw2rIDneD7pDtK0ExDGvxPwGAqnDDEmEAYtd5c4D1=GlDO4G1AD0HBj=0DD5yzkDf+FZDqAlrTKkjDCKDjhdA3FdQCf3EifCYoDBV4hFtTY0rb80DURelhx80N424NitIwN4x4v04KGNY0Cjh5dwFDDW9Dx9AQaeYqf10kzOfzyMrEMYcrNSrd=i=5D5eB3w2KPSKsE5V+DBDhPC4TB5fx5t8GTiDD',
    'ssxmod_itna2': 'eqjx0QGQW4uGG0KGCDyDYda8GRDIaxBP01CD+xQyP08D6mDBbqQFBiPi=qBaeDnixYtka8e4DW9bQoWqGDFxDtSzfLrneDBLPhvKzSCk4XGTBkMDRQiT9ymjEVSLrpj/YyDHFCNTs=MHscDxXZ4OSYKOqAi+48iWjo716eyTFeOaSrE88t9Hq7Dx7b5CBOi1l6gqMZmhLIS1=Aaq6t21qiHqkrD6w63HwPLxkxpsqTOH4fadn/ueZhwN19vxlc0DjPd9kt9tSo57SbgvKw91oBA7aD9SVSnTo7Z2dxXG8U/geWHH/faWI4vXn46xvnQi0QjU0Q9xAFEDCY5nc0=Ppe93LEp4B0REr3cUh=KU6IgB0V63yB0UlfVroTtjy2p01Ix0RPZm3QQxIKCAEm20HYisEoYS0MGYIOiixK4AE1nfGcW8gf6rTlj==lWeUpvoo9A34G6NODs=E2AbYOYicPsWFfZXgmY8gwCb=8hwylp2BDZidH45/AGR75/pUzn5VFhvPNB6wsYKDLcHWoOhKNPtneYxy+VoALbIPDoCcfc6eMebrX35DXzEhun+eqXNUPzleazQAmUHCvq/dvS326kVWAGVeGjd54K=OWqmHemAgSY6ljFCykSqYoiafLGFM0Ia3LTdPpICfK0mL1T++u/tLXWhgzT3nvel/jG/yMzgNx1ZDLvsPX3y5laxS59nsBHlZQ/iEoGVH1PiynVWDnTl7DVh=axbYqlQeiAZoATsDFZbWQxF7x=ss+YFP+071=OYCWrDRqiT0r+P4/iY7DgA=QzyGt0qQaAGqHutfweiYmDgADD',
}

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Pragma': 'no-cache',
    'Referer': 'https://ctbpsp.com/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': 'acw_tc=ac11000117515763632532135e005604f8c4e45f49a0466bb8dba24b343185; Hm_lvt_b966fe201514832da03dcf6cbf25b8a2=1751576363; HMACCOUNT=B1F4B9307CE67C03; Hm_lpvt_b966fe201514832da03dcf6cbf25b8a2=1751576420; ssxmod_itna=eqjx0QGQW4uGG0KGCDyDYda8GRDIaxBP01CD+xQyP08D6mDBbqQFBiPi=qBaeDnixYtka87qDsM4xiNDAc40iDC3WdsD02G=4aQATHReaIQ0F+j5Lm002K7N+qCqCHN9b2cehuvzZzs52PxhCaYDCPDExGk=mDhhDiibx0rD0eDPxDYDG+WD7PDoxDrG4oDjmgvwF8ITRxDKx0kDY5Dw2rIDneD7pDtK0ExDGvxPwGAqnDDEmEAYtd5c4D1=GlDO4G1AD0HBj=0DD5yzkDf+FZDqAlrTKkjDCKDjhdA3FdQCf3EifCYoDBV4hFtTY0rb80DURelhx80N424NitIwN4x4v04KGNY0Cjh5dwFDDW9Dx9AQaeYqf10kzOfzyMrEMYcrNSrd=i=5D5eB3w2KPSKsE5V+DBDhPC4TB5fx5t8GTiDD; ssxmod_itna2=eqjx0QGQW4uGG0KGCDyDYda8GRDIaxBP01CD+xQyP08D6mDBbqQFBiPi=qBaeDnixYtka8e4DW9bQoWqGDFxDtSzfLrneDBLPhvKzSCk4XGTBkMDRQiT9ymjEVSLrpj/YyDHFCNTs=MHscDxXZ4OSYKOqAi+48iWjo716eyTFeOaSrE88t9Hq7Dx7b5CBOi1l6gqMZmhLIS1=Aaq6t21qiHqkrD6w63HwPLxkxpsqTOH4fadn/ueZhwN19vxlc0DjPd9kt9tSo57SbgvKw91oBA7aD9SVSnTo7Z2dxXG8U/geWHH/faWI4vXn46xvnQi0QjU0Q9xAFEDCY5nc0=Ppe93LEp4B0REr3cUh=KU6IgB0V63yB0UlfVroTtjy2p01Ix0RPZm3QQxIKCAEm20HYisEoYS0MGYIOiixK4AE1nfGcW8gf6rTlj==lWeUpvoo9A34G6NODs=E2AbYOYicPsWFfZXgmY8gwCb=8hwylp2BDZidH45/AGR75/pUzn5VFhvPNB6wsYKDLcHWoOhKNPtneYxy+VoALbIPDoCcfc6eMebrX35DXzEhun+eqXNUPzleazQAmUHCvq/dvS326kVWAGVeGjd54K=OWqmHemAgSY6ljFCykSqYoiafLGFM0Ia3LTdPpICfK0mL1T++u/tLXWhgzT3nvel/jG/yMzgNx1ZDLvsPX3y5laxS59nsBHlZQ/iEoGVH1PiynVWDnTl7DVh=axbYqlQeiAZoATsDFZbWQxF7x=ss+YFP+071=OYCWrDRqiT0r+P4/iY7DgA=QzyGt0qQaAGqHutfweiYmDgADD',
}

params = {
    'province': '',
    'industry': '',
    # 'type__1017': 'n4+xnDBDgDcDy0DRDxlxGhbGm50KIc50Q7e4D',
}

response = requests.get(
    'https://ctbpsp.com/cutominfoapi/recommand/type/5/pagesize/10/currentpage/1',
    params=params,
    cookies=cookies,
    headers=headers,
)

print(response.text)
