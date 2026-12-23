#插入排序
def insertsort(ilist):
    if len(ilist) <= 1:
        return ilist
    for right in range(1,len(ilist)):
        target = ilist[right]
        for left in range(0,right):
            if ilist[left] > target:
                ilist[left+1:right+1] = ilist[left:right]
                ilist[left] = target
                break #这里不要忘记
        return ilist

#归并排序
def mergesort(mlist):
    if len(mlist) <= 1:
        return mlist
    middle = len(mlist)//2
    left,right = mlist[:middle],mlist[middle:]
    return mergelist(mergesort(left),mergesort(right))


def mergelist(left,right):
    flist = []
    while left and right:
        if left[0] > right[0]:
            flist.append(right.pop(0))
        else:
            flist.append(left.pop(0))

    while left:
        flist.append(left.pop(0))

    while right:
        flist.append(right.pop(0))
