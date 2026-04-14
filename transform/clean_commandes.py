import pandas as pd

def transform_commandes(df):
    # R1 : Supprimer les doublons (on garde la dernière version de la commande)
    df = df.drop_duplicates(subset=['id_commande'], keep='last')
    
    # R2 : Harmoniser les dates (mettre tout en format AAAA-MM-JJ)
    df['date_commande'] = pd.to_datetime(df['date_commande'], format='mixed', dayfirst=True, errors='coerce')
    df = df.dropna(subset=['date_commande']) # On enlève si la date est illisible
    
    # R3 : Villes (On met tout en MAJUSCULES pour l'instant)
    df['ville_livraison'] = df['ville_livraison'].str.strip().str.upper()
    
    # R5 & R6 : Supprimer les quantités <= 0 et les prix = 0
    df['quantite'] = df['quantite'].astype(float)
    df['prix_unitaire'] = df['prix_unitaire'].astype(float)
    df = df[(df['quantite'] > 0) & (df['prix_unitaire'] > 0)]
    
    # R7 : Remplacer les livreurs manquants par -1
    df['id_livreur'] = df['id_livreur'].fillna('-1')
    
    return df