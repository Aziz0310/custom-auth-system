from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import check_permission

@api_view(['GET'])
def orders_view(request):
    if not request.user:
        return Response({"detail": "Unauthorized"}, status=401)

    if not check_permission(request.user, "orders", "read"):
        return Response(status=403)

    return Response(["order1", "order2"])