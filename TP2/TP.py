from abc import ABC, abstractmethod
from dataclasses import dataclass

class Boisson(ABC):
    @abstractmethod
    def cout(self):
        pass
    @abstractmethod
    def description(self):
        pass
    
    def __add__(self, other):
        if isinstance(other,Boisson):
            return Menu(self,other)
        
    def facture(self):
        return f" commande : {self.description()} + Prix : {self.cout()}"
        
class Cafe(Boisson):
    def cout(self):
        return 2.0
    
    def description(self):
        return "cafe simple"

class The(Boisson):
    def cout(self):
        return 1.5
    
    def description(self):
        return "the"
# Classe décorateur de base
# Cette classe reçoit une boisson existante et pourra modifier son comportement.
class DecorateurBoisson(Boisson):

    def __init__(self, boisson):
        self._boisson = boisson
    
    

# Exemple : ajout de lait
class Lait(DecorateurBoisson):

    def cout(self):
        return self._boisson.cout() + 0.5

    def description(self):
        return self._boisson.description() + ", Lait"
    
    

# Exemple : ajout de sucre
class Sucre(DecorateurBoisson):

    def cout(self):
        return self._boisson.cout() + 0.2

    def description(self):
        return self._boisson.description() + ", Sucre"

class Caramel(DecorateurBoisson):
    def cout(self):
        return self._boisson.cout() + 0.8

    def description(self):
        return self._boisson.description() + ", caramel"

class Menu(Boisson):
    def __init__(self,Boisson1,Boisson2):
        self.b1 = Boisson1
        self.b2 = Boisson2
    
    
    def cout(self):
        return self.b1.cout() + self.b2.cout()
    
    def description(self):
        return f"{self.b1.description()} + {self.b2.description()}" 

class Client:
    nom : str
    num : int
    nb_py : int = 0

class Commande:
    def __init__(self, client):
        self.client = client
        self.boissons = []  

    def ajouter_boisson(self, boisson):
        if isinstance(boisson, Boisson):
            self.boissons.append(boisson) 

    def calculer_total(self):
        return sum(b.cout() for b in self.boissons) 

    def afficher_commande(self):
        print(f"Client: {self.client.nom}")
        for b in self.boissons:
            print(f"- {b.description()} : {b.cout()}€")
        print(f"Total à payer: {self.calculer_total()}€") 

class CommandeSurPlace(Commande):
    def afficher_commande(self):
        print("--- Commande sur place ")
        super().afficher_commande()

class CommandeEmporter(Commande):
    def afficher_commande(self):
        print("--- Commande emporter")
        super().afficher_commande()
    
class Fidelite:
    def ajouter_points(self, client, montant):
        points_gagnes = int(montant)
        client.points_fidelite += points_gagnes
        print(f"{points_gagnes} points ajoutés à {client.nom}!") 

class CommandeFidele(Commande, Fidelite):
    def valider_commande(self):
        total = self.calculer_total()
        self.ajouter_points(self.client, total) [cite: 226]
        print("Commande validée avec succès.")


# 1. Création du client
mon_client = Client("Ahmed", 101)

cafe_sucre_lait = Sucre(Lait(Cafe())) 
the_caramel = Caramel(The())         

ma_commande = CommandeFidele(mon_client)
ma_commande.ajouter_boisson(cafe_sucre_lait)
ma_commande.ajouter_boisson(the_caramel)

ma_commande.afficher_commande()
ma_commande.valider_commande()

print(f"Points de fidélité finaux: {mon_client.points_fidelite}")