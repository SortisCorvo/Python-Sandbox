from openpyxl import Workbook, load_workbook
from openpyxl.styles import PatternFill
from openpyxl.styles import Alignment
from collections import defaultdict
import re
import os

PATH = "账本.xlsx"
#在环境中添加已有文件

CATEGORIES = ['饮食', '生活', '数码', '出行', '医疗', '社交', '杂项', '学习']   #分类顺序

DETAIL_HEADER = ['日期', '时间', '描述', '类型', '支出', '收入']   #流水详细表头
DAY_TOTAL_HEADER = ['日期', '总支出', '总收入'] + CATEGORIES   #日汇总表头

HEADERCOLOR = PatternFill (fill_type = "solid", fgColor = "EBF1DE")
#给表头添加底纹,fgColor(前景色) 是给花纹上色,bgColor(背景色) 是给底纹上色(花纹还是黑色)
#fgColor(前景色) 在纯色填充的情况下把 bgColor(背景色) 完全覆盖了
#(可选)solid 表示 纯色填充
INCOMECOLOR = PatternFill (fill_type = "solid", fgColor = "DDEBF7")
#收入背景样式
CENTER = Alignment (horizontal = "center", vertical = "center")
#居中格式设置

#==========================================================定义函数


#==========================================================环境检查并创建

if os.path.exists (PATH):   #检查路径是否真的存在
    #如果存在,打开本地文件
    ExBook = load_workbook (PATH)   #根据路径获得工作表

    #按名字取那张 Sheet
    Exsheet1 = ExBook["流水详情"]
    Exsheet2 = ExBook["日汇总"]

else:   #如果路径不存在,则创建
    ExBook = Workbook ()   #Creat a new workbook

    Exsheet1 = ExBook.active
    #Get a Sheet
    #Define is 0, you need change the number if you want to creat two or more
    
    Exsheet2 = ExBook.create_sheet ("日汇总", 1)
    #Creat the second sheet named 记账
    #If you use -1, The -1 means "insert at the penultimate position"
    
    #Also can name your sheet:
    Exsheet1.title = "流水详情"

    #(英文注释好难啊)创建表头
    #Add datas on the finally line
    Exsheet1.append (DETAIL_HEADER)

    for cell in Exsheet1[1]:   #Exsheet1[1] 就是第一行的所有单元格
        #cell 就是一个单元格,openpyxl 的样式是按单元格添加的,因此需要循环
        cell.fill = HEADERCOLOR   #fill 填充
        cell.alignment = CENTER   #格式设置

    #给每日汇总写入表头
    Exsheet2.append (DAY_TOTAL_HEADER)
    for cell in Exsheet2[1]:
        cell.fill = HEADERCOLOR
        cell.alignment = CENTER

#==========================================================获得数据以及处理

#Get datas
kind = None

date = input ("日期(yyyy.mm.dd): ").strip ()
time = input ("时间: ")
description = input ("描述: ")

#传入类型
type = input ('类型(输入 help 列出所有类型,收入全部归在"收入"下): ')
if not type.strip ():
    type = None
if type.strip () == "help":
    print (CATEGORIES)
    type = input ("类型:").strip ()

amount = input ("支出(没有就回车跳过): ")
if not amount.strip ():
    expend = 0.0
else:
    expend = float (amount)
    kind = "支出"

amount = input ("收入(没有就回车跳过): ")
if not amount.strip ():
    revenue = 0.0
else:
    revenue = float (amount)
    kind = "收入"

dataline = [date, time, description, type, expend, revenue]
#一行里要写入的东西

#==================写入Sheet1

Exsheet1.append (dataline)   #追加写入
for cell in Exsheet1[Exsheet1.max_row]:
        cell.alignment = CENTER

#如果这行是收入,就添加蓝色底纹
if kind == "收入":
    for cell in Exsheet1[Exsheet1.max_row]:
        cell.fill = INCOMECOLOR

