import requests as req
from lxml import etree

#网址
url='https://nba.hupu.com/stats/players'
#请求头
headers={'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 Edg/145.0.0.0'}
#发送请求
resq=req.get(url,headers=headers)
resq.encoding='utf-8'
#获取文本
text=resq.text
#print(text)
e=etree.HTML(text)
nos=e.xpath('//div[@class="tables"]/table[@class="players_table"]//tr/td[1]/text()')
names=e.xpath('//div[@class="tables"]/table[@class="players_table"]/tbody/tr/td[2]/a/text()')
teams=e.xpath('//div[@class="tables"]/table[@class="players_table"]/tbody/tr/td[3]/a/text()')
scores=e.xpath('//div[@class="tables"]/table[@class="players_table"]//tr/td[4]/text()')
names.insert(0,'球员名字')
teams.insert(0,'所属球队')
with open('NBA.txt','w',encoding='utf-8') as f:
    for no,name,team,score in zip(nos,names,teams,scores):
        f.write(f'{no} {name} {team} {score}\n')


