def split_array_generator(arr, chunk_size=5) :
    """生成器版本，适合处理大数组"""
    for i in range(0, len(arr), chunk_size) :
        yield arr[i :i + chunk_size]


# 使用示例
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
res = split_array_generator(arr)
print(next(res))
print(next(res))
print(next(res))

# for chunk in split_array_generator(arr) :
#     print(chunk)
# 输出:
# [1, 2, 3, 4, 5]
# [6, 7, 8, 9, 10]
# [11]
import asyncio

"""
题目 2：限制并发数量
题目：有 20 个异步任务，但不想同时跑完，而是 最多同时跑 5 个，该怎么写？
"""

# 方法1 不推荐
async def ttask(n) :
    print(f"ttaks{n} is In progress")
    await asyncio.sleep(2)  # 一定要用asyncio.sleep(# 调用不会阻塞，事件循环可以处理其他任务)不能用time.sleep(调用会阻塞2秒，期间什么都不能做)
    return f"ttaks{n} is done"


async def main_limit(numlist: list, limit=5) :
    # index = 0
    for index in range(0, len(numlist), limit) :
        tasklist = numlist[index :index + limit]  # 用range的步长可以很简单实现
        # while index < len(numlist) :
        #     if index + limit >= len(numlist) :
        #         tasklist = numlist[index :]
        #     else :
        #         tasklist = numlist[index:index + limit]
        #     index = index + limit     # 太笨了这个方法
        print(f"tasklist:{tasklist}")
        tasks = [ttask(n) for n in tasklist]
        results = await asyncio.gather(*tasks)
        print(f"results : {results}")


# asyncio.run(main_limit(numlist=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], limit=5))

asyncio.run(main_limit(numlist=[1, 2, 3, 4, 5, 6, 7, 8, 9], limit=5))


async def ttask_02(limit, n) :
    sem = asyncio.Semaphore(limit)
    async with sem :  # 限制同时运行的任务数
        print(f"ttaks{n} is In progress")
        await asyncio.sleep(2)  # 一定要用asyncio.sleep(# 调用不会阻塞，事件循环可以处理其他任务)不能用time.sleep(调用会阻塞2秒，期间什么都不能做)
        return f"ttaks{n} is done"


async def main_limit_02(numlist: list, limit=5) :
    tasks = [ttask_02(limit, i) for i in numlist]
    results = await asyncio.gather(*tasks)
    print(results)

asyncio.run(main_limit_02(numlist=[1, 2, 3, 4, 5, 6, 7, 8, 9], limit=5))

# 方法2-推荐

async def ttask_02(sem, n) :
    async with sem :  # 限制同时运行的任务数
        print(f"ttaks{n} is In progress")
        await asyncio.sleep(5)  # 一定要用asyncio.sleep(# 调用不会阻塞，事件循环可以处理其他任务)不能用time.sleep(调用会阻塞2秒，期间什么都不能做)
        return f"ttaks{n} is done"


async def main_limit_02(numlist: list, sem) :
    tasks = [ttask_02(sem, i) for i in numlist]
    results = await asyncio.gather(*tasks)
    print(results)


# asyncio.run(main_limit(numlist=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], limit=5))
sem = asyncio.Semaphore(5)
asyncio.run(main_limit_02(numlist=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], sem=sem))
