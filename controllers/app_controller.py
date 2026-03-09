from flask import Flask, render_template
from controllers.users_controller import user_
from controllers.sensors_controller import sensor_
from controllers.actuators_controller import actuator_
from controllers.leituras_controler import leitura
from controllers.irrigacao_controller import irrigacao
from models.iot.sensores import Sensor  # Importando o modelo Sensor
from models.iot.leituras import Leitura
from models.db import db, instance
from flask_mqtt import Mqtt
from datetime import datetime

mqtt_client = Mqtt()

def create_app():
    app = Flask(__name__,
                template_folder="./views/",
                static_folder="./static/",
                root_path="./")

    app.register_blueprint(user_, url_prefix='/')
    app.register_blueprint(sensor_, url_prefix='/')
    app.register_blueprint(actuator_, url_prefix='/')
    app.register_blueprint(leitura, url_prefix='/')
    app.register_blueprint(irrigacao, url_prefix='/')

    app.config['MQTT_BROKER_URL'] = 'mqtt-dashboard.com'
    app.config['MQTT_BROKER_PORT'] = 1883
    app.config['MQTT_USERNAME'] = ''
    app.config['MQTT_PASSWORD'] = ''
    app.config['MQTT_KEEPALIVE'] = 5000
    app.config['MQTT_TLS_ENABLED'] = False
    mqtt_client.init_app(app)

    topic_subscribe1 = "/dht_valor"
    topic_subscribe2 = "/umidade_solo"
    topic_subscribe3 = "/temperatura_solo"

    app.config['TESTING'] = False
    app.config['SECRET_KEY'] = 'generated-secrete-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = instance
    db.init_app(app)

    @mqtt_client.on_connect()
    def handle_connect(client, userdata, flags, rc):
        if rc == 0:
            print('Broker Connected successfully')
            mqtt_client.subscribe(topic_subscribe1)
            mqtt_client.subscribe(topic_subscribe2)
            mqtt_client.subscribe(topic_subscribe3)
        else:
            print('Bad Connection. Code:', rc)

    @mqtt_client.on_message()
    def handle_mqtt_message(client, userdata, message):
        try:
            payload = message.payload.decode()
            leitura_valor = str(payload)  

            with app.app_context():
                sensor = Sensor.query.filter_by(topico=message.topic).first()

                if sensor:
                    try:
                        leitura_float = float(leitura_valor)
                    except ValueError:
                        print(f"Valor inválido recebido: {leitura_valor}")
                        return

                    nova_leitura = Leitura(
                        sensors_id=sensor.id,
                        value=leitura_valor,
                        datetime=datetime.now()
                    )

                    sensor.leitura = leitura_valor
                    db.session.add(nova_leitura)
                    db.session.commit()

                    print(f"Leitura salva: Sensor {sensor.modelo}, Valor: {leitura_valor}")

   
                    bomba_topic = "/atuador_status"

                    if sensor.modelo == "DHT22" or sensor.modelo == "DS18B20":
                      
                        if leitura_float > 20:
                            mqtt_client.publish(bomba_topic, "Ligar bomba d'agua")
                            print(f"Bomba Ligada!!")
                    
                    elif sensor.modelo == "UMIDADE DO SOLO":
                        
                        if leitura_float < 30:  
                            mqtt_client.publish(bomba_topic, "Ligar bomba")
                            print(f"Bomba Ligada!!")
                else:
                    print(f"Sensor com tópico {message.topic} não encontrado.")
        except Exception as e:
            print(f"Erro ao processar a mensagem: {e}")



    @app.route('/')
    def index():
        return render_template("home.html")

    return app
