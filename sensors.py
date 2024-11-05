from flask import Blueprint, request, render_template, redirect, url_for
import os
from flask import send_file
from datetime import datetime

sensor = Blueprint("sensor",__name__, template_folder="templates")



temperature= 10
huminity= 10

sensores = {
    'DHT22': {
        'Umidade': 55,
        'Temperatura': 22
    },
    'UMIDADE DO SOLO': 20,
    'DS18B20': 55
    
}

# Adicionar Sensores
@sensor.route('/register_sensor')
def register_sensor():
    return render_template("register_sensor.html")

@sensor.route('/list_sensor')
def list_sensor():
    global sensores
    return render_template("sensores.html", sensores=sensores)

@sensor.route('/add_sensor',  methods=['GET', 'POST'])
def add_sensor():
    global sensores
    if request.method == 'POST':
        sensor = request.form['sensor']
        leitura = request.form['leitura']
    else:
        sensor = request.args.get('sensor', None)
        leitura = request.args.get('leitura' , None)
    sensores[sensor] = leitura
    return render_template("sensores.html", sensores=sensores)

# Remover Sensores
@sensor.route('/remove_sensor')
def remove_sensor():
    return render_template("remove_sensor.html", sensores=sensores)
    
@sensor.route('/del_sensor', methods=['GET', 'POST'])
def del_sensor():
    global sensores
    if request.method == 'POST':
        sensor = request.form['sensor']
    else:
        sensor = request.args.get('sensor', None)
    sensores.pop(sensor)
    return render_template("sensores.html" , sensores=sensores)

# Listas de sensores
@sensor.route('/sensors')
def sensors():
    return render_template('sensores.html', sensores=sensores)

# Leitura em tempo real, altera o valor dos dicionarios para os valores atuais das leituras
@sensor.route('/tempo_real')
def tempo_real():
    global temperature, huminity, sensores

    # Atualiza o dicionário sensores
    sensores['DHT22']['Temperatura'] = temperature
    sensores['DHT22']['Umidade'] = huminity

    # Renderiza o template, passando 'sensores' e 'values'
    return render_template("sensores.html", sensores=sensores)

# Download das leituras dos sensores em um aruqivo txt
@sensor.route('/download_dados/<sensor_id>')
def download_dados(sensor_id):
    global sensores

    dados = sensores.get(sensor_id, {})
    
    file_content = f'Dados do Sensor: {sensor_id}\n'
    file_content += f'Data e Hora: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n'

    if sensor_id == 'DHT22':
        file_content += f'Umidade: {dados["Umidade"]}%\n'
        file_content += f'Temperatura: {dados["Temperatura"]}°C\n'
    elif sensor_id == 'UMIDADE DO SOLO':
        file_content += f'Umidade: {dados}% \n'
    elif sensor_id == 'DS18B20':
        file_content += f'Temperatura: {dados}°C \n'
    else:
        file_content += f'Leitura: {dados}\n'
    
    filename = f'{sensor_id}_dados.txt'
    
    with open(filename, 'w') as file:
        file.write(file_content)
    
    return send_file(filename, as_attachment=True)


# Alterar Sensor
@sensor.route('/editar_sensor/<sensor_id>', methods=['GET'])
def editar_sensor(sensor_id):
    global sensores
    sensor_data = sensores.get(sensor_id, None)
    
    if not sensor_data:
        return render_template("404.html"), 404

    return render_template("editar_sensor.html", sensor_id=sensor_id, sensor_data=sensor_data)

@sensor.route('/salvar_sensor_editado', methods=['POST'])
def salvar_sensor_editado():
    global sensores
    sensor_antigo = request.form['sensor_antigo']
    sensor_novo = request.form['sensor_novo']
    
    if sensor_antigo in sensores:
        sensor_data = sensores.pop(sensor_antigo)
        sensores[sensor_novo] = sensor_data

    return redirect(url_for('sensor.list_sensor'))