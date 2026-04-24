from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User
from .services import hash_password, check_password, create_token
from .serializers import RegisterSerializer

@api_view(['POST'])
def register(request):
    data = request.data

    serializer = RegisterSerializer(data=data)
    serializer.is_valid(raise_exception=True)

    user = User.objects.create(
        email=data['email'],
        password_hash=hash_password(data['password']),
        first_name=data['first_name'],
        last_name=data['last_name'],
    )

    return Response({"id": user.id})


@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    try:
        user = User.objects.get(email=email, is_active=True)
    except User.DoesNotExist:
        return Response({"error": "Invalid credentials"}, status=401)

    if not check_password(password, user.password_hash):
        return Response({"error": "Invalid credentials"}, status=401)

    token = create_token(user)

    return Response({"token": token})


@api_view(['POST'])
def logout(request):
    return Response({"message": "Logged out"})


@api_view(['DELETE'])
def delete_me(request):
    user = request.user
    user.is_active = False
    user.save()
    return Response({"message": "deleted"})