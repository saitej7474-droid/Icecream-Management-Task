
import base64
import binascii
from functools import wraps
from django.http import JsonResponse
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt


def basic_auth_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        auth_header = request.headers.get('Authorization')

        if not auth_header:
            response = JsonResponse(
                {"error": "Authorization header missing"},
                status=401
            )
            response['WWW-Authenticate'] = 'Basic realm="IceCreamAPI"'
            return response

        try:
            auth_type, encoded_credentials = auth_header.split(' ', 1)

            if auth_type.lower() != 'basic':
                raise ValueError("Invalid authentication type")

            decoded_credentials = base64.b64decode(
                encoded_credentials,
                validate=True
            ).decode('utf-8')

            username, password = decoded_credentials.split(':', 1)

        except (ValueError, UnicodeDecodeError, binascii.Error):
            return JsonResponse(
                {"error": "Invalid authorization header"},
                status=401
            )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is None or not user.is_active:
            return JsonResponse(
                {"error": "Invalid username or password"},
                status=401
            )

        request.user = user

        return view_func(request, *args, **kwargs)

    return csrf_exempt(wrapper)
