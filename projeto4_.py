from fastapi import FastAPI, HTTPException
import pandas as pd
from pathlib import Path
import traceback

CSV_PATH = Path(
    r"C:\Users\luana\Downloads\LAB2_PROJETO1\repo-prof\ExtracaoAnalise_FGVComunicacao\projeto4_minha_primeira_api\dados\cardapio.csv"
)

print(">>> Caminho absoluto esperado:", CSV_PATH)
print(">>> Existe esse caminho?", CSV_PATH.exists())

try:
    cardapio_df = pd.read_csv(CSV_PATH)
    cardapio = cardapio_df.to_dict(orient="records")
    print(">>> CSV carregado com sucesso! Total de registros:", len(cardapio))
except Exception as e:
    cardapio = []
    print("Erro ao carregar CSV:", e)
    traceback.print_exc()

app = FastAPI(
    title="API Cardápio",
    description="API para servir dados do cardápio",
    version="1.0.0",
)

@app.get("/")
def home():
    return {
        "mensagem": "Bem-vindo à API do Cardápio!",
        "total_registros": len(cardapio),
    }

@app.get("/dados")
def listar_todos():
    return cardapio

@app.get("/dados/{item_id}")
def buscar_por_id(item_id: int):
    for item in cardapio:
        if item.get("id") == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item não encontrado")
