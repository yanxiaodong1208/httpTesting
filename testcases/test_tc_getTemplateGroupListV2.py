"""
对/api/rest/tc/getTemplateGroupListV2接口进行测试
https://api-chn.rthdo.com/api/rest/tc/getTemplateGroupListV2?regionCode=CN&method=%2Fapi%2Frest%2Ftc%2FgetTemplateGroupListV2&productId=2&sign=c07faa31bb35c10cc66915721b4d0c0d&language=zh_US&appKey=100686TS&user=0&device=DAoXql58&content=%7B%22countryCode%22%3A%22CN%22%2C%22lang%22%3A%22zh_US%22%2C%22model%22%3A%22viva_template_theme%22%2C%22modelCodeList%22%3A%22viva_template_theme%22%2C%22deliveryType%22%3A2%7D&timestamp=1750737250560
使用pytest框架测试
参数化：pytest.mark.parametrize
正常参数请求200
关键参数类型校验报错
关键参数边界值测试
接口功能测试，分页功能正常，不同国家返回不用数据等，校验接口返回值，是否是对应国家对应数据条目
"""
import json
import os

import pytest
from urllib.parse import unquote, quote
import logging
import requests
import yaml

from comm.utils.dataProcessing import urltr_to_data, is_exit_in_data, replace_data, write_json
from comm.uint.checkDetailField import check_detail_field
from config import *
import allure_pytest
import allure

logging.basicConfig(level=logging.DEBUG)
yaml_filepath = os.path.realpath(__file__).replace('testcases', 'data').replace('py', 'yaml')


