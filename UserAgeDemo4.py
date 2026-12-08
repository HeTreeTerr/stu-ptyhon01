# -*- coding:utf-8 -*-

"""
@Author: hss
@Date: 2026-12-08
@Description:
根据年龄判断人生阶段
"""

#输入年龄
your_age = int(input("请输入您的年龄："))
if your_age <= 18:
    #如果小于等于18，则输出提示信息
    print("少年不知愁滋味！")
elif 18 < your_age <= 30:
    #如果大于18且小于等于30，则输出提示信息
    print("青年时期，意气风发！")
elif 30 < your_age <= 50:
    #如果大于30且小于等于50，则输出提示信息
    print("您现在的阶段正是人生的黄金阶段！")
else:
    print("最美不过夕阳红！")