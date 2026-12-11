from rest_framework import serializers
from . models import OrderDetail

class OrderDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderDetail
        fields = '__all__'