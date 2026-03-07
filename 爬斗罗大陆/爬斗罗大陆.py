import requests as req
from lxml import etree
t=92030
headers={'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0'}
while True:
    url=f'https://www.shuzhaige.com/douluodalu2/{t}.html'
    resq=req.get(url,headers=headers)
    resq.encoding='utf-8'
    e=etree.HTML(resq.text)
    title=e.xpath('//h1/text()')[0]
    info=e.xpath('//div[@class="container"]/div[@class="m-panel"]/div[@class="panel-body"]/p/text()')
    with open('斗罗大陆2绝世唐门.txt','a',encoding='utf-8') as f:
        f.write(title+'\n')
        for i in info:
            f.write(i+'\n')
    t+=1
    if t>92040:
        break
