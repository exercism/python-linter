"""这个文件用于实现基本的数组操作"""

def append(list1, list2):
    """将 list2 的所有元素追加到 list1 后"""
    result = [0 for _ in range(length(list1) + length(list2))]
    for index in range(length(list1)):
        result[index] = list1[index]
    for index in range(length(list2)):
        result[index + length(list1)] = list2[index]
    return result


def concat(lists):
    """合并所有子列表，包含无限深度的嵌套"""
    result = []
    for item in lists:
        """如果这个元素本身也是一个列表(判断是不是 list 类型)"""
            # 递归：继续往下钻，把深层的结果接过来
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)
    return result

def filter(function, list):
    """保留满足 function 条件为 True 的元素"""
    result = []
    for item in list:
        if function(item):
            result.append(item)
    return result


def length(list):
    """计算列表长度（不能用 len）"""
    count = 0
    for item in list:
        count += 1
    return count


def map(function, list):
    """对每个元素应用 function，返回新列表"""
    new_list = []
    for item in list:
        new_list.append(function(item))
    return new_list


def foldl(function, list, initial):
    """从左到右折叠（累加器在左边）"""
    acc = initial
    for item in list:
        acc = function(acc, item)
    return acc


def foldr(function, list, initial):
    """从右到左折叠（累加器在右边）"""
    acc = initial
    for i in range(length(list) - 1, -1, -1):
        item = list[i]
        acc = function(acc, item)
    return acc


def reverse(list):
    """反转列表"""
    result = []
    for item in list:
        result.insert(0, item)
    return result