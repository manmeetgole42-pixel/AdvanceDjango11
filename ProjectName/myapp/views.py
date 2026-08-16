from django.http import HttpResponse
from rest_framework.decorators import api_view
from .serializer import InfoSerializer
from rest_framework.response import Response
from rest_framework.status import * 
from .serializer import ProdSerializer
from .models import Product

@api_view(['POST'])
def index(request):
    data1 = InfoSerializer(data = request.data) 
    if data1.is_valid():
            data1.save()
            return Response({
                "status":True,
                "message":"data is saved into db",
                "code": HTTP_201_CREATED
            })
    else:
            return Response({
                "status":False,
                "message":"invalid data",
                "code" : HTTP_406_NOT_ACCEPTABLE
            })

@api_view(['Post'])
def check(request):
    details = ProdSerializer(data=request.data)
    if details.is_valid():
        details.save()
        return Response({
            "status": True,
            "message":"Details is saved in database",
            "code" : HTTP_201_CREATED
        })
    else:
        return Response({
            "status":False,
            "message":"Details is invalid",   
            "code" : HTTP_400_BAD_REQUEST
    })

@api_view(['GET'])
def getProduct(request):
     data = Product.objects.all()
     prod = ProdSerializer(data,many=True)
     return Response({
          "status":HTTP_200_OK,
          "data":prod.data
     })