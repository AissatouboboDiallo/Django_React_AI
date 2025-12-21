from django.db import models

class Client(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom


    
class Categorie(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom
    
class Achat_client_produit(models.Model):
    age = models.IntegerField()
    genre=models.IntegerField()
    revenu_annuel = models.FloatField()
    nombre_achats=models.IntegerField()
    category_produit = models.IntegerField()
    time_passe_site=models.IntegerField()
    program_fidelity=models.IntegerField()
    reduction_obtenue=models.IntegerField()

class Program_fidelity(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    category_produit = models.ForeignKey(Categorie, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)


class Reduction_client_category(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    category_produit = models.ForeignKey(Categorie, on_delete=models.CASCADE)
    nbre_reduction=models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)


class Produit(models.Model):
    nom = models.CharField(max_length=100)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)
    prix = models.FloatField(null=False)

    def __str__(self):
        return self.nom


