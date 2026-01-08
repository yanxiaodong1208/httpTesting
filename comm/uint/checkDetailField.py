import json
from comm.utils.dataProcessing import is_exit_in_data
import re


def check_detail_field(path_expected, response) :
    for item in path_expected :
        valueResult = response.json()
        # valueResult = response
        assertType, pathList, expected = item
        if assertType == 'key-value' :
            for path in pathList :
                if isinstance(valueResult, str) :
                    valueResult = json.loads(valueResult)
                valueResult = valueResult[path]
            assert valueResult == expected, f'{assertType},{pathList} is not {expected}'
        elif assertType == 'size' :
            for path in pathList :
                if isinstance(valueResult, str) :
                    valueResult = json.loads(valueResult)
                valueResult = valueResult[path]
            if isinstance(valueResult, str) :
                valueResult = json.loads(valueResult)
            assert len(valueResult) == expected, f'{assertType},{pathList} is not {expected}'
        elif assertType == 'exit' :
            for field in pathList :
                assert is_exit_in_data(valueResult, field) == expected, f'{assertType},{pathList} is not {expected}'
        elif assertType == 'status_code' :
            assert response.status_code == expected, f'{assertType},{pathList} is not {expected}'
        elif assertType == 'sorted' :
            field, order = expected  # expected 形如 ("orderNo", "asc")
            for path in pathList :
                valueResult = valueResult[path]
            arr = valueResult
            if not isinstance(arr, list) :
                raise AssertionError(f"排序校验需要 list，但拿到的是 {type(arr)}")
            # 期望排序结果
            reverse = True if order == "desc" else False
            expected_sorted = sorted(arr, key=lambda x : x[field], reverse=reverse)
            assert arr == expected_sorted, f"列表未按 {field} {order} 排序"
        elif assertType == 'regex' :  # ('regex', ["data", 0, "publishTime"], r"^\d{13,}$"),
            for path in pathList :
                valueResult = valueResult[path]
            pattern = re.compile(expected)
            assert bool(pattern.match(str(valueResult))) is True, f'{assertType},{pathList} is not {expected}'
