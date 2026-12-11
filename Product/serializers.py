
from rest_framework import serializers
from .models import Product
from django.core.files.storage import default_storage

class ProductSerializer(serializers.ModelSerializer):

    ImageFile = serializers.ImageField(write_only=True, required=False)

    class Meta:
        model = Product
        fields = '__all__'

    def create(self, validated_data):
        image = validated_data.pop('ImageFile', None)

        if image:
            filename = default_storage.save('product/' + image.name, image)
            validated_data['ProductImage'] = filename.split('/')[-1]

        return Product.objects.create(**validated_data)

    def update(self, instance, validated_data):
        image = validated_data.pop('ImageFile', None)

        for key, value in validated_data.items():
            setattr(instance, key, value)

        if image:
            filename = default_storage.save('product/' + image.name, image)
            instance.ProductImage = filename.split('/')[-1]

        instance.save()
        return instance
