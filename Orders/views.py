from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view

from . models import Orders
from . serializers import OrderSerializers
from rest_framework.response import Response

@api_view(['GET','POST'])
def order_list(request):
    if request.method == 'GET':
        orders = Orders.objects.all()
        serializer = OrderSerializers(orders,many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = OrderSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
def order_detail(request,id):
    try:
        order = Orders.objects.get(OrderId=id)
    except Orders.DoesNotExist:
        return Response({"message":"Order not found"},status=404)

    if request.method == 'GET':
        serializer = OrderSerializers(order)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = OrderSerializers(order,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        order.delete()
        return Response({"message":"Order Deleted"},status=200)




# Create your views here.
