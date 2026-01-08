# 🔹5. 异步函数的计时
# 题目： 写一个能统计 async def 函数耗时的装饰器。
print('分割线'.center(80, '='))
import asyncio
import functools


def async_time_it(func) :
    @functools.wraps(func)
    async def wrapper(*args, **kwargs) :
        start = time.time()
        result = await func(*args, **kwargs)  # 关键点！
        end = time.time()
        print(f"{func.__name__} 耗时: {end - start:.2f}s")
        return result

    return wrapper


@async_time_it
async def async_task() :
    await asyncio.sleep(1)


asyncio.run(async_task())
#
# print('分割线'.center(80, '='))
#
# import time
#
#
# def fetch_data() :
#     print("开始获取数据")
#     time.sleep(5)  # 模拟网络请求耗时，串行耗时约10s
#     print("数据获取完成")
#     return "data"
#
#
# def main() :
#     print(fetch_data())
#     print(fetch_data())
#
#
# main()
#
# print('分割线'.center(80, '='))
#
# import asyncio
#
#
# async def fetch_data() :
#     print("开始获取数据")
#     await asyncio.sleep(5)  # 异步等待，不阻塞事件循环，耗时约5s，多个任务同时等待
#     print("数据获取完成")
#     return "data"
#
#
# async def main() :
#     # 同时发起两个任务
#     results = await asyncio.gather(fetch_data(), fetch_data())
#     print(results)
#
#
# asyncio.run(main())
import requests

print('分割线'.center(80, '='))
import asyncio
import aiohttp
import time

BASE_URL = "http://127.0.0.1:5000/users"


# 异步请求接口
async def fetch(session, url, params) :
    async with session.get(url, params=params) as resp :
        result = await resp.json()
        print(f"{resp.url} 返回状态: {resp.status}")
        return result
    # result = await aiohttp.request(url=url, method=method, params=params).json()
    # return result


# 并发执行多个接口请求
async def main() :
    params_list = [
        {"id" : 1},
        {"id" : 2},
        # {"id" : 3},
        # {"id" : 4},
    ]

    async with aiohttp.ClientSession() as session :
        tasks = [fetch(session, f"{BASE_URL}", params) for params in params_list]
        results = await asyncio.gather(*tasks)
        print("所有请求完成:", results)


start = time.time()
asyncio.run(main())
print("总耗时:", time.time() - start)

