from django.http import JsonResponse
from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer
 
def home(request):
    return JsonResponse({"framework": "Django"})
 
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("id")
    serializer_class = ProductSerializer
