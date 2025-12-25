# Arquivo: etl_pipeline.py
import pandas as pd
import requests
import json
from openai import OpenAI

# --- CONFIGURAÇÕES ---
API_URL = "http://127.0.0.1:5000" # Endereço da nossa API Local
USE_OPENAI = False # Mude para True se tiver uma chave válida e quiser gastar créditos
OPENAI_API_KEY = "SUA_CHAVE_AQUI" 

# --- 1. EXTRACT (Extração) ---
def extract_user_ids(csv_path):
    df = pd.read_csv(csv_path)
    return df['UserID'].tolist()

def get_user_data(user_id):
    response = requests.get(f"{API_URL}/users/{user_id}")
    if response.status_code == 200:
        return response.json()
    return None

# --- 2. TRANSFORM (Transformação) ---
def generate_ai_message(user_name):
    if USE_OPENAI:
        # Usa a API real da OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Você é um especialista em investimentos."},
                {"role": "user", "content": f"Crie uma frase curta de marketing para {user_name} sobre investir."}
            ]
        )
        return completion.choices[0].message.content
    else:
        # Simula a IA (Modo Gratuito/Teste)
        return f"Olá {user_name}, invista hoje para garantir seu amanhã! (Gerado por IA Simulada)"

def transform_user(user):
    news_message = generate_ai_message(user['name'])
    print(f"Mensagem Gerada para {user['name']}: {news_message}")
    
    user['news'].append({
        "icon": "https://url-do-icone.com/icon.svg",
        "description": news_message
    })
    return user

# --- 3. LOAD (Carregamento) ---
def load_user_data(user):
    response = requests.put(f"{API_URL}/users/{user['id']}", json=user)
    if response.status_code == 200:
        print(f"Sucesso: Dados do usuário {user['id']} atualizados na API.")
    else:
        print(f"Erro ao atualizar usuário {user['id']}.")

# --- ORQUESTRAÇÃO (Main) ---
if __name__ == "__main__":
    print("--- INICIANDO PIPELINE ETL ---")
    
    # 1. Ler IDs do CSV
    user_ids = extract_user_ids("SDW2023.csv")
    print(f"IDs encontrados: {user_ids}")

    for user_id in user_ids:
        # 2. Buscar dados atuais (Extract)
        user_data = get_user_data(user_id)
        
        if user_data:
            # 3. Gerar mensagem (Transform)
            user_transformed = transform_user(user_data)
            
            # 4. Enviar de volta (Load)
            load_user_data(user_transformed)
        else:
            print(f"Usuário {user_id} não encontrado na API.")
            
    print("--- PIPELINE FINALIZADO ---")