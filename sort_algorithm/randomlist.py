"""
生成随机列表
"""
import random


def getrandomlist(n):
    #返回一个长度为n的列表，其中数据范围在[0,1000)
    tlist = []
    for i in range(n):
        tlist.append(random.randrange(1000))
    return tlist

if __name__ == "__main__":
    tlist = getrandomlist(10)
    print(tlist)