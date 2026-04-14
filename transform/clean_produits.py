import pandas as pd

def transform_produits(df):
    print("--- Nettoyage des Produits en cours... ---")
    
    # R1 : Harmoniser la casse des catégories (ex: "electronique" -> "Electronique")
    # On met la première lettre en majuscule pour que tout soit pareil
    df['categorie'] = df['categorie'].str.strip().str.capitalize()
    
    # R2 : Gérer les prix catalogue nuls
    # Si le prix est vide, on peut mettre 0.0 ou une valeur par défaut
    df['prix_catalogue'] = pd.to_numeric(df['prix_catalogue'], errors='coerce').fillna(0.0)
    
    # R3 : Marquer les produits actifs/inactifs proprement
    df['actif'] = df['actif'].fillna(True)
    
    print(f"✅ Nettoyage produits : {len(df)} articles traités.")
    return df