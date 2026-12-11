from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from . models import Cart
from .serializers import CartSerializer
@api_view(['GET','POST'])
def cart_list(request):
    if request.method == 'GET':
        cart = Cart.objects.all()
        serializer = CartSerializer(cart, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        customer_id = request.data.get('CustomerId')
        product_id = request.data.get('ProductId')
        quantity = int(request.data.get('Quantity', 1))

        cart = Cart.objects.filter(
            CustomerId_id=customer_id,
            ProductId_id=product_id
        ).first()

        if cart:
            cart.Quantity += quantity
            cart.save()
            return Response(CartSerializer(cart).data)

        serializer = CartSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(['GET','PUT','DELETE'])
def cart_detail(request,id):
    try:
        cart = Cart.objects.get(CartId=id)
    except Cart.DoesNotExist:
        return Response({'message': 'cart does not exist'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CartSerializer(cart)
        return Response(serializer.data)
    if request.method == 'PUT':
        serializer = CartSerializer(cart, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    if request.method == 'DELETE':
        cart.delete()
        return Response({'message': 'cart deleted'}, status=status.HTTP_200_OK)

@api_view(['DELETE'])
def clear_cart(request, customer_id):

    Cart.objects.filter(CustomerId_id=customer_id).delete()

    return Response({
        'message': 'Customer cart cleared successfully'
    }, status=status.HTTP_200_OK)