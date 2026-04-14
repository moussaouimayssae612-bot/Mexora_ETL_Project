import pandas as pd

def transform_clients(df):
    # R1 : Supprimer les doublons par email
    df = df.drop_duplicates(subset=['email'], keep='last')
    
    # R2 : Sexe (On transforme 'm', '1', 'homme' en 'M')
    mapping_sexe = {'m': 'M', '1': 'M', 'homme': 'M', 'f': 'F', '0': 'F', 'femme': 'F'}
    df['sexe'] = df['sexe'].str.lower().map(mapping_sexe).fillna('Inconnu')
    
    # R3 : Age (On calcule l'âge et on vérifie s'il est entre 16 et 100 ans)
    df['date_naissance'] = pd.to_datetime(df['date_naissance'], errors='coerce')
    # (On fera le calcul précis de l'âge plus tard si besoin)
    
    return df