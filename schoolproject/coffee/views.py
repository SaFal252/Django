from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Coffee
from .serializers import CoffeeSerializer


class CoffeeTest(APIView):

    def get(self, request):

        coffee = Coffee.objects.first()

        serializer = CoffeeSerializer(coffee)

        return Response(serializer.data)