# test_simple.py - Test rapide
from sqlite_dao import SQLiteDAO
from models import Produit, Client

def test_rapide():
    """Test rapide du fonctionnement"""
    print("Test rapide du système...")
    
    # Créer ou réutiliser la base
    dao = SQLiteDAO("boutique.db")
    dao.init_db()
    dao.connect()
    
    # Ajouter quelques exemples
    print("\n1. Ajout de produits:")
    produits_test = [
        Produit(nom="Laptop", prix=899.99),
        Produit(nom="Souris", prix=29.99),
        Produit(nom="Clavier", prix=49.99),
    ]
    
    for p in produits_test:
        dao.ajouter_produit(p)
    
    print("\n2. Ajout de clients:")
    clients_test = [
        Client(nom="Alice Dupont", email="alice@email.com"),
        Client(nom="Bob Martin", email="bob@email.com"),
    ]
    
    for c in clients_test:
        dao.ajouter_client(c)
    
    print("\n3. Affichage des données:")
    
    # Lister produits
    produits = dao.lister_produits()
    print(f"\nProduits ({len(produits)}):")
    for p in produits:
        print(f"  {p}")
    
    # Lister clients
    clients = dao.lister_clients()
    print(f"\nClients ({len(clients)}):")
    for c in clients:
        print(f"  {c}")
    
    # Rechercher un client
    print("\n4. Recherche:")
    client = dao.rechercher_client_par_email("alice@email.com")
    if client:
        print(f"Client trouvé: {client}")
    
    # Modifier un prix
    print("\n5. Modification:")
    if produits:  # Si on a des produits
        dao.modifier_prix_produit(produits[0].id, 999.99)
    
    print("\nTest terminé avec succès!")
    dao.fermer_connexion()

if __name__ == "__main__":
    test_rapide()