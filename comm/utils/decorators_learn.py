import asyncio
import logging
import time
import functools

import requests


def fun_time(func) :
    @functools.wraps(func)
    def wrap(*args, **kwargs) :
        before_time = time.time()
        response = func(*args, **kwargs)
        after_time = time.time()
        cost_time = after_time - before_time
        return response, cost_time

    return wrap


# def fun_time(func) :  #标准装饰器计时写法
#     @functools.wraps(func)
#     def wrap(*args, **kwargs) :
#         before_time = time.time()
#         response = func(*args, **kwargs)
#         after_time = time.time()
#         print(f"接口耗时: {after_time - before_time:.2f}s")
#         return response
#     return wrap


@fun_time  # ff = fun_time(ff)
def ff(*args, **kwargs) :
    print("run ff args={}, kwargs={}".format(args, kwargs))
    time.sleep(1)


# ff(1, {'k' : 'v'})    # 错误，**kwargs应该是关键字参数，字典还是一个展位参数
cost_time, response = ff(1, k='v')
print(f"ff, cost_time:{cost_time}, response:{response}")


@fun_time  # f1 = fun_time(f1)
def f1(*args, **kwargs) :
    return "run ff args={}, kwargs={}".format(args, kwargs)


cost_time, response = f1(1, k='v')
print(f"f1, cost_time:{cost_time}, response:{response}")

# ff(1, **{'k' : 'v'})

# print(**{'k' : 'v'})    # 解包后相当于执行print(k='v')，所以报错没有k参数，print(1, 2, 3, **{'sep': '-'})正确，sep是print的参数


# 题目： 写一个装饰器，支持指定单位（秒/毫秒）。
print('分割线'.center(80, '='))


def fun_unit(unit='s') :
    def fun_time(func) :  # 标准装饰器计时写法
        @functools.wraps(func)
        def wrap(*args, **kwargs) :
            before_time = time.time()
            response = func(*args, **kwargs)
            after_time = time.time()
            cost_time = (after_time - before_time) * (1000 if unit == 'ms' else 1)
            print(
                f"{func.__name__}耗时:{cost_time:.2f}{unit}")

            # print(
            #     f"{func.__name__}耗时:{after_time - before_time:.2f}s" if unit == 's' else f"{func.__name__}耗时:{(after_time - before_time) * 1000:.2f}ms")
            return response

        return wrap

    return fun_time


@fun_unit('s')  # f1 = fun_time(f1)
def f1(*args, **kwargs) :
    time.sleep(1)
    return "run f1 args={}, kwargs={}".format(args, kwargs)


response = f1(1, k='v')
print(f"response:{response}")


@fun_unit('ms')
def f2(*args, **kwargs) :
    time.sleep(1)
    return "run f2 args={}, kwargs={}".format(args, kwargs)


response = f2(1, k='v')
print(f"response:{response}")

# 统计多次运行的平均时间
print('分割线'.center(80, '='))


def fun_unit(n=1) :
    def fun_time(func) :  # 标准装饰器计时写法
        @functools.wraps(func)
        def wrap(*args, **kwargs) :
            response = []
            cost_time = 0
            for i in range(3) :
                before_time = time.time()
                res = func(*args, **kwargs)
                response.append(res)
                after_time = time.time()
                cost_time += after_time - before_time

            print(
                f"{func.__name__}执行{n}次平均耗时:{cost_time / n:.4f}")

            # print(
            #     f"{func.__name__}耗时:{after_time - before_time:.2f}s" if unit == 's' else f"{func.__name__}耗时:{(after_time - before_time) * 1000:.2f}ms")
            return response

        return wrap

    return fun_time


@fun_unit(3)  # f1 = fun_time(f1)
def f1(*args, **kwargs) :
    time.sleep(1)
    return "run f1 args={}, kwargs={}".format(args, kwargs)


response = f1(1, k='v')
print(f"response:{response}")

print('分割线'.center(80, '='))


# 4. 带日志输出 题目： 写一个装饰器，把耗时写入日志文件。
def fun_log(logpath) :
    def fun_t(func) :
        def warpper(*args, **kwargs) :
            start_time = time.time()
            func(*args, **kwargs)
            spend_time = time.time() - start_time
            with open(logpath, 'w') as f :
                f.write(f"{func.__name__} spend {spend_time:.2f}s, {func.__doc__}")

        return warpper

    return fun_t


@fun_log('/Users/yanxiaodong/PycharmProjects/httpTesting/log/ttt.txt')
def ttest(a, b) :
    """
    :param a:
    :param b:
    :return:
    """
    print(f"log test : a = {a}, b = {b}")
    time.sleep(1)


ttest('hello', 'python')

print('分割线'.center(80, '='))


# 异步函数的计时,多组参数

def async_time_it(func) :
    async def warpper(*args, **kwargs) :
        start_time = time.time()
        result = await func(*args, **kwargs)
        spend_time = time.time() - start_time
        print(f"spend_time : {spend_time}")
        return result

    return warpper


@async_time_it
async def async_task(a, b) :
    await asyncio.sleep(3)
    return f"log test : a = {a}, b = {b}"


# result = asyncio.run(async_task('a', 'b'))
# # asyncio.run() 会运行一个 协程对象（这里是 async_task('a', 'b')），直到它执行完毕。它会返回这个协程的返回值。
# print(result)

async def main() :
    params_list = [('a', 'b'), ('c', 'd')]
    tasks = [async_task(a, b) for a, b in params_list]
    results = await asyncio.gather(*tasks)
    for i, result in enumerate(results) :
        print(f"结果 {i + 1}: {result}")


asyncio.run(main())
print("".center(80, '='))
"""
题目 1：修改装饰器，使其既能装饰同步函数又能装饰异步函数
题目：当前的 async_time_it 装饰器只能用于 async def 定义的异步函数。如果要让它同时支持同步函数和异步函数，应该如何改写？
"""


def all_time_it(func) :
    if asyncio.iscoroutinefunction(func) :  # 判断是否是异步函数，传入函数
        async def warpper(*args, **kwargs) :
            start_time = time.time()
            result = await func(*args, **kwargs)
            spend_time = time.time() - start_time
            print(f"异步函数spend_time : {spend_time}")
            return result

        return warpper

    else :
        def warpper(*args, **kwargs) :
            start_time = time.time()
            result = func(*args, **kwargs)
            spend_time = time.time() - start_time
            print(f"同步函数spend_time : {spend_time}")
            return result

        return warpper


@all_time_it
async def async_task(a, b) :
    await asyncio.sleep(3)
    return f"异步函数log test : a = {a}, b = {b}"


response = asyncio.run(async_task('a', 'b'))
print(response)


@all_time_it
def task(a, b) :
    time.sleep(1)
    return f"同步函数log test : a = {a}, b = {b}"


response = task('c', 'd')
print(response)
print("".center(80, '='))


"""
🔹6. 组合功能（计时 + 重试）
题目： 写一个装饰器，既能统计耗时，又能在失败时重试。
"""
def time_and_retry(retries=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(retries):
                start = time.time()
                try:
                    result = func(*args, **kwargs)
                    end = time.time()
                    print(f"{func.__name__} 耗时: {end-start:.2f}s")
                    return result
                except Exception as e:
                    print(f"第 {i+1} 次调用失败: {e}")
                    if i == retries-1:
                        raise

        return wrapper
    return decorator
