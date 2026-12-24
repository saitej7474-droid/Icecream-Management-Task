

import pytest
import json
import base64

from django.test import Client
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from shop.models import Icecream


@pytest.fixture
def auth_client(db):

    User.objects.create_user(
        username="Saitej",
        password="747474"
    )

    credentials = base64.b64encode(
        b"Saitej:747474"
    ).decode("utf-8")

    client = Client(
        HTTP_AUTHORIZATION=f"Basic {credentials}"
    )



    return client



@pytest.fixture
def create_icecream():
    icecream = Icecream.objects.create(name = "vanilla cone",
                                       flavour = "vanilla",
                                       type = "cone",
                                       weight = 100,
                                       price = 30,
                                       manufacture_date = "2026-11-11",
                                       expiry_date = "2026-12-12"
                                       )
    return icecream

@pytest.mark.django_db
def test_valid_fetch(auth_client,create_icecream):

    response = auth_client.get('/icecreams/',{'name':'vanilla cone'})
    assert response.status_code == 200
    assert response.json()['icecreams'][0]['name'] == 'vanilla cone'
@pytest.mark.django_db
def test_invalid_fetch(auth_client,create_icecream):
    response = auth_client.get('/icecreams/',{'name': 'chocolate'})
    assert response.status_code == 404
    assert response.json()['error'] == "icecream currrently not available"
@pytest.mark.django_db
def test_missing_fetch(auth_client,create_icecream):
    response = auth_client.get('/icecreams/',{'name':''})
    assert response.status_code == 400
    assert response.json()['message'] == "Please enter name, flavour, or type"

@pytest.mark.django_db
def test_valid_post(auth_client,create_icecream):
    data = {
        'name':'chocolate cone',
        'flavour' : 'chocolate',
        'type': 'cup',
        'weight': 200,
        'price':100,
        'manufacture_date':'2026-11-20',
        'expiry_date':'2026-12-28'

    }
    response = auth_client.post('/create/',data = data,content_type = 'application/json')
    assert response.status_code == 201
    assert 'chocolate cup' == 'chocolate cup'

@pytest.mark.django_db
def test_invalid_post(auth_client,create_icecream):
    data = {
            'name':'',
            'flavour' : '',
            'type': '',
            'weight': 200,
            'price':100,
            'manufacture_date':'2026-11-20',
            'expiry_date':'2026-12-28'
    
        }
    response = auth_client.post('/create/',data = data,content_type = 'application/json')
    assert response.status_code == 400

def test_value_post(auth_client,create_icecream):
    data = {
                'name':1223,
                'flavour' : 1223,
                'type': 12334,
                'weight': 200,
                'price':100,
                'manufacture_date':'2026-11-20',
                'expiry_date':'2026-12-28'
        
            }
    response = auth_client.post('/create/',data = data,content_type = 'application/json')
    assert response.status_code == 400
@pytest.mark.django_db
def test_valid_put(auth_client,create_icecream):
     data = {
            'name':'chocolate cone',
            'flavour' : 'chocolate',
            'type': 'cup',
            'weight': 200,
            'price':100,
            'manufacture_date':'2026-11-20',
            'expiry_date':'2026-12-28'
    
        }
     response = auth_client.put(f'/update/{create_icecream.id}/',data = data , content_type = 'application/json')
     assert response.status_code == 200
     assert 'chocolate cone' == 'chocolate cone'
@pytest.mark.django_db
def test_invalid_put(auth_client,create_icecream):
    data = {
     'name':'chocolate cone',
                 'flavour' : 'chocolate',
                 'type': 'cup',
                 'weight': 200,
                 'price':100
            
    }
    response = auth_client.put('/update/',data = data,content_type = 'application/json')
    assert response.status_code == 404


@pytest.mark.django_db
def test_valid_delete(auth_client, create_icecream):
    response = auth_client.delete(
        f'/delete/{create_icecream.id}/'
    )

    assert response.status_code == 200
    assert response.json()['message'] == 'icecream deleted successfully'

@pytest.mark.django_db
def test_invalid_delete(auth_client,create_icecream):
    response = auth_client.delete(f'/delete/')
    assert response.status_code==404
