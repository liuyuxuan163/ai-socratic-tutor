# Python 进阶：装饰器、生成器、上下文管理器、异常处理

## 装饰器（Decorator）

在不修改原函数代码的情况下增加功能：

```python
def timer(func):
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        print(f"耗时: {time.time() - start:.4f}秒")
        return result
    return wrapper

@timer
def slow_function():
    return sum(range(1000000))
```

`@timer` 等价于 `slow_function = timer(slow_function)`。

## 生成器（Generator）

用 `yield` 逐个产生值，节省内存：

```python
def count_up_to(n):
    i = 0
    while i < n:
        yield i
        i += 1

for num in count_up_to(5):
    print(num)  # 0, 1, 2, 3, 4

# 生成器表达式（类似列表推导式）
squares = (x**2 for x in range(10))
print(list(squares))
```

生成器**一次性**，遍历完后不能重复使用。

## 上下文管理器（with 语句）

自动管理资源的获取和释放：

```python
# 文件操作
with open("file.txt", "r") as f:
    content = f.read()
# 文件自动关闭，无需手动 f.close()

# 自定义上下文管理器
class ManagedResource:
    def __enter__(self):
        print("获取资源")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("释放资源")
```

## 异常处理

```python
try:
    num = int(input("输入一个数字: "))
    result = 10 / num
except ValueError:
    print("请输入有效的数字")
except ZeroDivisionError:
    print("不能除以零")
else:
    print(f"结果是: {result}")
finally:
    print("无论如何都会执行")
```

最佳实践：只捕获你预期会发生的异常类型，不要用裸 `except:`。

## 模块与包

```python
# 导入整个模块
import math
print(math.sqrt(16))

# 导入特定函数
from random import randint, choice
print(randint(1, 10))

# 导入自定义模块
from mypackage import mymodule
```

`__name__` 变量可以判断模块是直接运行还是被导入：

```python
if __name__ == "__main__":
    print("这个文件是直接运行的")
```

## 常用内置函数

| 函数 | 作用 |
|---|---|
| `len()` | 获取长度 |
| `type()` | 获取类型 |
| `range()` | 生成整数序列 |
| `enumerate()` | 带索引遍历 |
| `zip()` | 并行遍历多个序列 |
| `sorted()` | 排序 |
| `map()` | 批量处理 |
| `filter()` | 过滤 |
| `isinstance()` | 类型检查 |
