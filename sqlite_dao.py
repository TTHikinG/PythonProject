# sqlite_dao.py - Gestion SQLite
import sqlite3
from models import Produit, Client
from database import DatabaseDAO

class SQLiteDAO(DatabaseDAO):
    def __init__(self, db_name="boutique.db"):
        self.db_name = db_name
        self.conn = None
    
    def connect(self):
        """Établit la connexion à SQLite"""
        self.conn = sqlite3.connect(self.db_name)
        self.conn.row_factory = sqlite3.Row
        return self.conn
    
    def init_db(self):
        """Crée les tables si elles n'existent pas"""
        self.connect()
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        ''')
        
        self.conn.commit()
        print("Base SQLite initialisée avec succès")
    
    def ajouter_produit(self, produit):
        """Ajoute un produit à la base SQLite"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )
            self.conn.commit()
            produit.id = cursor.lastrowid
            print(f"Produit ajouté: {produit}")
            return True
        except Exception as e:
            print(f"Erreur lors de l'ajout du produit: {e}")
            return False
    
    def ajouter_client(self, client):
        """Ajoute un client à la base SQLite"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )
            self.conn.commit()
            client.id = cursor.lastrowid
            print(f"Client ajouté: {client}")
            return True
        except sqlite3.IntegrityError:
            print(f"L'email '{client.email}' existe déjà")
            return False
        except Exception as e:
            print(f"Erreur lors de l'ajout du client: {e}")
            return False
    
    def lister_produits(self):
        """Retourne tous les produits"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM produits")
            rows = cursor.fetchall()
            
            produits = []
            for row in rows:
                produits.append(Produit.from_tuple(row))
            
            return produits
        except Exception as e:
            print(f"Erreur lors de la récupération des produits: {e}")
            return []
    
    def lister_clients(self):
        """Retourne tous les clients"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM clients")
            rows = cursor.fetchall()
            
            clients = []
            for row in rows:
                clients.append(Client.from_tuple(row))
            
            return clients
        except Exception as e:
            print(f"Erreur lors de la récupération des clients: {e}")
            return []
    
    def rechercher_client_par_email(self, email):
        """Recherche un client par son email"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM clients WHERE email = ?", (email,))
            row = cursor.fetchone()
            
            if row:
                return Client.from_tuple(row)
            else:
                print(f"Aucun client trouvé avec l'email: {email}")
                return None
        except Exception as e:
            print(f"Erreur lors de la recherche: {e}")
            return None
    
    def modifier_prix_produit(self, produit_id, nouveau_prix):
        """Modifie le prix d'un produit"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "UPDATE produits SET prix = ? WHERE id = ?",
                (nouveau_prix, produit_id)
            )
            self.conn.commit()
            
            if cursor.rowcount > 0:
                print(f"Prix du produit {produit_id} modifié à {nouveau_prix}")
                return True
            else:
                print(f"Produit {produit_id} non trouvé")
                return False
        except Exception as e:
            print(f"Erreur lors de la modification: {e}")
            return False
    
    def fermer_connexion(self):
        """Ferme la connexion SQLite"""
        if self.conn:
            self.conn.close()
            print("Connexion SQLite fermée")