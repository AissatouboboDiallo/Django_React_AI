from django.urls import path, include
from rest_framework import routers 
from AI.views import ListeClients 
router = routers.SimpleRouter()

router.register('clients',ListeClients, basename='list-clients' )

urlpatterns = [
    path('api/', include(router.urls)),
]
