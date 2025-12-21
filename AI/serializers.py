from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import Client

class ClientsSerializer(ModelSerializer):

    class Meta:
        model = Client
        fields = ['id', 'nom', 'email']
    