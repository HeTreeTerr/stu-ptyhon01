# -*- coding:utf-8 -*-

"""
@Author: hss
@Date: 2026-12-08
@Description:
判断是否是闰年
"""

#输入年份
year = int(input("请输入一个年份："))


#四年一闰
if year % 4 == 0:
    if year % 100 == 0:
        #四百年再闰
        if year % 400 == 0:
            print(year,"年是闰年")
        else:
            print(year,"年不是闰年")
    #百年不闰
    else:
        print(year,"年是闰年")
else:
    print(year,"年不是闰年")


# #判断是否是闰年
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print(f"{year}年是闰年")
# else:
#     print(f"{year}年不是闰年")