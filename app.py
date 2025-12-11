from flask import Flask, render_template


app = Flask(__name__)

# Coloque sua chave de API aqui (NÃO é a forma mais segura para produção!)
GOOGLE_MAPS_API_KEY = "SUA_CHAVE_DE_API_AQUI" 

@app.route('/')
def home():
    # Passa a chave de API para o template HTML
    return render_template('homepage.html', api_key=GOOGLE_MAPS_API_KEY)
if __name__ == '__main__':
    # Rodar no modo debug para desenvolvimento
    app.run(debug=True)