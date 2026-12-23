"""
冒泡排序
"""
'''
# 先找出最小的，放在头部
from algorithm.randomlist import getrandomlist


def bubblesort(tlist):
    if len(tlist) <= 1: #列表中数据小于等于1个时无需排序，输出数组即可
        return tlist
    for i in range(1,len(tlist)): #一共要进行n-1轮比较（交换）
        for j in range(len(tlist)-1,i-1,-1):#从最后开始比较，每轮比较结束减少一个元素
            if tlist[j-1] > tlist[j]:#比较相邻两个数的大小
                tlist[j-1],tlist[j] = tlist[j],tlist[j-1]#相邻两个数交换位置
    return tlist

if __name__ == "__main__":
    list_ = getrandomlist(10)#获取随机大小的10个元素
    print(list_)#打印
    print(bubblesort(list_))#冒泡排序
'''
from algorithm.sort_algorithm.randomlist import getrandomlist

def bubblesort(blist):
    if len(blist) <= 1:
        return blist
    for i in range(0,len(blist)):
        for j in range(i,len(blist),1):
            if blist[j-1] >= blist[j]:
                blist[j-1],blist[j] = blist[j],blist[j-1]
    return blist

if __name__ == "__main__":
    list_ = getrandomlist(10)#获取随机大小的10个元素
    print(list_)#打印
    print(bubblesort(list_))#冒泡排序