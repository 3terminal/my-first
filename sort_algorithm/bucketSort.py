from insertionSort import insertionsort
from randomList import getrandomlist


def bucket_sort(input_list):
    # 在列表中找到最大值并使用列表的长度来确定列表中的哪个值进入哪个桶
    max_value = max(input_list)
    size = max_value / len(input_list)

    # 创建 n 个空桶，其中 n 等于输入列表的长度
    buckets_list = []
    for x in range(len(input_list)):
        buckets_list.append([])

        # 根据大小将列表元素放入不同的桶中
    for i in range(len(input_list)):
        j = int(input_list[i] / size)
        if j != len(input_list):
            buckets_list[j].append(input_list[i])
        else:
            buckets_list[len(input_list) - 1].append(input_list[i])

    # 桶内数据排序,由于每块元素不多，一般使用插入排序。
    for z in range(len(input_list)):
        insertionsort(buckets_list[z])

    # 将所有桶中元素(此时有序元素)连接到一个列表中
    final_output = []
    for x in range(len(input_list)):
        final_output = final_output + buckets_list[x]
    return final_output


if __name__ == '__main__':
    arr = [9.8, 0.6, 10.1, 1.9, 3.07, 3.04, 5.0, 8.0, 4.8, 7.68]
    list_ = getrandomlist(20)
    print(list_)
    out_put = bucket_sort(list_)
    print("Sorted array: ", out_put)