# """
# 代码题 1：协程返回值
# 题目 1-1：
# 请写一个异步函数 async_square(n)，计算数字 n 的平方并返回结果。然后使用 asyncio.run 调用它，打印返回值。
# """
# import asyncio
#
#
# async def async_square(n) :
#     return n * n
#
#
# # 并发执行多个
# async def main() :
#     results = await asyncio.gather(async_square(2), async_square(3), async_square(4), async_square(5), )
#     print(f"results : {results}")
#
#
# asyncio.run(main())
#
# """
# 代码题 2：异步请求
# 题目 2-1：
# 使用 aiohttp 异步请求 http://127.0.0.1:5000/users，并打印返回的 JSON 数据。
# """
# import aiohttp
# from aiohttp import ClientTimeout
#
#
# async def fetch(session, url) :
#     try :
#         async with session.get(url=url) as resp :
#             resp.raise_for_status()
#             data = await resp.json()
#             # print(data)
#             return data
#     except aiohttp.ClientError as e :
#         print(f"aiohttp.ClientError: {e}")
#     except ValueError as e :
#         print(f"JSON parse error for {url}: {e}")
#
#
# async def main() :
#     BASE_URLS = [
#         "http://127.0.0.1:5000/users?id=1",
#         "http://127.0.0.1:5000/users?id=2",
#         "http://127.0.0.1:5000/users?id=3",
#         "http://127.0.0.1:5000/users?id=4"
#     ]
#     async with aiohttp.ClientSession(timeout=ClientTimeout(total=10)) as session :
#         tasks = [fetch(session, url) for url in BASE_URLS]  # 生成任务列表
#         try :
#             results = await asyncio.gather(*tasks, return_exceptions=False)
#             # 如果任何一个任务抛出异常，gather() 会立即抛出该异常，并取消所有其他尚未完成的任务。
#         except Exception as e :
#             print(f"Error during requests: {e}")
#             # 可以选择部分成功的结果处理
#             results = await asyncio.gather(*tasks, return_exceptions=True)
#             # 即使有任务抛出异常，gather()也会等待所有任务完成，然后将异常对象作为结果返回，而不是抛出。
#
#         print(f"results : {results}")
#
#
# asyncio.run(main())
# # asyncio.run(fetch('http://127.0.0.1:5000/users'))
#
#
# print('分割线'.center(80, '='))
#
# """
# 下边这个方法的弊端：
# 每次请求创建新 session 效率低下
# 错误处理缺失：没有处理网络错误、HTTP 错误状态码和 JSON 解析错误
# 资源管理不完善，没有设置超时、连接限制等
# """
# import aiohttp
# import asyncio
#
#
# async def fetch1(url) :
#     async with aiohttp.request(method='get', url=url) as resp :
#         data = await resp.json()
#         print(data)
#         return data
#
#
# async def main() :
#     BASE_URLS = [
#         "http://127.0.0.1:5000/users?id=1",
#         "http://127.0.0.1:5000/users?id=2",
#         "http://127.0.0.1:5000/users?id=3",
#         "http://127.0.0.1:5000/users?id=4"
#     ]
#     tasks = [fetch1(url) for url in BASE_URLS]  # 生成任务列表，协程对象
#     results = await asyncio.gather(*tasks)  # 协程发起请求
#     print(f"results : {results}")
#
#
# asyncio.run(main())
# # asyncio.run(fetch('http://127.0.0.1:5000/users'))
#
#
# print('分割线'.center(100, '='))
#
# import aiohttp
# import asyncio
#
#
# # 下面代码会打印响应 JSON 吗？为什么？
# # async def fetch():
# #     resp = aiohttp.get("https://httpbin.org/get")
# #     data = await resp.json()
# #     print(data)
# #
# # asyncio.run(fetch())
#
# # 不会，下边是正确写法
# async def fetch2() :
#     # resp = aiohttp.get("http://127.0.0.1:5000/users")
#     # aiohttp没有get方法，可以使用request方法，aiohttp.request() 返回的不是一个协程，而是一个异步上下文管理器，所以不能直接使用 await,需要用async with aiohttp.request。
#     # resp = await aiohttp.request('GET', 'http://127.0.0.1:5000/users')
#     async with aiohttp.request('GET', 'http://127.0.0.1:5000/users') as resp :
#         data = await resp.json()
#         print(data)
#     # 为什么aiohttp.request需要释放资源：因为aiohttp.request背后有隐式连接池：aiohttp 自动管理默认连接池，所以需要释放resp，with会自动释放
#     #     await resp.release()  # 容易忘记写！
#     # print(data)
#
#
# # async def fetch2() :
# #     async with aiohttp.request(method='get', url='http://127.0.0.1:5000/users') as resp :
# #         data = await resp.json()
# #         print(data)
#
# asyncio.run(fetch2())
#
# """
# 代码题 5：async with 理解
# 题目 5-1：
# 请解释以下两种写法的区别，并指出哪一行真正发起请求：
# """
# #
# # async with session.get(url) as resp:
# #     data = await resp.json()
# #
# #
# # coro = session.get(url)
# # async with coro as resp:
# #     data = await resp.json()
#
#
# # 两者本质一样，session.get(url) 返回协程对象
# # async with这一行是真正发起请求的
# # await resp.json() 是获取响应内容，并非发请求

"""
题目 2：接口返回字段校验
题目
请写一个函数 assert_field(results, field)，检查所有接口返回的 JSON 是否都包含某个字段 field，返回 True 或 False。
"""


