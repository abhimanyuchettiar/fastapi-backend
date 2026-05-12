import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get('/')
    assert response.status_code == 200
    assert response.json() == {'message': 'Welcome to my API'}

def test_get_all_posts():
    response = client.get('/posts/')
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_post_unauthorized():
    response = client.post('/posts/', json={
        'title': 'test post',
        'content': 'test content'
    })
    assert response.status_code == 401

def test_get_post_not_found():
    response = client.get('/posts/99999')
    assert response.status_code == 404