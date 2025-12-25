# Arquivo: gerar_csv.py
import pandas as pd

data = {
    'UserID': [1, 2, 3] # Vamos focar em 3 usuários para o teste ser rápido
}

df = pd.DataFrame(data)
df.to_csv('SDW2023.csv', index=False)
print("Arquivo SDW2023.csv criado com sucesso!")