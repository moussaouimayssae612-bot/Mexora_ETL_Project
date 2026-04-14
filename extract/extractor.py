import pandas as pd  # On appelle la bibliothèque Pandas (notre outil de tableaux)
import json          # Pour lire le fichier des produits qui est spécial (JSON)

def extract_commandes(filepath):
    """Lit le fichier des ventes CSV"""
    # On force tout en 'str' (texte) au début pour ne pas que Python change les dates tout seul
    df = pd.read_csv(filepath, dtype=str) 
    print(f"✅ Succès : {len(df)} lignes lues dans le fichier des commandes.")
    return df

def extract_produits(filepath):
    """Lit le fichier des produits JSON"""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    # On transforme la liste 'produits' du JSON en un joli tableau
    df = pd.DataFrame(data['produits'])
    print(f"✅ Succès : {len(df)} produits trouvés dans le catalogue.")
    return df

def extract_clients(filepath):
    """Lit le fichier des clients CSV"""
    df = pd.read_csv(filepath, dtype=str)
    print(f"✅ Succès : {len(df)} clients enregistrés.")
    return df

def extract_regions(filepath):
    """Lit le fichier des régions CSV"""
    df = pd.read_csv(filepath, dtype=str)
    print(f"✅ Succès : {len(df)} régions trouvées.")
    return df