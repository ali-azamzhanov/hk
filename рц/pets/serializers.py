from rest_framework import serializers
from .models import Pet

class PetSerializer(serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Pet
        fields = ('id','name','type','birth_date','owner','created_at')
        read_only_fields = ('id','owner','created_at')
