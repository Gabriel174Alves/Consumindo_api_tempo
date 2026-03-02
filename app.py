import os
from flask import Flask, render_template
from dotenv import load_dotenv
import requests

# Carrega as variáveis do ficheiro .env para segurança
load_dotenv()
app = Flask(__name__)

# Recupera sua API Key do arquivo .env
API_KEY = os.getenv('OPENWEATHER_API_KEY')

@app.route('/')
def dashboard():
    # Coordenadas da Liberdade - SP (Onde funcionou seu teste)
    lat, lon = "-23.5505", "-46.6333"
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric&lang=pt_br"
    
    try:
        response = requests.get(url)
        dados = response.json()
        
        if response.status_code == 200:
            # Lógica para mudar a cor do fundo baseada no ID do clima
            clima_id = dados['weather'][0]['id']
            classe_clima = "ensolarado" # Padrão
            
            if 200 <= clima_id <= 599:
                classe_clima = "chuvoso"
            elif 600 <= clima_id <= 799:
                classe_clima = "nublado"

            # Organiza os dados para enviar ao HTML
            info_clima = {
                "cidade": dados.get('name'),
                "temp": round(dados['main']['temp']),
                "desc": dados['weather'][0]['description'],
                "icone": dados['weather'][0]['icon'],
                "classe": classe_clima
            }
            return render_template('index.html', clima=info_clima)
        else:
            return f"Erro na API OpenWeather: {dados.get('message')}"
            
    except Exception as e:
        return f"Erro crítico de conexão: {e}"

if __name__ == '__main__':
    # Rodar com debug=True ajuda a ver erros no navegador enquanto desenvolve
    app.run(debug=True)