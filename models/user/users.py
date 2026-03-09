from models.db import db
from werkzeug.security import generate_password_hash



class Usuarios(db.Model):
    __tablename__= "usuarios"
    id = db.Column("id", db.Integer(), primary_key=True)
    nome= db.Column(db.String(100) , nullable=False, unique=True)
    email= db.Column(db.String(45), nullable=False, unique=True)
    cpf= db.Column(db.String(11), nullable = False, unique=True)
    telefone = db.Column(db.String(50), nullable=False)
    senha= db.Column(db.String(256) , nullable=False)
    dataNasc =db.Column(db.Date(), nullable=False)
    cargo= db.Column(db.String(45), nullable= False)
    atuadores = db.relationship('Atuador', backref='usuario', lazy=True)
    sensores = db.relationship('Sensor', backref='usuario', lazy=True)

    def save_user(nome, email,cpf,telefone,senha,dataNasc,cargo):
        senha_hash = generate_password_hash(senha)
        usuario = Usuarios(nome=nome, email=email,cpf =cpf, telefone= telefone,senha=senha_hash, dataNasc=dataNasc,cargo=cargo)
        db.session.add(usuario)
        db.session.commit()
    
    def get_users():
        usuarios = Usuarios.query.with_entities(Usuarios.nome, Usuarios.cargo).all()
        return usuarios
    
    def get_single_user(id):

        user = Usuarios.query.filter(Usuarios.id == id).first()
        return user

    def update_user(id, email=None, senha=None):
        user = Usuarios.query.filter(Usuarios.id == id).first()
        if user:
            if email:
                user.email = email
            if senha:
                user.senha = generate_password_hash(senha) 
            db.session.commit()
            return user  
        return None  


    
        