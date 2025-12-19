# database.py - Interface commune pour les DAO
from abc import ABC, abstractmethod

class DatabaseDAO(ABC):
    """Interface abstraite pour les opérations CRUD"""
    
    @abstractmethod
    def init_db(self):
        """Initialise la base de données"""
        pass
    
    @abstractmethod
    def ajouter_produit(self, produit):
        """Ajoute un produit à la base"""
        pass
    
    @abstractmethod
    def ajouter_client(self, client):
        """Ajoute un client à la base"""
        pass
    
    @abstractmethod
    def lister_produits(self):
        """Retourne tous les produits"""
        pass
    
    @abstractmethod
    def lister_clients(self):
        """Retourne tous les clients"""
        pass
    
    @abstractmethod
    def rechercher_client_par_email(self, email):
        """Recherche un client par son email"""
        pass
    
    @abstractmethod
    def modifier_prix_produit(self, produit_id, nouveau_prix):
        """Modifie le prix d'un produit"""
        pass
    
    @abstractmethod
    def fermer_connexion(self):
        """Ferme la connexion à la base"""
        pass