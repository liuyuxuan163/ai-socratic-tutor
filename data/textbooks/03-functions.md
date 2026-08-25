# Python 函数：定义、参数、作用域

## 函数定义

用 `def` 关键字定义函数：

```python
def greet(name):
    """向指定的人打招呼"""    # 文档字符串（docstring）
    return f"你好, {name}!"

message = greet("小明")
print(message)  # 你好, 小明!
```

## 参数类型

```python
# 默认参数
def power(base, exp=2):
    return base ** exp

print(power(3))      # 9 (3的平方)
print(power(3, 3))   # 27 (3的立方)

# 关键字参数
def introduce(name, age, city):
    print(f"{name}今年{age}岁,来自{city}")

introduce(city="北京", name="小红", age=18)

# 可变参数 *args
def sum_all(*numbers):
    return sum(numbers)

print(sum_all(1, 2, 3, 4))  # 10

# 关键字可变参数 **kwargs
def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")
```

## 返回值

函数可以返回多个值（实际上是元组）：

```python
def min_max(lst):
    return min(lst), max(lst)

low, high = min_max([3, 1, 4, 1, 5])
print(low, high)  # 1 5
```

没有 `return` 语句的函数返回 `None`。

## 变量作用域

```python
x = 10  # 全局变量

def my_func():
    x = 5  # 局部变量，不影响全局
    print(f"函数内: {x}")

my_func()     # 函数内: 5
print(x)      # 10

# 使用 global 声明
def change_global():
    global x
    x = 20

change_global()
print(x)  # 20
```

## 匿名函数（lambda）

```python
square = lambda x: x ** 2
print(square(5))  # 25

# 常用在排序中
students = [("小明", 90), ("小红", 85), ("小刚", 95)]
students.sort(key=lambda s: s[1])  # 按成绩排序
```

## 递归函数

函数调用自身：

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120
```

递归必须有**终止条件**，否则会导致无限递归和栈溢出。

## 高阶函数

函数可以作为参数传递：

```python
def apply_twice(func, value):
    return func(func(value))

def add_one(x):
    return x + 1

print(apply_twice(add_one, 5))  # 7
```

`map()`、`filter()`、`sorted()` 都接受函数作为参数。
