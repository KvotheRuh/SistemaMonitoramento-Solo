from models.db import db
from datetime import datetime

# Modelo Atuador
class Atuador(db.Model):
    __tablename__ = 'atuadores'
    id = db.Column(db.Integer, primary_key=True)
    modelo = db.Column(db.String(100))
    quantidade = db.Column(db.Integer)
    status = db.Column(db.String(10), default='desligado')
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    irrigacoes = db.relationship('Irrigacao', backref='atuador', lazy=True)

    def save_actuator(modelo, quantidade, usuario_id,status='desligado'):
        actuator = Atuador(modelo=modelo, quantidade=quantidade, usuario_id=usuario_id, status=status)
        db.session.add(actuator)
        db.session.commit()

    @staticmethod
    def get_actuator():
        atuadores = Atuador.query.add_columns(Atuador.id, Atuador.modelo, Atuador.quantidade, Atuador.status).all()
        return atuadores

    def get_single_actuator(id):
            atuator = Atuador.query.filter(Atuador.id).first()
            if atuator is not None:
                atuator = Atuador.query.filter(Atuador.id == id).all()
            return[atuator]
    
    def get_edit_actuator(id):
        actuator = Atuador.query.filter(Atuador.id == id).first()  
        return actuator

    @staticmethod
    def update_actuator(id, modelo, quantidade,usuario_id):
        atuador = Atuador.query.filter_by(id=id).first()
        if atuador:
            atuador.modelo = modelo
            atuador.quantidade = quantidade
            atuador.usuario_id = usuario_id
            db.session.commit()
        return Atuador.get_actuator()

    @staticmethod
    def update_status(id, status):
        atuador = Atuador.query.get(id)
        if atuador:
            atuador.status = status
            db.session.commit()
            return True
        return False


    def get_atuador_download(id):
        from models.iot.irrigacao import Irrigacao
        atuador = Atuador.query.filter(Atuador.id == id).first()
        if not atuador:
            return None, None

        irrigacao = Irrigacao.query.filter(Irrigacao.actuators_id == id).all()
        return atuador, irrigacao