def assert_field(results, field) :
    # if isinstance(results, dict) :
    #     if field in results :
    #         return True
    #     for f in results :
    #         if assert_field(results[f], field):
    #             return True
    # elif isinstance(results, list) :
    #     for item in results :
    #         if assert_field(item, field):
    #             return True
    # return False

    # if isinstance(results, dict) :
    #     if field not in results :
    #         return False
    #     # for f in results :
    #     #     if isinstance(results[f], dict):
    #     #         if assert_field(results[f], field) is False :
    #     #             return False
    # elif isinstance(results, list) :
    #     for item in results :
    #         if assert_field(item, field) is False :
    #             return False
    # # elif isinstance(results, (int, str, float)) :
    # #     if results != field:
    # #         return False
    # return True

    # # 遍历 results 列表中的每个元素
    # for result in results :
    #     # 只处理字典类型的元素
    #     if isinstance(result, dict) :
    #         # 检查字段是否存在于字典中
    #         if field not in result :
    #             return False  # 只要有一个字典缺少字段，就返回False
    #
    # # 所有字典都包含该字段，或者没有字典需要检查
    # return True

    # 分解步骤：
    filtered_results = [result for result in results if isinstance(result, dict)]
    # filtered_results = [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}, {'age': 35}, {'name': 'Charlie', 'age': 28}]

    checks = [field in result for result in filtered_results]
    # checks = [True, True, False, True]

    result = all(checks)  # 返回 False，因为有一个字典没有 'name' 字段
    return result
    # return all(field in result for result in results if isinstance(result, dict))


# 示例：
# results = [{"id" : 1, "name" : "Tom"}, {"user_id" : 2, "name" : "Jerry"}]
# print(assert_field(results, "name"))  # True
# print(assert_field(results, "id"))  # False
# print(assert_field(results, "age"))  # False
#
# results = {"id" : 1, "name" : "Tom"}
#
# print(assert_field(results, "name"))  # True
# print(assert_field(results, "id"))  # True
# print(assert_field(results, "age"))  # False

results = [{"id" : 1, "name" : "Tom", "sore" : {"math" : 100, "chinese" : 98}},
           {"user_id" : 2, "name" : "Jerry", "sore" : {"math" : 99, "english" : 97}}]
print(assert_field(results, "math"))  #
print(assert_field(results, "name"))  # True
print(assert_field(results, "id"))  # False
print(assert_field(results, "age"))  # False
print(assert_field(results, "chinese"))  # False

# results = [1, 2]
# print(assert_field(results, "name"))  # True
# print(assert_field(results, "id"))  # False
# print(assert_field(results, "age"))  # False
# print(assert_field(results, 1))  # True


"""
题目 3：排序正确性验证
题目
接口返回的结果是一个用户列表，请写一个函数 assert_sorted(results, key)，检查列表是否按 key 字段升序排列。
"""

print('分割线'.center(100, '='))


def assert_sorted(results, key) :
    sorted_results = sorted(results, key=lambda results : results[key])
    return sorted_results == results

    # values = [item[key] for item in results if key in item]
    # return values == sorted(values)


# 示例：
results = [{"id" : 4}, {"id" : 2}, {"id" : 3}]
print(assert_sorted(results, "id"))  # False

results = [{"id" : 1}, {"id" : 2}, {"id" : 3}]
print(assert_sorted(results, "id"))  # True

"""
题目 4：过滤逻辑校验
题目
如果接口支持通过参数 region=CN 返回中国用户，请写一个断言函数 assert_filter(results, field, expected)，判断所有返回结果的 field 是否都等于 expected。
"""


def assert_filter(results: (dict, list), field, expected) :
    return all(item.get(field) == expected for item in results)


# 示例：
results = [{"region" : "CN"}, {"region" : "CN"}]
print(assert_filter(results, "region", "CN"))  # True
results = [{"region" : "CN"}, {"region" : "US"}]
print(assert_filter(results, "region", "CN"))  # False
