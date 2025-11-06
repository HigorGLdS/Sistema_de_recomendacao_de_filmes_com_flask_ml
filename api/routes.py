from flask import Blueprint, jsonify, request
import joblib

bp = Blueprint("routes", __name__, url_prefix="/api")

# === Carregar o modelo ===
modelo = joblib.load("model/recomendador.pkl")
df = modelo["df"]
similaridade = modelo["similaridade"]

@bp.route("/filmes", methods=["GET"])
def listar_filmes():
    filmes = df["Filme"].tolist()
    return jsonify({"filmes": filmes})

@bp.route("/recomendar", methods=["POST"])
def recomendar():
    dados = request.get_json()
    nome_filme = dados.get("Filme")

    if nome_filme not in df["Filme"].values:
        return jsonify({"erro": "Filme não encontrado"}), 404

    idx = df.index[df["Filme"] == nome_filme][0]
    distancias = list(enumerate(similaridade[idx]))
    distancias = sorted(distancias, key=lambda x: x[1], reverse=True)
    recomendacoes = [df.iloc[i[0]]["Filme"] for i in distancias[1:6]]

    return jsonify({
        "filme_base": nome_filme,
        "recomendacoes": recomendacoes
    })