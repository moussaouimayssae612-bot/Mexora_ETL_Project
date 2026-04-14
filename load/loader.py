import pandas as pd
from sqlalchemy import create_engine, text
import urllib.parse

# --- CONFIGURATION CONNEXION ---
user = "postgres"
password = "mayssae123" # <--- Mets ton vrai mot de passe ici
safe_password = urllib.parse.quote_plus(password)
host = "localhost"
port = "5432"
db_name = "mexora_db"

DATABASE_URL = f"postgresql://{user}:{safe_password}@{host}:{port}/{db_name}"
engine = create_engine(DATABASE_URL)

def charger_dimension(df, table_name):
    """Vide et remplit les tables de dimensions (Temps, Client, Produit)"""
    print(f"📥 Chargement dimension : {table_name}")
    try:
        with engine.connect() as connection:
            # TRUNCATE vide la table en respectant les contraintes SQL
            connection.execute(text(f"TRUNCATE TABLE dwh_mexora.{table_name} CASCADE;"))
            connection.commit()
        
        df.to_sql(name=table_name, con=engine, schema='dwh_mexora', if_exists='append', index=False)
        print(f"✅ {len(df)} lignes insérées dans {table_name}")
    except Exception as e:
        print(f"❌ Erreur sur {table_name} : {e}")

def charger_faits(df, table_name):
    """Charge les transactions finales dans fait_ventes"""
    print(f"📊 Chargement des faits : {table_name}")
    try:
        with engine.connect() as connection:
            connection.execute(text(f"TRUNCATE TABLE dwh_mexora.{table_name} CASCADE;"))
            connection.commit()
            
        df.to_sql(name=table_name, con=engine, schema='dwh_mexora', if_exists='append', index=False)
        print(f"✅ {len(df)} ventes chargées !")
    except Exception as e:
        print(f"❌ Erreur sur les faits : {e}")