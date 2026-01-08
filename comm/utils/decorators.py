import logging
import functools
import requests


# 统一接口请求日志打印,自动打印请求 URL、请求参数、响应内容，方便调试。
def log_request(fun) :
    logging.basicConfig(level=logging.INFO)

    @functools.wraps(fun)
    def wrapper(*args, **kwargs) :
        response = fun(*args, **kwargs)
        logging.info(f"url : {response.url}")
        logging.info(f"param : {args, kwargs}")
        logging.info(f"text : {response.text}")

        return response

    return wrapper


# @log_request
# def request_url(param_data: dict) :
#     url = 'http://127.0.0.1:5000/users'
#     resp = requests.request(method='get', url=url, params=param_data)
#     return resp
#
#
# request_url({'id' : 1})


# 2. 接口调用重试 对可能出现偶发失败的接口自动重试 N 次。
def retry(times=2) :
    def retry_decorators(func) :
        def wrapper(*args, **kwargs) :
            for i in range(times) :
                try :
                    resp = func(*args, **kwargs)
                    return resp
                except Exception as e :
                    logging.error(f"失败{i + 1}次 : {e}")
                    if i + 1 == times :
                        raise
                finally :
                    print(f"执行了{i + 1}次")

        return wrapper

    return retry_decorators


# @retry(times=3)
# def request_url(param_data: dict) :     # request_url = retry_decorators(request_url)
#     url = 'http://127.0.0.1:5000/users'
#     resp = requests.request(method='get', url=url, params=param_data)
#     return resp
#
#
# print(request_url({'id' : 1}).text)


def test_case(priority="P1", module="API", tags=None) :
    """标记测试用例的装饰器"""

    def decorator(cls) :
        cls._test_info = {
            'priority' : priority,
            'module' : module,
            'tags' : tags or [],
            'case_type' : 'api'
        }
        return cls

    return decorator


# 装饰类：测试用例标记和分类
@test_case(priority="P0", module="User", tags=["smoke", "regression"])
class TestUserLogin :
    def test_login_success(self) :
        # 测试逻辑
        print(f"test_login_success!{TestUserLogin._test_info}")
        pass

    def test_login_failure(self) :
        print(f"test_login_failure!{TestUserLogin._test_info}")
        pass
