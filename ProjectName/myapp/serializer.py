from rest_framework import serializers
from .models import Info
from .models import Product
class InfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Info
        fields = '__all__'

class ProdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'