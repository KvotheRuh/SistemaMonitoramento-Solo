from models.db import db

class Sensor(db.Model):
    __tablename__ = 'sensores'
    id = db.Column('id', db.Integer, primary_key=True)
    modelo = db.Column(db.String(100))
    quantidade = db.Column(db.Integer)
    leitura = db.Column(db.String(50))
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    topico = db.Column(db.String(50), nullable= False)

    leituras = db.relationship('Leitura', backref='sensor', lazy=True)

    def save_sensor(modelo, quantidade, leitura, usuario_id, topico):
        sensor = Sensor(modelo=modelo, quantidade=quantidade, leitura=leitura, usuario_id=usuario_id, topico=topico)
        db.session.add(sensor)
        db.session.commit()

    def get_sensors():
        sensores = Sensor.query.add_columns(Sensor.id, Sensor.modelo, Sensor.quantidade, Sensor.leitura).all()
        return sensores

    def get_single_sensor(id):
        sensor = Sensor.query.filter(Sensor.id == id).first()
        return sensor

    def get_sensor_download(id):
        from models.iot.leituras import Leitura  
        sensor = Sensor.query.filter(Sensor.id == id).first()
        if not sensor:
            return None

        leituras = Leitura.query.filter(Leitura.sensors_id == id).all()
        return sensor, leituras

    def update_sensor(id, modelo, quantidade, leitura, usuario_id,topico):
        sensor = Sensor.query.filter(Sensor.id == id).first()
        if sensor is not None:
            sensor.modelo = modelo
            sensor.quantidade = quantidade
            sensor.leitura = leitura
            sensor.usurario_id = usuario_id
            sensor.topico = topico
            db.session.commit()
            return Sensor.get_sensors()


    @staticmethod
    def update_sensor_value(id, leitura):
        sensor = Sensor.query.filter(Sensor.id == id).first()
        if sensor:
            sensor.leitura = leitura
            db.session.commit()
            return sensor
        return None

