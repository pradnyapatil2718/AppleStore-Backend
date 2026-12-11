from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response

from . import serializers
from .models import OrderDetail
from .serializers import OrderDetailsSerializer
from rest_framework.decorators import api_view

@api_view(['GET','POST'])
def orderdetail_list(request):
    if request.method == 'GET':
        order_details = OrderDetail.objects.all()
        serializer = OrderDetailsSerializer(order_details, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = OrderDetailsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
def orderdetails_details(request,id):
    try:
        order_detail = OrderDetail.objects.get(OrderDetailId=id)
    except OrderDetail.DoesNotExist:
        return Response({"message":"Order detail does not exist"},
                        status=status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':
        serializers = OrderDetailsSerializer(order_detail)
        return Response(serializers.data)

    if request.method == 'PUT':
        serializers = OrderDetailsSerializer(order_detail, data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        order_detail.delete()
        return Response({"message":"Order detail deleted"},)

