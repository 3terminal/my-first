"""
选择排序
"""
from algorithm.sort_algorithm.randomlist import getrandomlist


def selectionSort(tlist):
    if len(tlist) <= 1:
        return tlist
    for i in range(0,len(tlist)-1): #比较n-1轮
        if tlist[i] != min(tlist[i:]):#使用min最小值找到 剩余的序列 中最小的数值
            minindex = tlist[i:].index(min(tlist[i:]))+i #minindex是指最小数的下标，由于是切片的序列，所以要加上i，已返回原序列这个数的下标
            tlist[i],tlist[minindex] = tlist[minindex],tlist[i]#当前数与最小数换位
    return tlist

if __name__ == "__main__":
    list_ = getrandomlist(10)
    print(list_)
    print(selectionSort(list_))