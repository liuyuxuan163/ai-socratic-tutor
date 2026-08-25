# Python 基础：变量、数据类型、基本操作

## 变量和赋值

Python 中的变量不需要声明类型，直接赋值即可创建：

```python
name = "Alice"       # 字符串
age = 25             # 整数
height = 1.75        # 浮点数
is_student = True    # 布尔值
```

变量名区分大小写，`name` 和 `Name` 是不同的变量。

## 基本数据类型

| 类型 | 示例 | 说明 |
|---|---|---|
| `int` | `42` | 整数 |
| `float` | `3.14` | 浮点数 |
| `str` | `"hello"` | 字符串 |
| `bool` | `True` | 布尔值 |
| `NoneType` | `None` | 空值 |

## 字符串操作

```python
s = "Hello, Python"
print(len(s))          # 长度: 13
print(s[0])            # 索引: H
print(s[7:13])         # 切片: Python
print(s.lower())       # 小写: hello, python
print(s.split(","))    # 分割: ['Hello', ' Python']
```

字符串是**不可变**的，所有操作都返回新字符串。

## 输入输出

```python
name = input("请输入你的名字: ")
print(f"你好, {name}!")
```

f-string 是 Python 3.6+ 推荐的字符串格式化方式。

## 类型转换

```python
age_str = "25"
age_int = int(age_str)     # "25" -> 25
pi_str = str(3.14159)      # 3.14159 -> "3.14159"
```
