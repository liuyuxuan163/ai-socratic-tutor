# Python 数据结构：列表、元组、字典、集合

## 列表（list）

可变的有序序列：

```python
fruits = ["苹果", "香蕉", "橘子"]
fruits.append("葡萄")       # 末尾添加
fruits.insert(1, "草莓")    # 指定位置插入
fruits.remove("香蕉")       # 删除元素
popped = fruits.pop()       # 弹出末尾元素
print(fruits[0])            # 索引访问
print(fruits[-1])           # 负索引：倒数第一个
print(len(fruits))          # 列表长度
```

列表切片：

```python
nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(nums[2:5])     # [2, 3, 4]
print(nums[:3])      # [0, 1, 2]
print(nums[5:])      # [5, 6, 7, 8, 9]
print(nums[::2])     # [0, 2, 4, 6, 8]
print(nums[::-1])    # 反转：[9, 8, ..., 0]
```

## 元组（tuple）

不可变的有序序列：

```python
point = (3, 4)
x, y = point         # 解包
print(x, y)          # 3 4

# 单元素元组需要逗号
single = (1,)
```

## 字典（dict）

键值对映射：

```python
student = {
    "name": "小明",
    "age": 18,
    "scores": [90, 85, 95]
}

print(student["name"])          # 小明
print(student.get("grade", "无")) # get 方法，键不存在时返回默认值
student["grade"] = "A"          # 添加新键值对

for key, value in student.items():
    print(f"{key}: {value}")
```

## 集合（set）

无序、不重复的元素集合：

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # 并集: {1,2,3,4,5,6}
print(a & b)   # 交集: {3,4}
print(a - b)   # 差集: {1,2}
```

## 列表 vs 元组 vs 集合 vs 字典

| 类型 | 可变 | 有序 | 重复 | 适用场景 |
|---|---|---|---|---|
| list | 是 | 是 | 允许 | 需要频繁增删改的有序数据 |
| tuple | 否 | 是 | 允许 | 固定不变的数据（坐标、配置） |
| set | 是 | 否 | 不允许 | 去重、集合运算 |
| dict | 是 | 3.7+有序 | 键唯一 | 键值映射、快速查找 |

## 浅拷贝与深拷贝

```python
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)    # 只拷贝外层
deep = copy.deepcopy(original)   # 完全独立拷贝

shallow[0][0] = 99  # 会影响 original
deep[0][0] = 99     # 不影响 original
```
