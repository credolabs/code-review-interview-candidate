from functools import wraps

from django.http import JsonResponse

from .models import ApiToken


def require_token(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        header = request.headers.get("Authorization", "")
        prefix, _, key = header.partition(" ")
        if prefix != "Token" or not key:
            return JsonResponse({"detail": "Authentication required."}, status=401)
        try:
            token = ApiToken.objects.select_related("user").get(key=key)
        except ApiToken.DoesNotExist:
            return JsonResponse({"detail": "Invalid token."}, status=401)
        request.user = token.user
        return view(request, *args, **kwargs)

    return wrapper
