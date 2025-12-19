# models.py - Définition des classes métier
class Produit:
    def __init__(self, id=None, nom=None, prix=None):
        self.id = id
        self.nom = nom
        self.prix = prix
    
    def __str__(self):
        return f"Produit(id={self.id}, nom='{self.nom}', prix={self.prix})"
    
    @classmethod
    def from_tuple(cls, data):
        """Crée un objet Produit à partir d'un tuple (id, nom, prix)"""
        if data:
            return cls(id=data[0], nom=data[1], prix=data[2])
        return None


class Client:
    def __init__(self, id=None, nom=None, email=None):
        self.id = id
        self.nom = nom
        self.email = email
    
    def __str__(self):
        return f"Client(id={self.id}, nom='{self.nom}', email='{self.email}')"
    
    @classmethod
    def from_tuple(cls, data):
        """Crée un objet Client à partir d'un tuple (id, nom, email)"""
        if data:
            return cls(id=data[0], nom=data[1], email=data[2])
        return None