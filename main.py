from extract.extractor import extract_commandes, extract_produits, extract_clients
from transform.clean_commandes import transform_commandes
from transform.clean_clients import transform_clients
from transform.clean_produits import transform_produits
from transform.build_dimension import build_dim_temps
from load.loader import charger_dimension, charger_faits

def run_pipeline():
    print("--- 🚀 DÉMARRAGE DU PIPELINE MEXORA ---")

    # 1. EXTRACTION
    df_cmds = extract_commandes('data/commandes_mexora.csv')
    df_clts = extract_clients('data/clients_mexora.csv')
    df_prods = extract_produits('data/produits_mexora.json')

    # 2. TRANSFORMATION
    df_cmds_clean = transform_commandes(df_cmds)
    df_clts_clean = transform_clients(df_clts)
    df_prods_clean = transform_produits(df_prods)
    df_temps = build_dim_temps()

    # 3. CHARGEMENT (LOAD)
    # L'ordre est vital à cause des contraintes REFERENCES
    charger_dimension(df_temps, 'dim_temps')
    charger_dimension(df_clts_clean, 'dim_client')
    charger_dimension(df_prods_clean, 'dim_produit')
    
    # On finit par la table de faits au centre de l'étoile
    charger_faits(df_cmds_clean, 'fait_ventes')

    print("--- ✨ TOUT EST DANS POSTGRESQL ! ---")

if __name__ == "__main__":
    run_pipeline()