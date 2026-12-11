from django.db import transaction
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view

from .models import Payment
from .serializers import PaymentSerializer
from Customer.views import get_authenticated_customer
from Orders.models import Orders
from OrderDetails.models import OrderDetail
from Product.models import Product


@api_view(['GET', 'POST'])
def payment_list(request, flag):

    if flag == 1:
        if request.method == 'GET':
            payments = Payment.objects.all()
            serializer = PaymentSerializer(payments, many=True)
            return Response(serializer.data)

        return Response(
            {"message": "Admin cannot create customer payments"},
            status=status.HTTP_403_FORBIDDEN
        )

    elif flag == 2:
        customer = get_authenticated_customer(request)

        if not customer:
            return Response(
                {"message": "Valid customer token required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if request.method == 'GET':
            payments = Payment.objects.filter(OrderId__CustomerId=customer)
            serializer = PaymentSerializer(payments, many=True)
            return Response(serializer.data)

        serializer = PaymentSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            with transaction.atomic():
                order_id = request.data.get('OrderId')

                order = Orders.objects.select_for_update().get(
                    OrderId=order_id,
                    CustomerId=customer
                )

                if Payment.objects.filter(OrderId=order).exists():
                    return Response(
                        {"message": "Payment already exists for this order"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                if serializer.validated_data['Amount'] != order.TotalAmount:
                    return Response(
                        {"message": "Payment amount does not match order total"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                order_details = OrderDetail.objects.filter(OrderId=order)

                if not order_details.exists():
                    return Response(
                        {"message": "No order details found"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                product_quantities = {}

                for item in order_details:
                    product_id = item.ProductId_id
                    product_quantities[product_id] = (
                        product_quantities.get(product_id, 0) + item.Quantity
                    )

                products = Product.objects.select_for_update().filter(
                    ProductId__in=product_quantities.keys()
                ).order_by('ProductId')

                product_dict = {
                    product.ProductId: product
                    for product in products
                }

                if len(product_dict) != len(product_quantities):
                    return Response(
                        {"message": "One or more products were not found"},
                        status=status.HTTP_404_NOT_FOUND
                    )

                for product_id, quantity in product_quantities.items():
                    product = product_dict[product_id]

                    if product.Quantity < quantity:
                        return Response(
                            {"message": f"Insufficient stock for {product.ProductName}"},
                            status=status.HTTP_400_BAD_REQUEST
                        )

                for product_id, quantity in product_quantities.items():
                    product = product_dict[product_id]
                    product.Quantity -= quantity
                    product.save(update_fields=['Quantity'])

                payment = serializer.save()

                return Response(
                    PaymentSerializer(payment).data,
                    status=status.HTTP_201_CREATED
                )

        except Orders.DoesNotExist:
            return Response(
                {"message": "Order not found or does not belong to this customer"},
                status=status.HTTP_404_NOT_FOUND
            )

    return Response(
        {"message": "Invalid flag"},
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['GET', 'PUT', 'DELETE'])
def payment_detail(request, id, flag):

    if flag == 1:
        try:
            payment = Payment.objects.get(PaymentId=id)
        except Payment.DoesNotExist:
            return Response(
                {"message": "Payment does not exist"},
                status=status.HTTP_404_NOT_FOUND
            )

        if request.method == 'GET':
            return Response(PaymentSerializer(payment).data)

        if request.method == 'PUT':
            serializer = PaymentSerializer(payment, data=request.data)

            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        if request.method == 'DELETE':
            payment.delete()
            return Response({"message": "Payment deleted"})

    elif flag == 2:
        customer = get_authenticated_customer(request)

        if not customer:
            return Response(
                {"message": "Valid customer token required"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if request.method != 'GET':
            return Response(
                {"message": "Customer cannot modify payments"},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            payment = Payment.objects.get(
                PaymentId=id,
                OrderId__CustomerId=customer
            )
        except Payment.DoesNotExist:
            return Response(
                {"message": "Payment does not exist"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(PaymentSerializer(payment).data)

    return Response(
        {"message": "Invalid flag"},
        status=status.HTTP_400_BAD_REQUEST
    )