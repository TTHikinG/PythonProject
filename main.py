# main.py - Programme principal avec menu
from models import Produit, Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO

def afficher_menu():
    """Affiche le menu principal"""
    print("\n" + "="*50)
    print("GESTION DE BOUTIQUE")
    print("="*50)
    print("1. Utiliser SQLite")
    print("2. Utiliser MySQL")
    print("3. Quitter")
    print("="*50)
    return input("Votre choix (1-3): ")

def afficher_sous_menu(db_type, dao):
    """Affiche le sous-menu des opérations"""
    while True:
        print(f"\n{'='*50}")
        print(f"BASE: {db_type}")
        print("="*50)
        print("1. Ajouter un produit")
        print("2. Ajouter un client")
        print("3. Lister tous les produits")
        print("4. Lister tous les clients")
        print("5. Rechercher un client par email")
        print("6. Modifier le prix d'un produit")
        print("7. Retour au menu principal")
        print("8. Quitter")
        print("="*50)
        
        choix = input("Votre choix (1-8): ")
        
        if choix == "1":
            # Ajouter produit
            nom = input("Nom du produit: ")
            try:
                prix = float(input("Prix: "))
                produit = Produit(nom=nom, prix=prix)
                dao.ajouter_produit(produit)
            except ValueError:
                print("Prix invalide")
        
        elif choix == "2":
            # Ajouter client
            nom = input("Nom du client: ")
            email = input("Email: ")
            client = Client(nom=nom, email=email)
            dao.ajouter_client(client)
        
        elif choix == "3":
            # Lister produits
            produits = dao.lister_produits()
            if produits:
                print(f"\nListe des produits ({len(produits)}):")
                for produit in produits:
                    print(f"  {produit}")
            else:
                print("Aucun produit enregistré")
        
        elif choix == "4":
            # Lister clients
            clients = dao.lister_clients()
            if clients:
                print(f"\nListe des clients ({len(clients)}):")
                for client in clients:
                    print(f"  {client}")
            else:
                print("Aucun client enregistré")
        
        elif choix == "5":
            # Rechercher client par email
            email = input("Email à rechercher: ")
            client = dao.rechercher_client_par_email(email)
            if client:
                print(f"Client trouvé: {client}")
        
        elif choix == "6":
            # Modifier prix produit
            try:
                produit_id = int(input("ID du produit: "))
                nouveau_prix = float(input("Nouveau prix: "))
                dao.modifier_prix_produit(produit_id, nouveau_prix)
            except ValueError:
                print("ID ou prix invalide")
        
        elif choix == "7":
            # Retour menu principal
            return True
        
        elif choix == "8":
            # Quitter complètement
            dao.fermer_connexion()
            print("Au revoir!")
            exit(0)
        
        else:
            print("Choix invalide")

def main():
    """Fonction principale"""
    print("="*50)
    print("TP - GESTION BOUTIQUE SQLite/MySQL")
    print("="*50)
    
    while True:
        choix = afficher_menu()
        
        if choix == "1":
            # SQLite
            print("\nInitialisation SQLite...")
            dao = SQLiteDAO("boutique.db")
            dao.init_db()
            dao.connect()
            afficher_sous_menu("SQLite", dao)
            dao.fermer_connexion()
        
        elif choix == "2":
            # MySQL
            print("\nInitialisation MySQL...")
            
            # Demander les paramètres de connexion
            host = input("Host (localhost): ") or "localhost"
            user = input("User (root): ") or "root"
            password = input("Password: ")
            database = input("Database (boutique): ") or "boutique"
            
            dao = MySQLDAO(host, user, password, database)
            dao.init_db()
            if dao.connect():
                afficher_sous_menu("MySQL", dao)
                dao.fermer_connexion()
        
        elif choix == "3":
            print("Au revoir!")
            break
        
        else:
            print("Choix invalide")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgramme interrompu")