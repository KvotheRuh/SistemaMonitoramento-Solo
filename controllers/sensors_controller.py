from flask import Blueprint, request, render_template, redirect, url_for, session
import os
from flask import send_file
from datetime import datetime
from models.iot.sensores import Sensor
from models.db import db

sensor_ = Blueprint("sensor_",__name__, template_folder="views")

# Adicionar Sensores
@sensor_.route('/register_sensor')
def register_sensor():
    return render_template("register_sensor.html")

@sensor_.route('/list_sensor')
def list_sensor():
    sensores = Sensor.get_sensors()
    return render_template("sensores.html", sensores=sensores)

@sensor_.route('/add_sensor',  methods=['GET', 'POST'])
def add_sensor():
    usuario_id = session['usuario_id']
    modelo = request.form.get("modelo")
    quantidade = request.form.get("quantidade")
    leitura = request.form.get("leitura")
    usuario_id = request.form.get("usuario_id")
    topico = request.form.get("topico")

    Sensor.save_sensor(modelo,quantidade, leitura, usuario_id,topico)
    sensores = Sensor.get_sensors()
    return render_template("sensores.html", sensores=sensores)

# Remover Sensores
@sensor_.route('/remove_sensor')
def remove_sensor():
    sensores = Sensor.get_sensors()
    return render_template("remove_sensor.html", sensores=sensores)
    
@sensor_.route('/del_sensor', methods=['POST'])
def del_sensor():
    from models.iot.leituras import Leitura
    id_sensor = request.form.get('sensor', None)

    if not id_sensor:
        return "ID do sensor não fornecido", 400


    sensor = Sensor.query.filter_by(id=id_sensor).first()
    if not sensor:
        return "Sensor não encontrado", 404


    Leitura.query.filter_by(sensors_id=id_sensor).delete()

    db.session.delete(sensor)
    db.session.commit()

    return render_template("sensores.html", sensores=Sensor.get_sensors())



# Listas de sensores
@sensor_.route('/sensors')
def sensors():
    sensores = Sensor.get_sensors()
    return render_template('sensores.html', sensores=sensores)


@sensor_.route('/download_dados')
def download_dados():
    sensor_id = request.args.get('sensor_id', None)  
    if not sensor_id:
        return "ID do sensor não fornecido.", 400

    sensor, leituras = Sensor.get_sensor_download(sensor_id)
    if not sensor:
        return "Sensor não encontrado.", 404

    file_content = f"Dados do Sensor: {sensor.modelo}\n"
    
    file_content += "Data/Hora, Valor da Leitura\n"
    for leitura in leituras:
        file_content += f"{leitura.datetime.strftime('%Y-%m-%d %H:%M:%S')}, {leitura.value}\n"


    filename = f"{sensor.modelo}_leituras.txt"
    filepath = os.path.join("temp", filename)
    os.makedirs("temp", exist_ok=True) 
    with open(filepath, "w") as file:
        file.write(file_content)

    return send_file(filepath, as_attachment=True)




# Alterar Sensor
@sensor_.route('/editar_sensor')
def editar_sensor():
    id = request.args.get('id', None)
    sensor = Sensor.get_single_sensor(id)
    return render_template("editar_sensor.html", sensor=sensor)

@sensor_.route('/salvar_sensor_editado', methods=['POST'])
def salvar_sensor_editado():
    usuario_id = session['usuario_id'] 
    id = request.form.get("id")
    modelo = request.form.get("modelo")
    quantidade = request.form.get("quantidade")
    leitura = request.form.get("leitura")
    usuario_id = request.form.get("usuario_id")
    topico= request.form.get("topico")

    sensor = Sensor.update_sensor(id,modelo,quantidade,leitura,usuario_id,topico)
    sensores = Sensor.get_sensors()
    return render_template("sensores.html", sensor=sensor, sensores=sensores)