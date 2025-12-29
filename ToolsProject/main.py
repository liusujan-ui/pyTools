# This is a sample Python script.
from wsgiref import headers

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import requests

def generate_completion(prompt,model="deepseek-r1:7b"):
    base_url = "http://127.0.0.1:11434/api"
    url = f"{base_url}/generate"
    headers = {"Content-Type": "application/json"}
    data = {"model":model,"prompt":prompt,"stream":False}
    response= requests.post(url, json=data, headers=headers)

    return response.json().get("response","")








# chat_response = generate_chat_completion(messages,"deepseek-r1:7b")
#
# print(chat_response)

# Press the green button in the gutter to run the script.
# if __name__ == '__main__':
# print(generate_completion_stream("解释一下证券营销"))
# print(generate_completion("解释一下证券营销"))

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
#

#
# result = ""
# import json
#
# for line in response.iter_lines():
#     if line:
#         t = json.loads(line.decode("utf-8"))
#         if not t.get("done"):
#             result += t.get("response")
# print(result)
#

def clean_text(text):
    # 移除特定的非法字符
    # text = re.sub(r'[^\x20-\x7E]+', '', text)  # 只保留可打印的 ASCII 字符
    # 替换多个空格
    return re.sub(r'\s+', '', text).strip()

import re
# txt=re.sub(r'\s+', '', "你 好 ？").strip()

txt=clean_text("你 好 ？\n 难   受")
print(txt)

