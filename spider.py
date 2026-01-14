# ==================== 豆瓣反乌托邦电影爬虫 ====================
# 这个文件的作用：爬取豆瓣反乌托邦电影Top20，保存成JSON文件

# 第一步：导入需要的库
# 需要导入：requests（发送HTTP请求）, json（保存数据） V
# 如果用BeautifulSoup解析HTML，还需要导入bs4  v


# 第二步：设置请求头
# 豆瓣会检查User-Agent，不设置会被拒绝访问 v
# 提示：headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ..."}
# 可以从浏览器开发者工具复制你的User-Agent v


# 第三步：找到目标URL
# 去豆瓣搜索"反乌托邦 电影"或找相关豆列
# 把URL存成变量，例如：url = "https://..."   v 


# 第四步：发送GET请求获取页面
# 使用 requests.get(url, headers=headers)  v
# 检查 response.status_code 是否为200（成功）
# 如果成功，response.text 就是网页HTML内容


# 第五步：解析页面，提取电影信息
# 每部电影需要提取：
#   - 电影名称
#   - 评分
#   - 豆瓣链接
#   - 简介（如果有）
# 把所有电影信息存成一个列表，每个电影是一个字典
# 例如：movies = [{"name": "1984", "rating": "9.3", ...}, ...]


# 第六步：保存为JSON文件
# 使用 json.dump() 写入 data/movies.json
# 记得设置 ensure_ascii=False，不然中文会变成\uxxxx
# 还要设置 indent=4 让JSON文件格式好看


# 第七步：打印结果确认
# 打印爬取了多少部电影
# 打印保存文件的路径

import requests
import json
import os
from bs4 import BeautifulSoup

os.makedirs('data',exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

url = "https://www.douban.com/doulist/126258/"

requests_get = requests.get(url, headers=headers)
if requests_get.status_code == 200:
     print("连接成功！(200)")
     html_content = requests_get.text
else:
    print('请求失败')

# 第五步：解析页面，提取电影信息
# 每部电影需要提取：
#   - 电影名称
#   - 评分
#   - 豆瓣链接
#   - 简介（如果有）
# 把所有电影信息存成一个列表，每个电影是一个字典
# 例如：movies = [{"name": "1984", "rating": "9.3", ...}, ...]

# 第五步：解析页面
soup = BeautifulSoup(html_content, 'html.parser')
    
movies = []
# 1. 找到所有的电影条目容器
items = soup.select('.doulist-item')[:20]

for item in items:
    try:
        title_el = item.select_one('.title a')
        rating_el = item.select_one('.rating_nums')
        abstract_el = item.select_one('.abstract')

        if title_el:
            movie_data = {
                "name": title_el.get_text(strip=True),
                "link": title_el.get('href'),
                "rating": rating_el.get_text(strip=True) if rating_el else "暂无评分",
                "abstract": abstract_el.get_text(strip=True) if abstract_el else ""
            }
            movies.append(movie_data)
    except Exception as e:
        print(f"解析某项时出错: {e}")
        
print(f"目前共提取了 {len(movies)} 部电影信息")


# 第六步：保存为JSON文件
# 使用 json.dump() 写入 data/movies.json
# 记得设置 ensure_ascii=False，不然中文会变成\uxxxx
# 还要设置 indent=4 让JSON文件格式好看

with open('data/movies.json','w',encoding='utf-8') as f:
    json.dump(movies,f,ensure_ascii=False,indent=4)
    print("恭喜！数据已经成功保存。")
       
# 第七步：打印结果确认
# 打印爬取了多少部电影
# 打印保存文件的路径
print(f"任务完成，共爬取了{len(movies)}部电影。")
print("数据已保存到 data/movies.json")


    
