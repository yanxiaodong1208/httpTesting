import pytest
import requests

BASE_URL = "https://api.example.com"

# 创建一个 fixture 提供 requests.Session
@pytest.fixture(scope="session")
def session():
    s = requests.Session()
    yield s
    s.close()   # 测试执行完关闭 session


# 创建一个 fixture 提供登录后的 token
@pytest.fixture(scope="session")
def auth_token(session):
    login_url = f"{BASE_URL}/login"
    data = {"username": "testuser", "password": "123456"}
    resp = session.post(login_url, json=data)
    assert resp.status_code == 200
    token = resp.json().get("token")
    return token


# 测试用例1：获取用户信息
def test_get_user_info(session, auth_token):
    url = f"{BASE_URL}/user/info"
    headers = {"Authorization": f"Bearer {auth_token}"}
    resp = session.get(url, headers=headers)
    assert resp.status_code == 200
    assert "username" in resp.json()


# 测试用例2：获取订单列表
def test_get_orders(session, auth_token):
    url = f"{BASE_URL}/orders"
    headers = {"Authorization": f"Bearer {auth_token}"}
    resp = session.get(url, headers=headers)
    assert resp.status_code == 200
    assert isinstance(resp.json().get("orders"), list)
