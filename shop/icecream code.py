
import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .decorators import basic_auth_required
from .models import Flavour, Type, Icecream


@basic_auth_required
def flavour_api(request, id=None):

    
    if request.method == 'GET':

     name = request.GET.get('name')

     if not name:
        return JsonResponse({
            'message': 'Please enter a flavour'
        })

     flavours = Flavour.objects.filter(name__icontains=name)

     if not flavours.exists():
        return JsonResponse({
            'error': 'Invalid flavour. Flavour not found.'
        }, status=404)

     data = []

     for flavour in flavours:
        data.append({
            'id': flavour.id,
            'name': flavour.name
        })

     return JsonResponse({'flavours': data})
    
    elif request.method == 'POST':

        try:
            body = json.loads(request.body)

            flavour = Flavour.objects.create(
                name=body['name']
            )

            return JsonResponse({
                'message': 'Flavour created successfully',
                'id': flavour.id,
                'name': flavour.name
            }, status=201)

        except (json.JSONDecodeError, KeyError, TypeError):
            return JsonResponse({
                'error': 'Invalid data'
            }, status=400)

    
    elif request.method == 'PUT':

        if id is None:
            return JsonResponse({
                'error': 'Flavour ID required'
            }, status=400)

        try:
            body = json.loads(request.body)
            flavour = get_object_or_404(Flavour, id=id)

            if 'name' in body:
                flavour.name = body['name']

            flavour.save()

            return JsonResponse({
                'message': 'Flavour updated successfully'
            })

        except (json.JSONDecodeError, TypeError):
            return JsonResponse({
                'error': 'Invalid data'
            }, status=400)

    
    elif request.method == 'DELETE':

        if id is None:
            return JsonResponse({
                'error': 'Flavour ID required'
            }, status=400)

        flavour = get_object_or_404(Flavour, id=id)
        flavour.delete()

        return JsonResponse({
            'message': 'Flavour deleted successfully'
        })

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)

@basic_auth_required
def type_api(request, id=None):

    if request.method == 'GET':

        name = request.GET.get('name')

        if not name:
            return JsonResponse({
                'message': 'Please enter a type'
            })

        types = Type.objects.filter(name__icontains=name)

        if not types.exists():
            return JsonResponse({
                'error': 'Invalid type. Type not found.'
            }, status=404)

        data = []

        for type_obj in types:
            data.append({
                'id': type_obj.id,
                'name': type_obj.name
            })

        return JsonResponse({'types': data})


    elif request.method == 'POST':
        try:
            body = json.loads(request.body)
            type_obj = Type.objects.create(name=body['name'])

            return JsonResponse({
                'message': 'Type created successfully',
                'id': type_obj.id,
                'name': type_obj.name
            }, status=201)

        except (json.JSONDecodeError, KeyError, TypeError):
            return JsonResponse({'error': 'Invalid data'}, status=400)

    elif request.method == 'PUT':
        if id is None:
            return JsonResponse({'error': 'Type ID required'}, status=400)

        try:
            body = json.loads(request.body)
            type_obj = get_object_or_404(Type, id=id)

            if 'name' in body:
                type_obj.name = body['name']

            type_obj.save()

            return JsonResponse({'message': 'Type updated successfully'})

        except (json.JSONDecodeError, TypeError):
            return JsonResponse({'error': 'Invalid data'}, status=400)

    elif request.method == 'DELETE':
        if id is None:
            return JsonResponse({'error': 'Type ID required'}, status=400)

        type_obj = get_object_or_404(Type, id=id)
        type_obj.delete()

        return JsonResponse({'message': 'Type deleted successfully'})

    return JsonResponse({'error': 'Method not allowed'}, status=405)

from django.utils.dateparse import parse_date

