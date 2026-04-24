import jwt
from django.conf import settings
from users.models import User

class JWTAuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.user = None

        auth_header = request.headers.get('Authorization')

        if auth_header:
            try:
                token = auth_header.split()[1]
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
                user = User.objects.get(id=payload["user_id"], is_active=True)
                request.user = user
            except:
                request.user = None

        return self.get_response(request)