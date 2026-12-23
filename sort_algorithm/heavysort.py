from randomList import getrandomlist


def heapify(arr, n, i):
    largest = i  # 初始化根节点
    l = 2 * i + 1  # left = 2*i + 1
    r = 2 * i + 2  # right = 2*i + 2

    # 查看 l 是否越界, 并且 l的值是否大于root
    if l < n and arr[largest] < arr[l]:
        largest = l

    # 查看 r 是否越界, 并且 R的值是否大于root
    if r < n and arr[largest] < arr[r]:
        largest = r

    # 如果l 或 r 叶子节点的值比跟节点大, 交换两个元素
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]  # swap

        # Heapify the root.
        heapify(arr, n, largest)


def heapSort(arr):
    n = len(arr)

    # 构建最大堆
    for i in range(n // 2 - 1, -1, -1):
        print(i)
        heapify(arr, n, i)

    # 从堆中抽取元素
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # swap
        heapify(arr, i, 0)


if __name__ == '__main__':
    # Driver code
    arr = [12, 11, 13, 5, 6, 7]
    arr = getrandomlist(20)
    heapSort(arr)
    n = len(arr)
    print("Sorted array is")
    for i in range(n):
        print("%d" % arr[i]),

