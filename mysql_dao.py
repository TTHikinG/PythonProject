# mysql_dao.py - Gestion MySQL
import mysql.connector
from mysql.connector import Error
from models import Produit, Client
from database import DatabaseDAO

class MySQLDAO(DatabaseDAO):
    def __init__(self, host="localhost", user="root", password="", database="boutique"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.conn = None
    
    def connect(self):
        """Établit la connexion à MySQL"""
        try:
            self.conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            print("Connexion MySQL établie")
            return self.conn
        except Error as e:
            print(f"Erreur de connexion MySQL: {e}")
            return None
    
    def init_db(self):
        """Crée la base et les tables si elles n'existent pas"""
        try:
            # D'abord, se connecter sans spécifier la base
            temp_conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password
            )
            cursor = temp_conn.cursor()
            
            # Créer la base si elle n'existe pas
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
            cursor.execute(f"USE {self.database}")
            
            # Créer la table produits
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    prix DECIMAL(10, 2) NOT NULL
                )
            ''')
            
            # Créer la table clients
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(100) NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL
                )
            ''')
            
            temp_conn.commit()
            temp_conn.close()
            
            # Maintenant connecter à la base créée
            self.connect()
            print("Base MySQL initialisée avec succès")
            
        except Error as e:
            print(f"Erreur lors de l'initialisation MySQL: {e}")
    
    def ajouter_produit(self, produit):
        """Ajoute un produit à la base MySQL"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix)
            )
            self.conn.commit()
            produit.id = cursor.lastrowid
            print(f"Produit ajouté: {produit}")
            return True
        except Error as e:
            print(f"Erreur lors de l'ajout du produit: {e}")
            return False
    
    def ajouter_client(self, client):
        """Ajoute un client à la base MySQL"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO clients (nom, email) VALUES (%s, %s)",
                (client.nom, client.email)
            )
            self.conn.commit()
            client.id = cursor.lastrowid
            print(f"Client ajouté: {client}")
            return True
        except mysql.connector.IntegrityError:
            print(f"L'email '{client.email}' existe déjà")
            return False
        except Error as e:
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
        except Error as e:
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
        except Error as e:
            print(f"Erreur lors de la récupération des clients: {e}")
            return []
    
    def rechercher_client_par_email(self, email):
        """Recherche un client par son email"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM clients WHERE email = %s", (email,))
            row = cursor.fetchone()
            
            if row:
                return Client.from_tuple(row)
            else:
                print(f"Aucun client trouvé avec l'email: {email}")
                return None
        except Error as e:
            print(f"Erreur lors de la recherche: {e}")
            return None
    
    def modifier_prix_produit(self, produit_id, nouveau_prix):
        """Modifie le prix d'un produit"""
        try:
            cursor = self.conn.cursor()
            cursor.execute(
                "UPDATE produits SET prix = %s WHERE id = %s",
                (nouveau_prix, produit_id)
            )
            self.conn.commit()
            
            if cursor.rowcount > 0:
                print(f"Prix du produit {produit_id} modifié à {nouveau_prix}")
                return True
            else:
                print(f"Produit {produit_id} non trouvé")
                return False
        except Error as e:
            print(f"Erreur lors de la modification: {e}")
            return False
    
    def fermer_connexion(self):
        """Ferme la connexion MySQL"""
        if self.conn and self.conn.is_connected():
            self.conn.close()
            print("Connexion MySQL fermée")