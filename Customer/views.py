
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError
from .models import Customer
from .serializers import CustomerSerializer
from rest_framework_simplejwt.tokens import RefreshToken, AccessToken
from rest_framework_simplejwt.exceptions import TokenError

@api_view(['GET', 'POST'])
def customer_list(request):
    if request.method == 'GET':
        customer = Customer.objects.all()
        serializer = CustomerSerializer(customer, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


@api_view(['GET', 'PUT', 'DELETE'])
def customer_detail(request, id):

    customer = get_object_or_404(Customer, CustomerId=id)

    if request.method == 'GET':
        serializer = CustomerSerializer(customer)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = CustomerSerializer(customer, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    if request.method == 'DELETE':
        customer.delete()
        return Response({'message': 'Customer Deleted'})


@api_view(['POST'])
def customer_login(request):
    email = request.data.get('Email')
    password = request.data.get('Password')

    try:
        customer = Customer.objects.get(Email=email)

        if customer.Password == password:
            refresh = RefreshToken()
            refresh['customer_id'] = customer.CustomerId

            return Response({
                'message': 'Login successful',
                'customer_id': customer.CustomerId,
                'customer_name': customer.CustomerName,
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            })
        return Response({'message': 'Invalid email or password'}, status=401)

    except Customer.DoesNotExist:
        return Response({'message': 'Invalid email or password'}, status=401)
def get_authenticated_customer(request):
    auth_header = request.headers.get('Authorization')

    if not auth_header:
        return None

    parts = auth_header.split()

    if len(parts) != 2 or parts[0].lower() != 'bearer':
        return None

    try:
        token = AccessToken(parts[1])
        customer_id = token.get('customer_id')

        if not customer_id:
            return None

        customer = Customer.objects.get(CustomerId=customer_id)

        return customer

    except (TokenError, Customer.DoesNotExist, ValueError, TypeError):
        return None


