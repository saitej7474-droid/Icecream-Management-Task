
import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.dateparse import parse_date
from .decorators import basic_auth_required
from .models import Icecream


@basic_auth_required
def icecream_select(request,id = id):

    if request.method == 'GET':

        name = request.GET.get('name')
        flavour = request.GET.get('flavour')
        type = request.GET.get("type")

        if not name and not flavour and not type:
            return JsonResponse({'message':'Please enter name, flavour, or type'},status = 400)

        if name:
            icecreams = Icecream.objects.filter(name__icontains=name)
        elif flavour:
            icecreams = Icecream.objects.filter(flavour__icontains=flavour)
        else:
            icecreams = Icecream.objects.filter(type__icontains=type)
        data = []
        for icecream in icecreams:
            data.append({
                "id" :icecream.id,
                "name": icecream.name,
                "flavour":icecream.flavour,
                "type" : icecream.type,
                "weight": icecream.weight,
                "price":icecream.price,
                "manufacture_date":str(icecream.manufacture_date),
                "expiry_date":str(icecream.expiry_date)
            })
        if not data:
            return JsonResponse({'error': "icecream currrently not available"},status = 404)
        return JsonResponse({
            'count': len(data),
            'icecreams':data
        })
   
@basic_auth_required
def icecream_creation(request,id = id):
    if request.method == "POST":

        try:
            body = json.loads(request.body)

            required_fields = ('name', 'flavour', 'type')
            if any(
                not isinstance(body[field], str) or not body[field].strip()
                for field in required_fields
            ):
                return JsonResponse(
                    {'message': 'Please enter the required details'},
                    status=400
                )

            manufacture_date = parse_date(body['manufacture_date'])
            expiry_date = parse_date(body['expiry_date'])
            if not manufacture_date or not expiry_date:
                raise ValueError
            icecream = Icecream.objects.create(
                name = body['name'],
                flavour = body['flavour'],
                type = body['type'],
                weight = float(body['weight']),
                price = float(body['price']),
                manufacture_date = parse_date(body['manufacture_date']),
                expiry_date = parse_date(body['expiry_date'])
            )
            return JsonResponse({
                'message': 'Icecream created successfully',
                'id': icecream.id,
                'name': icecream.name
            },status=201)
        except (KeyError, ValueError, TypeError):
            return JsonResponse({'error': "Invalid data"}, status=400)

@basic_auth_required
def icecream_updation(request,id = id):
    if request.method == "PUT":
    
            try:
                body = json.loads(request.body)
                icecream = get_object_or_404(Icecream,id = id)
    
                if 'name' in body:
                    name = body['name']
                if 'flavour' in body:
                    flavour = body['flavour']
                if 'type' in body:
                    type = body['type']
                if 'weight' in body:
                    weight = float(body['weight'])
                if 'price' in body:
                    price = float(body['price'])
                if 'manufacture_date' in body:
                    manufacture_date=parse_date(body['manufacture_date'])
                if 'expiry_date' in body:
                    expiry_date = parse_date(body['expiry_date'])
                icecream.save()
                return JsonResponse({
                    'message':'Icecream update successfully'
                },status = 200)
            except(ValueError,TypeError):
                return JsonResponse({
                    'error': 'Invalid data'
                },status = 400)

@basic_auth_required
def icecream_deletion(request,id = id):
    if id is None:
        return JsonResponse({'message': 'Please enter the icecream id'},status = 404)
    
    icecream = get_object_or_404(Icecream,id = id)
    icecream.delete()
    return JsonResponse({'message': 'icecream deleted successfully'})                

