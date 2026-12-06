# -*- coding:utf-8 -*-

"""
@Author: hss
@Date: 2026-12-06
@Description:
位运算符
加解密
"""

#按位与运算符（&）
print("12&8 =", 12&8)
#按位或运算符（|）
print("4|8 =", 4|8)
#按位异或运算符（^）
print("31^22 =", 31^22)
#按位取反运算符（~）
print("~123 = ", ~123)

#密码
password = 87654321
key = 7
#print("\n原始密码为：", password)
print("原始密码为：", password)
password = password << key
print("加密后：", password)
password = password >> key
print("解密后：", password)