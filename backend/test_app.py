"""后端接口单元测试，使用 Flask 测试客户端，无需启动真实服务。"""
import pytest

from app import app


@pytest.fixture()
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_health(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_list_questions(client):
    resp = client.get("/api/questions")
    body = resp.get_json()
    assert resp.status_code == 200
    assert body["count"] >= 2


def test_get_question_not_found(client):
    resp = client.get("/api/questions/999")
    assert resp.status_code == 404


def test_create_question(client):
    resp = client.post("/api/questions", json={"stem": "测试题目", "type": "single"})
    assert resp.status_code == 201
    assert resp.get_json()["stem"] == "测试题目"


def test_score_report(client):
    resp = client.get("/api/reports/scores")
    body = resp.get_json()
    assert resp.status_code == 200
    assert body["average"] == 85.0