#==========================================================日总结模块
#先汇总一天的流水
daily = defaultdict (lambda:
#用来存储从一行里存储的数据
#defaultdict 扩展了普通字典,它在访问不存在的键的时候,自动调用工厂函数 (这里是个 lambda,返回一个字典字面量) 创建默认值
{
    "总支出": 0.0,
    "总收入": 0.0,
    "分类": defaultdict (float)   #嵌套默认字典,缺少键时给 0.0
})
#要注意的是,这里并没有创建任何 daily 下一级的键,只是给了个模板,因此每访问一个新的日期,就能自动得到一个如下的结构:

#这里是一个嵌套结构,有一个叫 daily 的字典
# daily   一个 defaultdict 字典, 访问不存在的键时会自动创造一个
#  |—— 7月1日   一个普通字典(访问不存在的键会报错),是 daily[7月1日] 中存着的值
#        |       "7月1日"字符串是个键，这个键对应的字典没有名字
#        |—— "总支出": 0.0   一个键值对
#        |—— "总收入": 0.0   一个键值对
#        |—— "分类"   一个嵌套的 defaultdict 字典,访问 "分类" 中不存在的键会自动创造
#              |—— "type": 0.0   一个键值对

#测试输出
#print (revenue)

#循环从日流水取出数据并汇总
for row in Exsheet1.iter_rows (min_row = 2, values_only = True):
    # min_row = 2 跳过表头， values_only = True 时，iter_rows () 只返回单元格的原始值,而不包括其他元数据

    date, time, description, type, expend, revenue = row   #序列解包，将可迭代对象依次绑定到名字上
    # 日期 时间 描述 类型 支出 收入

    # defaultdict 将 date 设为键
    # 注意: daily 是一个 defaultdict,遇到新建会自动补全,但是 daily[date] 只是普通字典
    daily[date]["总支出"] += expend
    daily[date]["总收入"] += revenue
    daily[date]["分类"][type] += expend

#测试输出 
#print (daily[date]["总收入"])

#==================写入Sheet2

#循环写入 Sheet
#循环拿到数据 —— 

#先拿到数据
for date in sorted (daily):
    #python 遍历字典只会拿到键, 按键遍历取出值, 赋给 date
    #sorted 对所有可迭代对象进行排序操作, 这里直接得到了排好序的键列表

    d = daily[date]
    #取当天的小字典(为了后面少写几遍完整内容)

    #拼接列表
    dataline = [date, d["总支出"], d['总收入']] + [d["分类"].get (c, 0) for c in CATEGORIES]
    #get 字典方法, (键, 找不到时返回什么) 这里要查找的键是 c, c 是从 CATEGORIES 里面抽出来的键
    #日期 总支出 总收入 各项分类 结余

#==================检查是否有重合的项，覆写或者写入新的一行

for row in Exsheet2.iter_rows (min_row = 2):   #遍历
    #当没有写 values_only = True 时,返回 cell 对象, cell.value = 单元格的值, cell.row = 单元格所在的行号
    # row = 当前行

    cell = row[0]   #用 cell 对象储存日期所在的单元格

    if cell.value == date:   #如果有重复的日期

        #遍历写入这一行
        for col, value in enumerate (dataline, start = 1):
        # enumrate 边遍历边编号，每次给出一个 （编号，元素） 的元素，在 for 里面直接写两个变量，可以自动把元祖拆开
        # start + 1 是必须的，因为 openpyxl 的 cell 的坐标是从 1 开始算的
            Exsheet2.cell (row = cell.row, column = col, value = value)
            cell.alignment = CENTER   #顺便设置格式
else:
    #如果没有重复的日期，就直接写入
    Exsheet2.append (dataline)   #追加写入
    for cell in Exsheet2[Exsheet2.max_row]:
        cell.alignment = CENTER

#==========================================================保存
#Save and creat a file in your computer
ExBook.save ("账本.xlsx")