class TestGetTemplateGroupListV2 :
    # 正常case下200
    @pytest.mark.skip(reason='不运行')
    def test_get_TemplateGroupListV2(self) :
        urlStr = 'https://api-chn.rthdo.com/api/rest/tc/getTemplateGroupListV2?regionCode=CN&method=%2Fapi%2Frest%2Ftc%2FgetTemplateGroupListV2&productId=2&sign=c07faa31bb35c10cc66915721b4d0c0d&language=zh_US&appKey=100686TS&user=0&device=DAoXql58&content=%7B%22countryCode%22%3A%22CN%22%2C%22lang%22%3A%22zh_US%22%2C%22model%22%3A%22viva_template_theme%22%2C%22modelCodeList%22%3A%22viva_template_theme%22%2C%22deliveryType%22%3A2%7D&timestamp=1750737250560'
        data = urltr_to_data(urlStr)
        # regionCode=CN&method=/api/rest/tc/getTemplateGroupListV2&productId=2&sign=c07faa31bb35c10cc66915721b4d0c0d&language=zh_US&appKey=100686TS&user=0&device=DAoXql58&content={"countryCode":"CN","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}&timestamp=1750737250560
        print(data)
        response = requests.request(method='get',
                                    url='https://api-chn.rthdo.com/api/rest/tc/getTemplateGroupListV2?',
                                    params=data)
        print(f"response:{response.json()}")
        assert response.status_code == 200

    @pytest.mark.skip(reason='不运行')
    @pytest.mark.parametrize('dataTest',
                             (
                                     {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                                      'productId' : '2',
                                      'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_US',
                                      'appKey' : '100686TS',
                                      'user' : '0', 'device' : 'DAoXql58',
                                      'content' : '{"countryCode":"CN","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}',
                                      'timestamp' : '1750737250560'},  # 正确case 200
                                     {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                                      'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_US',
                                      'appKey' : '100686TS',
                                      'user' : '0', 'device' : 'DAoXql58',
                                      'content' : '{"countryCode":"CN","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}',
                                      'timestamp' : '1750737250560'},  # 缺少productId
                                     {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                                      'productId' : '2',
                                      'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_US',
                                      'appKey' : '100686TS',
                                      'user' : '0', 'device' : 'DAoXql58',
                                      'content' : '{"countryCode":"CN","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}',
                                      'timestamp' : '1750737250560'},  # 校验sign错误
                                     {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                                      'productId' : '2',
                                      'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_US',
                                      'appKey' : '100686TS',
                                      'user' : '0', 'device' : 'DAoXql58',
                                      'content' : '{"countryCode":"CCCF","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}',
                                      'timestamp' : '1750737250560'},  # 找不到对应国家code
                                     {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                                      'productId' : '2',
                                      'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_US',
                                      'appKey' : '100686TS',
                                      'user' : '0', 'device' : 'DAoXql58',
                                      'content' : '"countryCode":"CN","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2',
                                      'timestamp' : '1750737250560'},  # 参数content格式错误
                                     {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                                      'productId' : '2',
                                      'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_US',
                                      'appKey' : '100686TS',
                                      'user' : '0', 'device' : 'DAoXql58',
                                      'content' : '{"countryCode":"CN","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}'
                                      },  # 缺少timestamp，sign校验失败
                                     {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                                      'productId' : '2',
                                      'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_US',
                                      'appKey' : '100686TS',
                                      'user' : '0',
                                      'content' : '{"countryCode":"CN","lang":"zh_US","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}',
                                      'timestamp' : '1750737250560'},  # 缺少device
                             )
                             )
    def test_get_TemplateGroupListV2_1(self, dataTest) :
        print(f"dataTest : {dataTest}")
        response = requests.request(method='get',
                                    url='https://api-chn.rthdo.com/api/rest/tc/getTemplateGroupListV2?',
                                    params=dataTest)
        print(f"response:{response.content}")

    @pytest.mark.parametrize('path_dataTest,path_expected',
                             [
                                 (
                                         [],
                                         [
                                             ('key-value', ["data", 0, "lang"], 'zh_CN'),  # 校验值
                                             ('key-value', ["count"], 21),
                                             ('key-value', ["data", 0, "model"], 'viva_template_theme'),
                                             ('key-value', ["data", 0, "extend", "type"], 10),
                                             ('size', ["data"], 21),  # 校验字典size # 校验数组size
                                             ('size', ["data", 0], 18),
                                             ('size', ["data", 0, "extend"], 6),
                                             ('size', ["data", 0, "extend", "benchmarkingVideoList"], 0),
                                             ('exit', ["banner", "event", "remark", "parameter", "count", "newcount"],
                                              True),
                                             # 校验字段是否存在
                                             ('status_code', [], 200),  # 状态码校验
                                             # ('status_code', [], 404),  # 状态码校验
                                             ('type', ["data"], list),  # 字段类型校验
                                             ('type', ["count"], int),
                                             ('type', ["data", 0], dict),
                                             ('not none', ["data", 0, 'groupCode'], True),  # 不为空
                                             ('not none', ["data", 0, 'event'], True),
                                             ('in', ["data", 0, "lang"], ["zh_CN", "en", "jp"]),  # 字段枚举值校验
                                             ('range', ["count"], (1, 100)),  # 数值范围校验
                                             ('regex', ["data", 0, "expireTime"], r"^\d{13,}$"),
                                             ('regex', ["data", 0, "publishTime"], r"^\d{13,}$"),
                                             # 字段正则校验,校验字段格式，比如手机号、邮箱、时间戳。
                                             ('sorted', ["data"], ("orderNo", "asc")),  # 排序校验
                                         ]
                                 ),
                                 # (
                                 #         [
                                 #             ('content.countryCode', 'US'),
                                 #             ('regionCode', 'US'),
                                 #             ('content.lang', 'en_US'),
                                 #             ('language', 'en_US'),
                                 #         ],
                                 #         [
                                 #             ('status_code', [], 200),  # 状态码校验
                                 #             ('exit', ["data"], True),  # 校验字段是否存在
                                 #         ]
                                 # ),

                             ])
    def test_get_TemplateGroupListV2_2(self, path_dataTest, path_expected, standby_data) :
        url, dataTest, test_info, test_cases = standby_data
        dataTest = replace_data(path_dataTest, dataTest)  # 替换入参，修改部分值即可
        if test_info['method'] == 'get':
            url = url+'?'
        response = requests.request(method=test_info['method'],
                                    url=url,
                                    params=dataTest)

        check_detail_field(path_expected, response)  # 断言接口结果

    # 调用前置接口，比如添加模板，再调用查看模板，模板list+1，对应字典中模板信息正确

    def test_file_access(self) :
        with open('../readme.md', 'r') as f :
            # print(f"f.readline() : {f.readlines()}")    # 读取所有行，list类型
            # print(f"f.readline() next : {f.read()}")    # 读取全部，str类型
            for line in f :
                print(f"line : {line}", end='')  # 读取所有行，str类型
            # line = f.readline()
            # while line:
            #     print(f"line : {line}", end='')
            #     line = f.readline()     # 读取所有行，str类型
        print(f"\n os : {os.listdir('../html')}")

    @pytest.fixture(scope='function', autouse=False)
    def standby_data(self) :
        request_filepath = os.path.realpath(__file__).replace('testcases', 'data').replace('.py',
                                                                                           '_request.json').replace(
            'test_', '')
        param_data = {}
        # write_json({'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
        #             'productId' : '2',
        #             'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_CN',
        #             'appKey' : '100686TS',
        #             'user' : '0', 'device' : 'DAoXql58',
        #             'content' : '{"countryCode":"CN","lang":"zh_CN","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}',
        #             'timestamp' : '1750737250560'}, request_filepath)
        with open(request_filepath, 'r') as fi :
            param_data = json.load(fi)
        # yaml_filepath=/Users/yanxiaodong/PycharmProjects/httpTesting/data/test_tc_getTemplateGroupListV2.yaml
        with open(yaml_filepath, 'r') as f :
            content = yaml.safe_load(f)
        print(f"content : {content}")
        return URL + content['test_info']['address'], param_data, content['test_info'], content['test_cases']
