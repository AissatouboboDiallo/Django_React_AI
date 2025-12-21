from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.generics import ListAPIView
from .models import Client
from .serializers import ClientsSerializer
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet 


class ListeClients(ModelViewSet):
    queryset = Client.objects.all()
    serializer_class = ClientsSerializer
