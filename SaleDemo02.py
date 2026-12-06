# -*- coding:utf-8 -*-

"""
@Author: hss
@Date: 2026-12-06
@Description:
面包店打折示例
"""

print("面包店正在打折，活动进行中...")
#输入
strWeek = input("请输入中文星期（如星期一）：")
intTime = int(input("请输入时间中的小时（范围：0~23）:"))

#判断是否满足活动参与条件（使用了 if 条件语句）
if (strWeek == "星期二" and (intTime >= 19 and intTime <= 20)) \
    or (strWeek == "星期六" and (intTime >= 17 and intTime <= 18)):
    print("恭喜您，获得了折扣活动参与资格，尽情选购吧！")
else:
    print("对不起，您来晚了一步，期待下次活动...")