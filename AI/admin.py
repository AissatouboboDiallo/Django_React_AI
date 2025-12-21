from django.contrib import admin
from .models import Client, Categorie, Produit

from .models import Achat_client_produit, Reduction_client_category, Program_fidelity

class ListClients(admin.ModelAdmin) : 
    list_display = ('nom','email')




admin.site.register(Client,ListClients)
admin.site.register(Categorie)
admin.site.register(Produit)
admin.site.register(Achat_client_produit)
admin.site.register(Reduction_client_category)
admin.site.register(Program_fidelity)
