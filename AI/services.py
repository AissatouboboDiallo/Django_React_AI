import os
import joblib
import pandas as pd
from typing import Dict

# -------------------------
# Chemins des fichiers
# -------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "AI/machine_learning/random_forest_statusAchat_model.pkl")
SCALER_STD_PATH = os.path.join(BASE_DIR, "AI/machine_learning/scaler_standard.pkl")
SCALER_MIN_PATH = os.path.join(BASE_DIR, "AI/machine_learning/scaler_minMax.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "AI/machine_learning/encoder_oneHot.pkl")

# -------------------------
# Chargement des objets ML
# -------------------------
model = joblib.load(MODEL_PATH)
scaler_std = joblib.load(SCALER_STD_PATH)
scaler_min = joblib.load(SCALER_MIN_PATH)
encoder = joblib.load(ENCODER_PATH)

# -------------------------
# Fonction de prédiction
# -------------------------
def predict_payment(raw_features: Dict):
    """
    raw_features attendu :
    {
        'age_client': int,
        'genre': int,
        'revenu_annuel': float,
        'nombre_achat': int,
        'time_passe_site': int,
        'program_fidelity': int,
        'reduction_obtenue': int,
        'category_produit': int
    }
    """

    # -------------------------
    # 1️⃣ Création des DataFrames (avec noms de colonnes)
    # -------------------------

    df_cat = pd.DataFrame(
        [[raw_features['category_produit']]],
        columns=['category_produit']
    )

    df_min = pd.DataFrame(
        [[raw_features['age_client'], raw_features['reduction_obtenue']]],
        columns=['age_client', 'reduction_obtenue']
    )

    df_std = pd.DataFrame(
        [[
            raw_features['revenu_annuel'],
            raw_features['nombre_achat'],
            raw_features['time_passe_site']
        ]],
        columns=['revenu_annuel', 'nombre_achat', 'time_passe_site']
    )

    # -------------------------
    # 2️⃣ Transformations ML
    # -------------------------
    encoded_cat = encoder.transform(df_cat)
    scaled_min = scaler_min.transform(df_min)
    scaled_std = scaler_std.transform(df_std)

    # -------------------------
    # 3️⃣ Construction finale des features (ORDRE STRICT)
    # -------------------------
    features_final = pd.DataFrame(
        data=[
            [
                scaled_min[0, 0],                    # age_client
                raw_features['genre'],               # genre
                scaled_std[0, 0],                    # revenu_annuel
                scaled_std[0, 1],                    # nombre_achat
                scaled_std[0, 2],                    # time_passe_site
                raw_features['program_fidelity'],    # program_fidelity
                scaled_min[0, 1],                    # reduction_obtenue
                *encoded_cat[0]            # category_produit_0 → n
            ]
        ],
        columns=[
            'age_client',
            'genre',
            'revenu_annuel',
            'nombre_achat',
            'time_passe_site',
            'program_fidelity',
            'reduction_obtenue',
            'category_produit_0',
            'category_produit_1',
            'category_produit_2',
            'category_produit_3',
            'category_produit_4'
        ]
    )

    # -------------------------
    # 4️⃣ Prédiction
    # -------------------------
    pred = model.predict(features_final)[0]
    proba = model.predict_proba(features_final)[0][1]

    return {
        "va_payer": bool(pred),
        "probabilite": round(float(proba), 2)
    }

# -------------------------
# Test rapide
# -------------------------
if __name__ == "__main__":

    raw_features_test = {
        'age_client': 45,
        'genre': 1,
        'revenu_annuel': 100001.1234,
        'nombre_achat': 10,
        'time_passe_site': 30,
        'program_fidelity': 1,
        'reduction_obtenue': 3,
        'category_produit': 3
    }

    result = predict_payment(raw_features_test)
    print("Résultat prédiction :", result)
