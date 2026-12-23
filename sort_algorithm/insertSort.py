"""
插入排序
"""
from algorithm.sort_algorithm.randomlist import getrandomlist


def insertSort(ilist):
    if len(ilist) <= 1:
        return ilist
    for right in range(1,len(ilist)):
        target = ilist[right]
        for left in range(0,right):
            if target < ilist[left]:
                ilist[left+1:right+1] = ilist[left:right] #使用Python切片赋值,切片的右边界是不包含的
                ilist[left] = target
                break #注意：这里没有break的话，内层循环会一直进行下去，直至if不符合，因为target的值不一定是最大的
    return ilist

if __name__ == "__main__":
    list_ = getrandomlist(10)
    print(list_)
    print(insertSort(list_))

