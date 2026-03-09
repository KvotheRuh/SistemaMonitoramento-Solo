from flask import *
from flask_mqtt import Mqtt
from flask_socketio import SocketIO
import json
import os
from flask import send_file
from datetime import datetime
from models.iot.atuadores import Atuador
from models.iot.irrigacao import Irrigacao
from models.db import db


actuator_ = Blueprint("actuator_",__name__, template_folder="templates")

# Adicionar Atuadores
@actuator_.route('/register_actuator')
def register_actuator():
    return render_template("register_actuator.html")

@actuator_.route('/list_actuator')
def list_actuator():
    atuadores = Atuador.get_actuator()
    return render_template("atuadores.html", atuadores=atuadores)

@actuator_.route('/add_actuator', methods=['POST'])
def add_actuator():
    usuario_id = session['usuario_id'] 
    modelo = request.form.get("modelo")
    quantidade = request.form.get("quantidade")

    Atuador.save_actuator(modelo,quantidade,usuario_id)
    atuadores = Atuador.get_actuator()
    return render_template("atuadores.html", atuadores=atuadores)


# Remover Atuador
@actuator_.route('/remove_actuator')
def remove_actuator():
    atuadores= Atuador.get_actuator()
    return render_template("remove_actuator.html", atuadores=atuadores)
    
@actuator_.route('/del_actuator', methods=['POST'])
def del_actuator():
    from models.iot.irrigacao import Irrigacao

    id = request.form.get('atuador', None)

    if not id:
        return "ID do atuador não fornecido", 400

    atuador = Atuador.query.filter_by(id=id).first()

    if not atuador:
        return "Atuador não encontrado", 404

    Irrigacao.query.filter_by(actuators_id=id).delete()


    db.session.delete(atuador)
    db.session.commit()

    return render_template("atuadores.html", atuadores=Atuador.get_actuator())


@actuator_.route('/actuators')
def actuators():
    atuadores = Atuador.get_actuator()
    return render_template('atuadores.html', atuadores=atuadores)

# Editar Atuador

@actuator_.route('/editar_atuador')
def editar_atuador():
    id = request.args.get('id', None)
    atuador = Atuador.get_edit_actuator(id)
    if not atuador:
        flash("Atuador não encontrado!", "error")
        return redirect(url_for('list_actuator'))
    return render_template("editar_atuador.html", atuador=atuador)

@actuator_.route('/salvar_atuador', methods=['GET', 'POST'])
def salvar_atuador():
    usuario_id = session['usuario_id'] 
    id = request.form.get("id")
    modelo = request.form.get("modelo")
    quantidade = request.form.get("quantidade")
    
    atuador = Atuador.update_actuator(id, modelo, quantidade,usuario_id)
    if not atuador:
        flash("Erro ao salvar alterações. Atuador não encontrado!", "error")
        return redirect(url_for('list_actuator'))
    
    flash("Alterações salvas com sucesso!", "success")
    return redirect(url_for('actuator_.actuators'))


@actuator_.route('/atuador_status', methods=['POST'])
def atuador_status():
    from controllers.app_controller import mqtt_client

    id = request.form.get("id")
    acao = request.form.get("acao")

    atuador = Atuador.get_edit_actuator(id)
    if not atuador:
        flash("Atuador não encontrado!", "error")
        return redirect(url_for('actuator_.actuators'))

    novo_status = 'ativo' if acao == 'Ligar bomba' else 'desligado'
    status_message = f'{acao}'

    sucesso = Atuador.update_status(id, novo_status)
    if not sucesso:
        flash("Erro ao atualizar status no banco!", "error")
        return redirect(url_for('actuator_.actuators'))

    Irrigacao.save_irrigacao(id, status_message)

    result = mqtt_client.publish('/atuador_status', status_message)
    print(f"Publish result: {result}")

    return redirect(url_for('actuator_.actuators'))

@actuator_.route('/download_dados_atuadores')
def download_dados_atuadores():
    atuador_id = request.args.get('atuador_id', None)
    if not atuador_id:
        return "ID do atuador não fornecido.", 400

    atuador, irrigacao = Atuador.get_atuador_download(atuador_id)
    if not atuador:
        return "Atuador não encontrado.", 404

    file_content = f"Dados do Atuador: {atuador.modelo}\n"

    file_content += "Data/Hora, Status\n"

    for leitura in irrigacao:
        file_content += f"{leitura.datetime.strftime('%Y-%m-%d %H:%M:%S')}, {leitura.status}\n"

    filename = f"{atuador.modelo}_leituras.txt"
    filepath = os.path.join("temp", filename)
    os.makedirs("temp", exist_ok=True)
    with open(filepath, "w") as file:
        file.write(file_content)

    return send_file(filepath, as_attachment=True)






