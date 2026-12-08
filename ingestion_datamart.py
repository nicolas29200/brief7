import pandas as pd
from sqlalchemy import text
from schema_definition import engine

# Chargement des données nettoyées et renommage selon le schéma
df = pd.read_parquet("data/insurance_clean.parquet")
df = df.rename(columns={
    "age": "age",
    "sex": "sexe",
    "children": "nb_enfants",
    "bmi": "bmi",
    "smoker": "fumeur",
    "region": "nom_region",
})
df["fumeur"] = df["fumeur"] == "yes"

cols_client = ["age", "sexe", "nb_enfants"]
cols_sante = ["bmi", "fumeur"]
cols_region = ["nom_region"]

# 1. Dédupliquer les combinaisons uniques de chaque dimension
# Dimension client
dim_client = df[cols_client].drop_duplicates().reset_index(drop=True)
dim_client["client_key"] = range(1, len(dim_client) + 1)
# Dimension santé
dim_sante = df[cols_sante].drop_duplicates().reset_index(drop=True)
dim_sante["sante_key"] = range(1, len(dim_sante) + 1)
# Dimension région
dim_region = df[cols_region].drop_duplicates().reset_index(drop=True)
dim_region["region_key"] = range(1, len(dim_region) + 1)

# 2. Raccrocher les clés techniques à la table de faits via des jointures many-to-one
fct = df.merge(dim_client, on=cols_client, how="left", validate="many_to_one")
fct = fct.merge(dim_sante, on=cols_sante, how="left", validate="many_to_one")
fct = fct.merge(dim_region, on=cols_region, how="left", validate="many_to_one")
fct = fct[["client_key", "sante_key", "region_key", "charges"]]

# 3. Chargement en base (vidage préalable pour pouvoir relancer le script)
with engine.begin() as conn:
    conn.execute(text(
        "TRUNCATE fact_frais_medicaux, dim_client, dim_sante, dim_region RESTART IDENTITY CASCADE"
    ))
    dim_client.to_sql("dim_client", conn, if_exists="append", index=False)
    dim_sante.to_sql("dim_sante", conn, if_exists="append", index=False)
    dim_region.to_sql("dim_region", conn, if_exists="append", index=False)
    fct.to_sql("fact_frais_medicaux", conn, if_exists="append", index=False)

print(f"dim_client : {len(dim_client)} | dim_sante : {len(dim_sante)} | "
      f"dim_region : {len(dim_region)} | fact_frais_medicaux : {len(fct)}")

