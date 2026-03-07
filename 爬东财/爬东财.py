import requests as req 
from lxml import etree
url='https://finance.eastmoney.com/a/202603073665146846.html'
headers={'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0'}
resp=req.get(url,headers=headers)
resp.encoding='utf-8'
e=etree.HTML(resp.text)
title=e.xpath('//div[@class="topbox"]/div[@class="title"][1]/text()')[0]
info=e.xpath('//div[@class="txtinfos"][1]/p/text()')
# print(title)
# print(info)
# with open('东财.txt','a',encoding='utf-8') as f:
#     f.write(title+'\n')
#     for i in info:
#         f.write(i+'\n')
#标题加链接
url2='https://finance.eastmoney.com/a/ccjdd_1.html'
resp2=req.get(url2,headers=headers)
resp2.encoding='utf-8'
# print(resp2.text)
e2=etree.HTML(resp2.text)
titles=e2.xpath('//div[@class="tabList pt5 pb5 bg_sblue clearfix"]/ul[@class="h28 fn"]/li/a/text()')
links=e2.xpath('//div[@class="tabList pt5 pb5 bg_sblue clearfix"]/ul[@class="h28 fn"]/li/a/@href')

# # with open('东财.txt','w',encoding='utf-8') as f:
#     for title,link in zip(titles,links):
#         f.write(f'{title} {link}\n')

for link in links:
    resp3=req.get(link,headers=headers)
    resp3.encoding='utf-8'
    e=etree.HTML(resp3.text)
    title1=e.xpath('//div[@class="topbox"]/div[@class="title"][1]/text()')[0]
    info1=e.xpath('//div[@class="txtinfos"][1]/p/text()')
    print(info1)
    # with open('东财详.txt','a',encoding='utf-8') as f:
    #     f.write(title1+'\n')
    #     for i in info1:
    #         f.write(i+'\n')