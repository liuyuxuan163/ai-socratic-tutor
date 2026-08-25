# Python 控制流：条件判断与循环

## if-elif-else 条件判断

```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"

print(f"成绩等级: {grade}")
```

条件判断从上到下执行，遇到第一个 `True` 的条件就执行对应分支。

## for 循环

`for` 循环用于遍历任何可迭代对象：

```python
# 遍历 range
for i in range(5):           # 0, 1, 2, 3, 4
    print(i)

# 遍历列表
fruits = ["苹果", "香蕉", "橘子"]
for fruit in fruits:
    print(f"我喜欢吃{fruit}")

# 遍历字典
scores = {"小明": 90, "小红": 85}
for name, score in scores.items():
    print(f"{name}: {score}分")

# 带索引遍历
for i, fruit in enumerate(fruits):
    print(f"第{i+1}个水果是{fruit}")
```

`range(start, stop, step)` 生成整数序列：

```python
range(5)       # 0, 1, 2, 3, 4
range(1, 6)    # 1, 2, 3, 4, 5
range(0, 10, 2) # 0, 2, 4, 6, 8
```

## break 和 continue

- `break`: 立即终止整个循环
- `continue`: 跳过当前迭代，进入下一次

```python
for i in range(10):
    if i == 3:
        continue   # 跳过 3
    if i == 7:
        break      # 到 7 就停止
    print(i)       # 输出: 0, 1, 2, 4, 5, 6
```

## while 循环

当条件为 True 时持续执行：

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

注意不要写成死循环——确保循环条件最终会变成 False。

## 嵌套循环

```python
for i in range(3):
    for j in range(3):
        print(f"({i},{j})", end=" ")
    print()  # 换行
```

外层循环每执行一次，内层循环完整执行一轮。

## 列表推导式

```python
squares = [x**2 for x in range(10)]       # [0, 1, 4, 9, ..., 81]
evens = [x for x in range(20) if x % 2 == 0]  # 偶数
```

列表推导式是 Python 特有的简洁写法，比手动 for 循环更高效。
