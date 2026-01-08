import os
import allure
import pytest

REPORT_DIR = '/Users/yanxiaodong/PycharmProjects/httpTesting/testcases/report'
# args_list = [
#     '--alluredir', REPORT_DIR + '/xml']  # 生成allure html报告需要xml数据，在pytest执行时生成xml数据
args_list = [
    '--alluredir', './xml']  # 生成allure html报告需要xml数据，在pytest执行时生成xml数据
test_result = pytest.main(args_list)

# cmd = 'allure generate --clean %s -o %s ' % (REPORT_DIR + '/xml', REPORT_DIR + '/html')
# allure generate --clean %s 清理上次的数据，读取 %s的xml目录，-o %s指定生成html报告目录
# cmd = 'allure serve --clean %s' % (REPORT_DIR + '/xml')   # 读取 %s的xml目录，程序运行中自动打开serve网页，关闭网页后程序才算结束
cmd = 'allure generate --clean %s -o %s ' % ('./xml', './html')


os.system(cmd)
