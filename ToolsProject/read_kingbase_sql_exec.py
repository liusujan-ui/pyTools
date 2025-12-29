import psycopg2
from pathlib import Path

# 数据库连接参数
host = '47.99.155.224'
port = '54321'
server = '47.99.155.224:54321'
user = 'system'
password = '123456'
database = 'test'

# 打开文件读取文件sql
def file_2_sql(file_name):
    path=Path(file_name)
    content=path.read_text()
    return content


def kingBase_insert(sql,host,port,user,password,database):
    print("start")
    # 连接到数据库
    conn = psycopg2.connect(host=host,port=port,user=user, password=password, database=database)
    # 创建cursor对象
    cursor = conn.cursor()
    print("ok===="+sql)
    # 执行SQL查询
    cursor.execute(str(sql.strip()))
    print(":======")
    # 获取查询结果
    # rows = cursor.fetchall()
    # for row in rows:
    #     print(row)

    # 插入数据
    conn.commit()
    # 关闭cursor和连接
    cursor.close()
    conn.close()

def kingBase_select(sql,host,port,user,password,database):
    result=[]
    print("start")
    # 连接到数据库
    conn = psycopg2.connect(host=host,port=port,user=user, password=password, database=database)
    # 创建cursor对象
    cursor = conn.cursor()
    print("ok===="+sql)
    # 执行SQL查询
    cursor.execute(str(sql.strip()))
    print(":======")
    # 获取查询结果
    rows = cursor.fetchall()
    for row in rows:
        result.append(row)
     # 关闭cursor和连接
    cursor.close()
    conn.close()
    return result


# sql = file_2_sql('C:\\Users\\X1C\\Desktop\\test.sql')

sql="select * from mytest;"
# 查询出数据
res=kingBase_select(sql.strip(),host,port,user,password,database)

# 拼接好相关sql
out=""
for re in res:
    temp="insert into mytest values"+str(re)+";";
    out+=temp

# 一次性插入数据库
kingBase_insert(out,host,port,user,password,database)
