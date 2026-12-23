def count_sort(arr):
    max_element = int(max(arr))
    min_element = int(min(arr))
    range_of_elements = max_element - min_element + 1#为什么要加 1？因为从 1 到 8，包括两端，一共有 8 个整数
    # 创建count_arr 用于计数 创建 output_arr 用于保存结果
    count_arr = [0 for _ in range(range_of_elements)]
    output_arr = [0 for _ in range(len(arr))]

    # 统计每个数值出现的次数
    for i in range(0, len(arr)):
        count_arr[arr[i]-min_element] += 1  #因为列表索引从 0 开始，而原数组中的最小值为 1，所以需要进行索引转换。

    # 对count_arr[i] 累积求和, 就是排序后的位置
    for i in range(1, len(count_arr)):
        count_arr[i] += count_arr[i-1]#累加结果就是该数值在排序后最后一次出现的位置（从 1 开始计数）。

    # 从计数数组中取出每个数值的有序位置, 构建有序数组
    for i in range(len(arr)-1, -1, -1):
        temp = arr[i] - min_element
        temp_ = count_arr[temp]
        output_arr[temp_- 1] = arr[i]
        count_arr[arr[i] - min_element] -= 1

    # 将结果copy回到原数组
    for i in range(0, len(arr)):
        arr[i] = output_arr[i]

    return arr


if __name__ == '__main__':
    arr = [4,2,2,8,3,3,1]
    ans = count_sort(arr)
    print("Sorted character array is " + str(ans))