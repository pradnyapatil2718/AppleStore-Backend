from django.core.files.storage import default_storage
from rest_framework import status
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import JSONParser, FormParser, MultiPartParser
from rest_framework.response import Response

from Product.serializers import ProductSerializer
from Product.models import Product
from Customer.views import get_authenticated_customer


@api_view(['GET', 'POST'])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def Product_list(request):

    if request.method == 'GET':


        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


    if request.method == 'POST':
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            image = serializer.validated_data.pop('ImageFile', None)

            if image:
                filename = default_storage.save(
                    'products/' + image.name,
                    image
                )
                serializer.validated_data['ProductImage'] = filename.split('/')[-1]

            product = serializer.save()

            return Response(
                ProductSerializer(product).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(['GET', 'PUT', 'DELETE'])
@parser_classes([MultiPartParser, FormParser, JSONParser])
def Product_detail(request, id, flag):

    try:
        product = Product.objects.get(ProductId=id)
    except Product.DoesNotExist:
        return Response(
            {'message': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if flag == 1:
        pass

    elif flag == 2:

        if request.method != 'GET':
            return Response(
                {'message': 'Customer cannot modify products'},
                status=status.HTTP_403_FORBIDDEN
            )

        customer = get_authenticated_customer(request)

        if not customer:
            return Response(
                {'message': 'Valid customer token required'},
                status=status.HTTP_401_UNAUTHORIZED
            )

    else:
        return Response(
            {'message': 'Invalid flag'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    if request.method == 'PUT':

        serializer = ProductSerializer(
            product,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            image = serializer.validated_data.pop('ImageFile', None)

            if image:
                filename = default_storage.save(
                    'products/' + image.name,
                    image
                )

                serializer.validated_data['ProductImage'] = filename.split('/')[-1]

            product = serializer.save()

            return Response(ProductSerializer(product).data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method == 'DELETE':
        product.delete()
        return Response({'message': 'Product deleted'})
