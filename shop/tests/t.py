import pytest
import json
import base64

from django.test import Client
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from shop.models import Flavour,Type, Icecream






@pytest.mark.django_db
def test_get_with_name(auth_client):

    from shop.models import Flavour, Type , Icecream

    flavour = Flavour.objects.create(name="Vanilla")
    ice_type = Type.objects.create(name="Cone")

    icecream = Icecream.objects.create(
        name="Vanilla cone",
        flavour=flavour,
        type=ice_type,
        weight=100,
        price=50,
        manufacture_date="2026-12-01",
        expiry_date="2027-01-01"
    )

    response = auth_client.get(
        '/icecreams/',
        {'name': 'Vanilla cone'}
    )

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.json())

    assert response.status_code == 200
    assert response.json()['icecream'][1]['name'] == icecream.name
@pytest.mark.django_db
def test_get_existing_name(auth_client):


    from shop.models import Flavour, Type , Icecream
    
    flavour = Flavour.objects.create(name="Vanilla")
    ice_type = Type.objects.create(name="Cone")
    
    icecream = Icecream.objects.create(
            name="Strawberry Stick",
            flavour=flavour,
            type=ice_type,
            weight=100,
            price=50,
            manufacture_date="2026-12-01",
            expiry_date="2027-01-01"
        )

    response = auth_client.get('/icecreams/',{'name': 'Strawberry Stick'})

    print("STATUS", response.status_code)
    print("RESPONSE", response.json())

    assert response.status_code == 200
    assert response.json()['icecreams'][0]['name'] == icecream.name


@pytest.mark.django_db
def test_invalid(auth_client):
    response = auth_client.get(
        '/icecreams/',{'name':3993}
    )
    print("STATUS", response.status_code)
    print("RESPONSE",response.json())

    assert response.status_code==404

@pytest.mark.django_db
def test_missing(auth_client):

    response = auth_client.get('/icecreams/')
    print("STATUS", response.status_code)
    print("RESPONSE",response.json())

    assert response.status_code==404
@pytest.mark.django_db
def test_unavailable(auth_client):
    response = auth_client.get(
        '/icecreams/', {'name': "lemon"}
    )

    print("STATUS", response.status_code)
    print("RESPONSE",response.json())

    assert response.status_code == 404
   
@pytest.mark.django_db
def test_authentication():

    User.objects.create_user(
        username="Saitej",
        password="747474"
    )

    result = authenticate(
        username="Saitej",
        password="747474"
    )

    print("AUTHENTICATION:", result)

    assert result is not None


@pytest.mark.django_db
def test_update(auth_client):
    from shop.models import Flavour, Type , Icecream

    flavour = Flavour.objects.create(name="Chocolate")
    type = Type.objects.create(name="Cup")
    icecream = Icecream.objects.create(
        name="Chocolate Cone",
        flavour=flavour,
       type = type,
       weight = 150,
       price = 60,
       manufacture_date = "2026-12-02",
       expiry_date = "2027-06-02"
    )

    data = {
        "name" : "Chocolate van cup",
        "flavour": flavour.id,
        "type" : type.id,
        "weight" : 200,
        "price" : 80,
        "manufacture_date" : "2026-12-03",
        "expiry_date": "2027-07-21"
    }

    response = auth_client.put(
        f'/update/{icecream.id}/',
        data=json.dumps(data),
        content_type='application/json'
    )

    print("STATUS", response.status_code)
    print("RESPONSE",response.json())

    assert response.status_code == 200

@pytest.mark.django_db
def test_not(auth_client):

    from shop.models import Flavour,Type,Icecream
    flavour = Flavour.objects.create(name="ice")
    type = Type.objects.create(name = "pulla") 
    icecream = Icecream.objects.create(

        name = "malai kulfie",
        flavour = flavour,
        type = type,
        weight = 60,
        price = 15,
        manufacture_date = "2026-10-12",
        expiry_date = "2026-10-15"

    )

    data = {
        "name" : "kulfieee",
        "flavour": 30,
        "type": 30,
        "weight": 81,
        "price": 20,
        "manufacture_date": "2026-11-12",
        "expiry_date": "2026-11-18"
    }

    response = auth_client.put(
        f'/update/{icecream.id}/', data = json.dumps(data), content_type = 'application/json' )

    print("STATUS", response.status_code)
    print("RESPONSE", response.content.decode())

    assert response.status_code == 404

@pytest.mark.django_db
def test_fileds(auth_client):
    from shop.models import Flavour, Type , Icecream

    flavour = Flavour.objects.create(name="")
    type = Type.objects.create(name="Cup")
    icecream = Icecream.objects.create(
        name="Chocolate chakki",
        flavour=flavour,
       type = type,
       weight = 150,
       price = 60,
        manufacture_date = "2026-10-12",
        expiry_date = "2026-10-15")

    data = {
        "name" : "choco bar"
    }

    response = auth_client.put(
            f'/update/{icecream.id}/', data = json.dumps(data), content_type = 'application/json' )
    print("STATUS",response.status_code)
    print("RESPONSE",response.content.decode)
    assert response.status_code == 400