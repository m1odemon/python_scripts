import requests
import json

# 替换为你抓包得到的真实 URL 和 Headers
url = "https://xueqiu.com"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0",
    "Cookie": "smidV2=20250202222052c1626cafd5149fbabf15c0bdfbf5777f0037c8ab43e9e5420; cookiesu=341772727605640; device_id=04b7ebab94e7b542ad25758706aff567; s=a41iwssyzu; remember=1; xq_a_token=99f42051a59c974d01b1e4fb0787ab7a7dcf281b; xqat=99f42051a59c974d01b1e4fb0787ab7a7dcf281b; xq_id_token=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJ1aWQiOjEwNzAxMDE4NTAsImlzcyI6InVjIiwiZXhwIjoxNzc1MzE5NzM3LCJjdG0iOjE3NzI3Mjc3Mzc5NTcsImNpZCI6ImQ5ZDBuNEFadXAifQ.Kcr1G1YojJc7ZpFmErEdLash88gTAypVjraft5TFYv67adGLZ17doIDsJCgdq6aAFD19-0I-g_yyP3Vj_8v4LkRSsriElSQXN6JS71nRWGp1o_zH7QTDd_BJKu4eMYeENvmC1IpDRpU5gHLObL8PQhSS4lOg3wj5--cPDjz0Y-mJVNwPaCoR_ECv9ia79e6Q7xLSaYKiyh4mgGVeUPH_NSiB2v6zmF77lWpQHtCKH4wZWEHaVXuTDdvG406aUM_Uq8WzISQacodR1kQhrJVWd6CZ20UowKTVrF8j0TmU86pJNVjc1hEOFZgtnJ2IaNJjhvhHKnHDTy9Zo-kh3kZvGQ; xq_r_token=dc3374d04d3445ee6d5b6297e1186a03924ec5e9; xq_is_login=1; u=1070101850; bid=997eae21c9e1f409870357aeb31f7ae0_mmdok0ia; Hm_lvt_1db88642e346389874251b5a1eded6e3=1772727604,1772888945; HMACCOUNT=9A0FCF454B79D8A7; acw_tc=2760779317728962981502001ef191dcca9d841a2a112a20bc64b804287f40; is_overseas=0; Hm_lpvt_1db88642e346389874251b5a1eded6e3=1772897407; .thumbcache_f24b8bbe5a5934237bbc0eda20c1b6e7=JlB2OMliQN/W3bsIf8/bXNrljyoo6qIBY+wDqbGBOQrEFpmwy0Td49UdgT7Swl+DquYYXlOi1+/kFJHOTQajpw%3D%3D; ssxmod_itna=1-YqRx07iQDteiwq7qYjexQKiQiOyM8dxGQDXDUkdq7trGcD8OD0PGOmT_3TDUOsAOvqqrDWwx8mA=GW4DlpGYoDSxD6HDK4GTmzg7hxIr9OGYWvoKjwi4bqQBZonxNZKgExy==AXEkBoGRh/zkhBzwN0F4GLDY=DCTEmF4GGR4GwDGoD34DiDDpjD03Db4D_K1bD7hTr=Pat6CqDQ4GyDiUd9GTDm4DfDDdtP34qBeuoDDtDAwFmhPDADAfN=DDliDhsnnDDbhubOn9tWIIbxmTDjTPD/_AcdKO91yGad6CDgUodEpFDtqD9ncACnPm2v8cEIeymWT_W_FDoYRTAxqz0r_Gq8Te_0D/r4t47B24_D=Y0Y2xTYrYaoozFb_ik7Eqig/lHDgnDdYoGBDmYPZOT_Dx48blx2YbeFG8_oNlxiIoWKbeoDx0ANYRbDqPPD; ssxmod_itna2=1-YqRx07iQDteiwq7qYjexQKiQiOyM8dxGQDXDUkdq7trGcD8OD0PGOmT_3TDUOsAOvqqrDWwx8mA=GeDAYrmB4brYQD03Kj41xD/AgGAces6/GMLeFEoUYHKfqTnhMcoWAIKy1Fdfz0gYek=8YSjebdhL/SjZ9wIeQlfjA2Gu4dL9zo0xdQLnQRdNaLRe_kWqcSnHlrj0Ao_YyMpPWktnK0xLid=5S460zO01B4415Mnex9_T57vjz2xPLjGDrurbyh91Npbwrz=4tca2R/jCq9NUDtH31Ml=oZf7WqRclWxyY8uPU45ql=Cg_DggO9r=MGeqBseYozR5gfOHrh=0dYShFo_lOom0DCnwdh5/DYtBiKo4zjwoDp4D",
    "Referer": "https://xueqiu.com/",
    "Accept": "application/json, text/plain, */*"
}

# 发送请求
response = requests.get(url, headers=headers)
data = response.json()

# 解析 JSON 数据（打印前5条动态）
for item in data["data"]["list"][:5]:
    print("="*50)
    print("用户：", item["user"]["screen_name"])
    print("内容：", item["text"])
    print("时间：", item["created_at"])