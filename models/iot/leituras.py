from models.db import db
from datetime import datetime

class Leitura(db.Model):
    __tablename__ = 'leitura'
    id = db.Column('id', db.Integer, nullable=False, primary_key=True)
    datetime = db.Column(db.DateTime(), nullable=False)
    sensors_id = db.Column(db.Integer, db.ForeignKey('sensores.id'), nullable=False)
    value = db.Column(db.String(50), nullable=True)

    def save_read(topic, value):
        from models.iot.sensores import Sensor
        
        sensor = Sensor.query.filter(Sensor.id == topic).first()
        if sensor is not None:
            read = Leitura(datetime=datetime.now(), sensors_id=sensor.id, value=float(value))
            db.session.add(read)
            db.session.commit()
