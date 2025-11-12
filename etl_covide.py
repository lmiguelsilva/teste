import requests
import pandas as pd

# URL da API
url = 'https://api.coingecko.com/api/v3/coins/markets'
params = {
    'vs_currency': 'usd',
    'order': 'market_cap_desc',
    'per_page': 10,
    'page': 1,
    'sparkline': False
}

response = requests.get(url, params=params).json()

# Transformando em DataFrame
df = pd.DataFrame(response)
df = df[['id', 'symbol', 'name', 'current_price', 'market_cap', 'total_volume']]

# Salva CSV para Power BI
df.to_csv('crypto.csv', index=False)

print("CSV gerado: crypto.csv")
