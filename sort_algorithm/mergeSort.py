"""
归并排序
"""
from algorithm.sort_algorithm.randomlist import getrandomlist


def mergesort(mlist):#拆分
    if len(mlist) <= 1:
        return mlist
    middle = len(mlist) // 2
    left,right = mlist[0:middle],mlist[middle:]
    return mergelist(mergesort(left),mergesort(right))

def mergelist(left,right):#合并排序
    flist = []
    while left and right:
        if left[0] >= right[0]:
            flist.append(right.pop(0))#pop() 函数用于移除列表中的一个元素（默认最后一个元素），并且返回该元素的值。
        else:
            flist.append(left.pop(0))
    while left:
        flist.append(left.pop(0))
    while right:
        flist.append(right.pop(0))
    return flist

list_ = getrandomlist(10)
print(list_)
print(mergesort(list_))