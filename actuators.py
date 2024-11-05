from flask import *
from flask_mqtt import Mqtt
from flask_socketio import SocketIO
import json

actuator = Blueprint("actuator",__name__, template_folder="templates")

atuadores = {
    'Relé': {
        'quantidade': 1,
        'status': 'ativo'
    },
    'Bomba da água': {
        'quantidade': 1,
        'status': 'inativo'
    }
    
    
}


# Adicionar Atuadores
@actuator.route('/register_actuator')
def register_actuator():
    return render_template("register_actuator.html")

@actuator.route('/list_actuator')
def list_actuator():
    global atuadores
    return render_template("atuadores.html", atuadores=atuadores)

@actuator.route('/add_actuator', methods=['POST'])
def add_actuator():
    global atuadores
    atuador = request.form['atuador']
    quantidade = request.form['quantidade']
    
    atuadores[atuador] = {
        'quantidade': int(quantidade),
        'status': 'inativo'
    }
    return redirect(url_for('actuator.list_actuator'))


# Remover Atuador
@actuator.route('/remove_actuator')
def remove_actuator():
    return render_template("remove_actuator.html", atuadores=atuadores)
    
@actuator.route('/del_actuator', methods=['GET', 'POST'])
def del_actuator():
    global atuadores
    if request.method == 'POST':
        atuador = request.form['atuador']
    else:
        atuador = request.args.get('atuador', None)
    atuadores.pop(atuador)
    return render_template("atuadores.html" , atuadores=atuadores)


@actuator.route('/actuators')
def actuators():
    return render_template('atuadores.html', atuadores=atuadores)

# Editar Atuador
@actuator.route('/editar_atuador/<atuador_nome>', methods=['GET', 'POST'])
def editar_atuador(atuador_nome):
    global atuadores
    error_message = None

    if request.method == 'POST':
        novo_nome = request.form.get('novo_nome', None)
        nova_quantidade = request.form.get('nova_quantidade', None)
        novo_status = request.form.get('novo_status', None)

        if novo_nome in atuadores and novo_nome != atuador_nome:
            error_message = "Erro: Nome de atuador já existe!"
        else:
            # Atualiza o atuador
            if novo_nome:
                atuadores[novo_nome] = atuadores.pop(atuador_nome)
                atuador_nome = novo_nome
            if nova_quantidade:
                atuadores[atuador_nome]['quantidade'] = nova_quantidade
            if novo_status:
                atuadores[atuador_nome]['status'] = novo_status

            # Renderiza a lista de atuadores após a edição
            return render_template("atuadores.html", atuadores=atuadores, error_message=error_message)

    return render_template("editar_atuador.html", atuador=atuadores[atuador_nome], nome=atuador_nome)




@actuator.route('/atuador_status/<atuador_nome>/<acao>', methods=['POST'])
def atuador_status(atuador_nome, acao):
    global atuadores
    from main import mqtt_client 
    
    if atuador_nome in atuadores:
        if acao == 'ligar':
            atuadores[atuador_nome]['status'] = 'ativo'
            message = f'{atuador_nome} ligada'
            mqtt_client.publish('/envia_mensagem', message)
        elif acao == 'desligar':
            atuadores[atuador_nome]['status'] = 'inativo'
            message = f'{atuador_nome} desligada'
            mqtt_client.publish('/envia_mensagem', message)  

    return redirect(url_for('actuator.list_actuator'))

