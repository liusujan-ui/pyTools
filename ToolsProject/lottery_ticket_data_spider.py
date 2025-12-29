# coding=utf-8
# this is a python script, that can spider lottery ticket data from internet 大乐透
# http://datachart.500.com/dlt/history/newinc/history.php?start=07001&end=21018
from http.client import responses

import requests
from bs4 import BeautifulSoup
import csv

from pandas.core.interchange.dataframe_protocol import DataFrame


def get_lottery_from_net():
    url = 'http://datachart.500.com/dlt/history/newinc/history.php?start=07001&end=25004'

    # 发送HTTP请求
    response = requests.get(url)
    response.encoding = 'utf-8'  # 确保编码正确

    # 解析HTML内容
    soup = BeautifulSoup(response.text, 'html.parser')

    # 定位包含开奖数据的表格体
    tbody = soup.find('tbody', id="tdata")

    # 存储开奖数据的列表
    lottery_data = []

    # 遍历每一行数据
    for tr in tbody.find_all('tr'):
        tds = tr.find_all('td')
        if tds:
            lottery_data.append([td.text for td in tds]) # 提取数据并添加到列表

    # 写入csv文件
    with open('D:\\work_file\\lottery_data2.csv','w+', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        # 写入标题行
        writer.writerow(['期号', '蓝1', '蓝2', '蓝3', '蓝4', '蓝5', '红1', '红2'])
        # 写入数据行
        writer.writerows(lottery_data)
        csvfile.close()

def judge_num_Similarity(arr):
    import pandas as pd
    data=pd.read_csv('D:\\work_file\\lottery_data2.csv')
    data=data[['NUM', 'B1', 'B2', 'B3', 'B4', 'B5', 'R1', 'R2']]
    l= ['B1','B2', 'B3', 'B4', 'B5']

    n1=0
    no=0
    for index,row in data.iterrows():
        num = 0
        for n in l:
            for m in arr:
                if row[n]==m:
                    num+=1
        if num>n1:
            no=row['NUM']
            n1=num
    return n1,no





if __name__ == '__main__':
    arr1=[16,17,27,29,34]
    # arr1=[2,5,9,13,33]
    # arr1=[10,25,30,32,34]
    # arr1=[5,8,16,17,27]
    # arr1=[9,11,16,19,20]
    # 4	5	8	17	27
    # 判断是不是有重复的项
    # get_lottery_from_net()
    print(judge_num_Similarity(arr1))