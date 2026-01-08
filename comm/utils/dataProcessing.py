import json
from urllib.parse import unquote


def write_json(data_dic, json_file) :
    with open(json_file, 'w') as f :
        json.dump(data_dic, f)


def replace_data(path_dataTest: list, dataTest: dict) :
    """
    :param dataTest: {'regionCode' : 'CN', 'method' : '/api/rest/tc/getTemplateGroupListV2',
                    'productId' : '2',
                    'sign' : 'c07faa31bb35c10cc66915721b4d0c0d', 'language' : 'zh_CN',
                    'appKey' : '100686TS',
                    'user' : '0', 'device' : 'DAoXql58',
                    'content' : '{"countryCode":"CN","lang":"zh_CN","model":"viva_template_theme","modelCodeList":"viva_template_theme","deliveryType":2}',
                    'timestamp' : '1750737250560'}
    :param path_dataTest:[
                             ('content.countryCode', 'US'),
                             ('regionCode', 'US'),
                             ('content.lang', 'en_US'),
                             ('language', 'en_US'),
                         ]
    :return: new currentData
    """
    for item in path_dataTest :
        path, new_value = item
        currentData = dataTest
        pathList = path.split('.')
        parents = []  # 记录展开过的 JSON，最后要转回去
        for i, node in enumerate(pathList) :
            if isinstance(currentData[node], str) :
                try :
                    currentData[node] = json.loads(currentData[node])
                    parents.append((node, currentData))
                except json.JSONDecodeError :
                    pass

            if i == len(pathList) - 1 :
                currentData[node] = new_value
            else :
                currentData = currentData[node]

        for node, currentData in parents :
            currentData[node] = json.dumps(currentData[node], ensure_ascii=False)

    return dataTest


def urltr_to_data(urlStr) :
    dataList = unquote(urlStr).split('?')[1].split('&')
    urlData = dict()
    for item in dataList :
        itemList = item.split('=')
        urlData[itemList[0]] = itemList[1]
    return urlData


def is_exit_in_data(processData, field) :
    if isinstance(processData, dict) :
        if field in processData :
            return True
        for key, value in processData.items() :
            res = is_exit_in_data(processData[key], field)
            if res is True :
                return True
    elif isinstance(processData, (list, tuple, set)) :
        for item in processData :
            res = is_exit_in_data(item, field)
            if res is True :
                return True
    else :
        try :
            obj = json.loads(processData)
            if isinstance(obj, (dict, list)) :
                res = is_exit_in_data(obj, field)
                if res is True :
                    return True
        except (json.JSONDecodeError, TypeError) :
            pass
    return False


def find_target(nums, target, i=0) :
    # 递归结束条件
    if i >= len(nums) :
        return None

    # 找到目标，立即返回
    if nums[i] == target :
        return i  # 返回目标索引

    # 如果下层找到了，就一层层往上传
    # result = find_target(nums, target, i + 1)
    # if result is not None :
    #     return result
    res = find_target(nums, target, i + 1)
    if res is not None :
        return res

    return None


if __name__ == '__main__' :
    response = {'code' : 200, 'count' : 20, 'data' : [
        {'banner' : '', 'event' : '{"code":"0","parameter":"{}"}', 'expireTime' : 32503651199000,
         'extend' : '{"remark":"","benchmarkingVideoList":["superstar","ariticle"],"topicReward":"","orderNoNewUser":20,"type":10,"explanationVideoUrl":""}',
         'flagForGroup' : 0, 'groupCode' : '202004031435053305', 'icon' : '', 'intro' : '', 'lang' : 'zh_CN',
         'model' : 'viva_template_theme', 'newcount' : 0, 'orderNo' : -999, 'platform' : 1,
         'publishTime' : 1585895679000, 'showEditFlag' : 1, 'showEditFlagGroup' : 1, 'size' : 1000, 'title' : '测试'},
        {'banner' : '', 'event' : '{"code":"0","parameter":"{}"}', 'expireTime' : 32493252375000,
         'extend' : '{"orderNoNewUser":15,"type":10,"benchmarkingVideoList":[],"topicReward":"","explanationVideoUrl":""}',
         'flagForGroup' : 0, 'groupCode' : '20190923151650500', 'icon' : '', 'intro' : '', 'lang' : 'zh_CN',
         'model' : 'viva_template_theme', 'newcount' : 0, 'orderNo' : -888, 'platform' : 1,
         'publishTime' : 1567409164000, 'showEditFlag' : 1, 'showEditFlagGroup' : 1, 'size' : 1000, 'title' : '热门'}]
                }
    # print(f"is_exit_in_data : {is_exit_in_data(response, 'code1')}")
    # print(f"is_exit_in_data : {is_exit_in_data(response, 'banner')}")
    # print(f"is_exit_in_data : {is_exit_in_data(response, 'model')}")
    # print(f"is_exit_in_data : {is_exit_in_data(response, 'event')}")
    print(f"is_exit_in_data : {is_exit_in_data(response, 'remark')}")
    print(f"is_exit_in_data : {is_exit_in_data(response, 'superstar')}")
    print(f"is_exit_in_data : {is_exit_in_data(response, 'orderNoNewUser')}")
    # print(f"is_exit_in_data : {is_exit_in_data(response, 'parameter')}")
    # print(f"is_exit_in_data : {is_exit_in_data(response, 'count')}")
    # print(f"is_exit_in_data : {is_exit_in_data(response, 'newcount')}")

    # print(find_target([1, 3, 5, 7, 9], 7))
