from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import CreateProductSerializer


# Create your views here.

from django.http import JsonResponse
from products.models import Product

def HelloView(request):
    print(request.headers)
    return JsonResponse({"hello":"NAME"})

def HelloName(request,username):
    p = Product.objects.all()
    print(p[1].__dict__)
    return JsonResponse({"hello":username})

@api_view(['POST'])
def createProduct(request):
    serializer = CreateProductSerializer(data = request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)

