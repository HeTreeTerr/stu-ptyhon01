# -*- coding:utf-8 -*-

"""
@Author: hss
@Date: 2026-11-21
@Description:
写入内容到指定文件
"""

#打开文件
fp = open(r'E:\data\tmp\mot.txt','a+',encoding='utf-8')

#输出到指定文件中
#多次执行是追加，不是覆盖
print('命运给予我们的不是失望之酒，而是机会之杯',file=fp)

#关闭文件
fp.close()