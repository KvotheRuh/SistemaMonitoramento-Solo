from models.db import db
from datetime import datetime
from models.iot.atuadores import Atuador

class Irrigacao(db.Model):
    __tablename__ = 'irrigacao'
    id = db.Column(db.Integer, primary_key=True)
    datetime = db.Column(db.DateTime, nullable=False, default=datetime.now)
    status = db.Column(db.String(20), nullable=False)
    actuators_id = db.Column(db.Integer, db.ForeignKey('atuadores.id'), nullable=False)

    @staticmethod
    def save_irrigacao(actuator_id, status):
        atuador = Atuador.query.filter_by(id=actuator_id).first()
        if atuador:
            new_record = Irrigacao(
                actuators_id=atuador.id,
                status=status
            )
            db.session.add(new_record)
            db.session.commit()

