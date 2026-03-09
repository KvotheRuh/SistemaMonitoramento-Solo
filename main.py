from flask import *
from controllers.app_controller import create_app
from utils.create_db import create_db
from flask import current_app as app


temperature= 10
huminity= 10

atuadores_values= 1

app= Flask(__name__)
app.secret_key = "chave_session"   


@app.route('/')
def index():
    return render_template('home.html')

#Erro 401

@app.errorhandler(401)
def nao_autorizado(error):
    return render_template('401.html'), 401

#Erro 403

@app.errorhandler(403)
def proibido(error):
    return render_template('403.html'), 403

#Erro 404

@app.errorhandler(404)
def pagina_nao_encontrada(error):
    return render_template('404.html'), 404

#Erro 408

@app.errorhandler(408)
def tempo_esgotado(error):
    return render_template('408.html'), 408

#Erro 429

@app.errorhandler(429)
def muitas_solicitacoes(error):
    return render_template('429.html'), 429

#Erro 500

@app.errorhandler(500)
def erro_servidor(error):
    return render_template('500.html'), 500

#Erro 503

@app.errorhandler(503)
def servico_indisponivel(error):
    return render_template('503.html'), 503
    

if __name__ == "__main__":
    app = create_app()
    create_db(app)
    app.run(host='0.0.0.0', port=8080, debug=True)
