import pandas as pd

def build_dim_temps(date_debut='2024-01-01', date_fin='2024-12-31'):
    """Génère un calendrier complet pour l'analyse"""
    dates = pd.date_range(start=date_debut, end=date_fin)
    
    df = pd.DataFrame({
        'id_date': dates.strftime('%Y%m%d').astype(int), # Format 20241115
        'date_complete': dates,
        'jour': dates.day,
        'mois': dates.month,
        'annee': dates.year,
        'libelle_mois': dates.strftime('%B'),
        'est_weekend': dates.dayofweek >= 5
    })
    
    # Exemple de règle pour le Ramadan (dates à adapter selon l'année)
    # Pour 2024, le Ramadan était environ du 10 Mars au 9 Avril
    df['periode_ramadan'] = df['date_complete'].between('2024-03-10', '2024-04-09')
    
    print("✅ Dimension Temps générée.")
    return df