import pickle
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import MinMaxScaler


class NBAPredictor:
    """
    Classe centralisée pour gérer les prédictions NBA.
    - Chargement du modèle
    - Normalisation des données
    - Prédictions paramètre par paramètre
    - Prédiction par nom dans un CSV
    """

    def __init__(self):
        """
        Charge une seule fois le modèle ML.
        Le chemin est résolu de façon ABSOLUE (portable Windows / Linux / Docker).
        """
        base_dir = Path(__file__).resolve().parent

        self.model_path = base_dir / "static" / "model" / "classifier.pikl"
        self.data_path = base_dir / "static" / "data" / "nba_logreg.csv"

        if not self.model_path.exists():
            raise FileNotFoundError(f"Model file not found: {self.model_path}")

        if not self.data_path.exists():
            raise FileNotFoundError(f"CSV file not found: {self.data_path}")

        with open(self.model_path, "rb") as f:
            self.model = pickle.load(f)

    # =========================
    # Préparation des paramètres
    # =========================
    @staticmethod
    def build_params(
        GP, MIN, PTS, FGM, FGA, FGP, PM, PA, PAP,
        FTM, FTA, FTP, OREB, DREB, REB, AST, STL, BLK, TOV
    ):
        """Prépare un array numpy 2D avec les paramètres."""
        return np.array([[
            float(GP), float(MIN), float(PTS), float(FGM), float(FGA),
            float(FGP), float(PM), float(PA), float(PAP),
            float(FTM), float(FTA), float(FTP),
            float(OREB), float(DREB), float(REB),
            float(AST), float(STL), float(BLK), float(TOV)
        ]], dtype=float)

    # =========================
    # Normalisation Min-Max
    # =========================
    @staticmethod
    def preprocess(arr):
        """Normalisation Min-Max robuste."""
        minimum = arr.min()
        maximum = arr.max()
        denom = maximum - minimum if maximum != minimum else 1.0
        return (arr - minimum) / denom

    # =========================
    # Prédiction sur un vecteur
    # =========================
    def predict_vector(self, vect):
        """Renvoie la prédiction brute."""
        return {"decision": self.model.predict(vect).tolist()}

    # =========================
    # Prédiction par paramètres
    # =========================
    def predict_params(self, *params):
        arr = self.build_params(*params)
        vect = self.preprocess(arr)
        pred = self.model.predict(vect)[0]
        return {"decision": float(pred)}

    # =========================
    # Prédiction par nom
    # =========================
    def predict_by_name(self, name: str):
        """Recherche le joueur dans le CSV et renvoie la décision."""
        df = pd.read_csv(self.data_path)

        names = df["Name"].tolist()
        df_vals = df.drop(["TARGET_5Yrs", "Name"], axis=1).fillna(0).values

        X = MinMaxScaler().fit_transform(df_vals)
        preds = self.model.predict(X)

        frame = pd.DataFrame({"names": names, "prediction": preds})
        found = frame[frame["names"] == name]

        if found.empty:
            return {"error": f"Joueur '{name}' introuvable"}

        value = float(found["prediction"].values[0])
        return {"decision": [value]}

    # =========================
    # Prédiction dataset CSV
    # =========================
    def predict_dataset(self, df: pd.DataFrame):
        if df.empty:
            return {"error": "Le dataset est vide."}

        vect = self.preprocess(df.values)
        preds = self.model.predict(vect)

        recruit_idx = [i for i, p in enumerate(preds) if p == 1]

        return {
            "total_players": len(preds),
            "recruitable_count": len(recruit_idx),
            "recruitable_positions": recruit_idx,
            "decision": preds.tolist()
        }
