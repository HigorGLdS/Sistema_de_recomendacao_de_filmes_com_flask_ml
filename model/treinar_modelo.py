import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import joblib
import os

# === Carregar os dados ===
df = pd.read_csv(os.path.join("data", "filmes.csv"))

# === Criar uma representação textual combinada ===
df["features"] = df["Gênero"] + " " + df["Ano"].astype(str)

# === Vetorização TF-IDF
tfidf = TfidfVectorizer(stop_words="english")
matriz_tfidf = tfidf.fit_transform(df["features"])

# === Calcular similaridade ===
similaridade = cosine_similarity(matriz_tfidf)

# === Salvar tudo ===
os.makedirs("model", exist_ok=True)
joblib.dump({
    "df": df,
    "tfidf": tfidf,
    "similaridade": similaridade
}, "model/recomendador.pkl")

print("✅ Modelo de recomendação treinado e salvo em model/recomendador.pkl")
