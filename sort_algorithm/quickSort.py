"""
快速排序
"""
from algorithm.sort_algorithm.randomlist import getrandomlist


def quicksort(qlist):
    less = [] #小于基准元素的放在这里
    equal = []#等于基准元素的放在这里
    big = []#大于基准元素的放在这里

    if len(qlist) > 1:
        last = qlist[len(qlist)-1] #选取最后一个数为基准元素
        for x in qlist:
            if x > last:
                big.append(x)
            elif x == last:
                equal.append(x)
            elif x < last:
                less.append(x)
        return quicksort(less) + equal + quicksort(big) #将三部分进行拼接
    else:
        return qlist

if __name__ == "__main__":
    list_ = getrandomlist(10)
    print(list_)
    print(quicksort(list_))