@basic_auth_required
def icecream_api(request, id=None):



    if request.method == 'GET':

        if id is not None:

            icecream = get_object_or_404(
                Icecream.objects.select_related('flavour', 'type'),
                id=id
            )

            return JsonResponse({
                'id': icecream.id,
                'name': icecream.name,
                'flavour': icecream.flavour.id,
                'flavour_name': icecream.flavour.name,
                'type': icecream.type.id,
                'type_name': icecream.type.name,
                'weight': icecream.weight,
                'price': icecream.price,
                'manufacture_date': str(icecream.manufacture_date),
                'expiry_date': str(icecream.expiry_date)
            })

        flavour_name = request.GET.get('flavour')
        type_name = request.GET.get('type')

        icecreams = Icecream.objects.select_related(
            'flavour', 'type'
        )

        if flavour_name:

            if not Flavour.objects.filter(
                name__iexact=flavour_name
            ).exists():

                return JsonResponse({
                    'message': f"Flavour '{flavour_name}' not found"
                }, status=404)

            icecreams = icecreams.filter(
                flavour__name__iexact=flavour_name
            )

        if type_name:

            if not Type.objects.filter(
                name__iexact=type_name
            ).exists():

                return JsonResponse({
                    'message': f"Type '{type_name}' not found"
                }, status=404)

            icecreams = icecreams.filter(
                type__name__iexact=type_name
            )

        data = []

        for icecream in icecreams:

            data.append({
                'id': icecream.id,
                'name': icecream.name,
                'flavour': icecream.flavour.id,
                'flavour_name': icecream.flavour.name,
                'type': icecream.type.id,
                'type_name': icecream.type.name,
                'weight': icecream.weight,
                'price': icecream.price,
                'manufacture_date': str(icecream.manufacture_date),
                'expiry_date': str(icecream.expiry_date)
            })

        if not data:
            return JsonResponse({
                'message': 'No ice creams found for the given search'
            }, status=404)

        return JsonResponse({
            'count': len(data),
            'icecreams': data
        })

    
    elif request.method == 'POST':
        try:
            body = json.loads(request.body)

            if not isinstance(body, dict):
                raise ValueError

            flavour = get_object_or_404(Flavour, id=body['flavour'])
            type_obj = get_object_or_404(Type, id=body['type'])

            manufacture_date = parse_date(body['manufacture_date'])
            expiry_date = parse_date(body['expiry_date'])

            if not manufacture_date or not expiry_date:
                raise ValueError

            if expiry_date < manufacture_date:
                return JsonResponse({
                    'error': 'Expiry date cannot be before manufacture date'
                }, status=400)

            icecream = Icecream.objects.create(
                name=body['name'],
                flavour=flavour,
                type=type_obj,
                weight=float(body['weight']),
                price=float(body['price']),
                manufacture_date=manufacture_date,
                expiry_date=expiry_date
            )

            return JsonResponse({
                'message': 'Ice cream created successfully',
                'id': icecream.id,
                'name': icecream.name
            }, status=201)

        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            return JsonResponse({'error': 'Invalid or missing data'}, status=400)

    
    elif request.method == 'PUT':
        if id is None:
            return JsonResponse({'error': 'Ice cream ID required'}, status=400)

        try:
            body = json.loads(request.body)

            if not isinstance(body, dict):
                raise ValueError

            icecream = get_object_or_404(Icecream, id=id)

            if 'name' in body:
                icecream.name = body['name']

            if 'flavour' in body:
                icecream.flavour = get_object_or_404(Flavour, id=body['flavour'])

            if 'type' in body:
                icecream.type = get_object_or_404(Type, id=body['type'])

            if 'weight' in body:
                icecream.weight = float(body['weight'])

            if 'price' in body:
                icecream.price = float(body['price'])

            if 'manufacture_date' in body:
                date = parse_date(body['manufacture_date'])
                if not date:
                    raise ValueError
                icecream.manufacture_date = date

            if 'expiry_date' in body:
                date = parse_date(body['expiry_date'])
                if not date:
                    raise ValueError
                icecream.expiry_date = date

            if icecream.expiry_date < icecream.manufacture_date:
                return JsonResponse({
                    'error': 'Expiry date cannot be before manufacture date'
                }, status=400)

            icecream.save()

            return JsonResponse({
                'message': 'Ice cream updated successfully'
            })

        except (json.JSONDecodeError, TypeError, ValueError):
            return JsonResponse({'error': 'Invalid data'}, status=400)
    
     
    elif request.method == 'PATCH':

        if not id:
            return JsonResponse(
                {"error": "Ice cream ID required"},
                status=400
            )

        try:
            icecream = Icecream.objects.get(id=id)
        except Icecream.DoesNotExist:
            return JsonResponse(
                {"error": "Ice cream not found"},
                status=404
            )

        try:
            data = json.loads(request.body)

            if not isinstance(data, dict) or not data:
                return JsonResponse(
                    {"error": "Provide fields to update"},
                    status=400
                )

            allowed_fields = [
                'name', 'flavour', 'type', 'weight',
                'price', 'Manufacture_date', 'expiry_date'
            ]

            for field in data:
                if field not in allowed_fields:
                    return JsonResponse(
                        {"error": f"Invalid field: {field}"},
                        status=400
                    )

            if 'flavour' in data:
                icecream.flavour = Flavour.objects.get(
                    id=data['flavour']
                )

            if 'type' in data:
                icecream.type = Type.objects.get(
                    id=data['type']
                )

            for field in [
                'name', 'weight', 'price',
                'Manufacture_date', 'expiry_date'
            ]:
                if field in data:
                    setattr(icecream, field, data[field])

            icecream.save()

            return JsonResponse({
                "message": "Ice cream updated successfully",
                "id": icecream.id,
                "name": icecream.name,
                "flavour": icecream.flavour.name,
                "type": icecream.type.name,
                "weight": icecream.weight,
                "price": icecream.price,
                "manufacture_date": str(icecream.manufacture_date),
                "expiry_date": str(icecream.expiry_date)
            })

        except (
            ValueError,
            TypeError,
            Flavour.DoesNotExist,
            Type.DoesNotExist
        ):
            return JsonResponse(
                {"error": "Invalid input or related record"},
                status=400
            )
   
    
    elif request.method == 'DELETE':
        if id is None:
            return JsonResponse({'error': 'Ice cream ID required'}, status=400)

        icecream = get_object_or_404(Icecream, id=id)
        icecream.delete()

        return JsonResponse({
            'message': 'Ice cream deleted successfully'
        })

    return JsonResponse({'error': 'Method not allowed'}, status=405)

from django.utils import timezone

@basic_auth_required
def delete_expired_icecreams(request):

    if request.method == 'DELETE':

        today = timezone.localdate()

        expired_icecreams = Icecream.objects.filter(
            expiry_date__lt=today
        )

        count = expired_icecreams.count()

        expired_icecreams.delete()

        return JsonResponse({
            'message': 'Expired ice creams deleted successfully',
            'deleted_count': count
        })

    return JsonResponse({
        'error': 'Method not allowed'
    }, status=405)
