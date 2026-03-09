from flask import Blueprint, request, render_template, redirect, url_for, session
from werkzeug.security import check_password_hash
from werkzeug.security import generate_password_hash
from models.user.users import Usuarios
from models.iot.sensores import Sensor
from models.db import db
user_ = Blueprint("user_", __name__, template_folder="templates")

# Cadastrar novo usuário
@user_.route('/register_user')
def register_user():
    return render_template("register_user.html")

# Lista de usuários
@user_.route('/list_users')
def list_users():
    users = Usuarios.get_users()
    return render_template("users.html", users=users)

# Cadastrar novo usuário
@user_.route('/add_user', methods=['GET', 'POST'])
def add_user():
    global users, admin
    if request.method == 'POST':
        nome = request.form['user']
        email = request.form['email']
        cpf = request.form['cpf']
        telefone = request.form['telefone']
        senha = request.form['password']
        confirm_password = request.form['confirm_password']
        dataNasc = request.form['data_nasc']
        cargo = request.form['cargo']

        if senha != confirm_password:
            return render_template("register_user.html", error="As senhas não coincidem. Tente novamente.")

        Usuarios.save_user(nome,email,cpf,telefone,senha,dataNasc,cargo)
        sensores = Sensor.get_sensors()
        return render_template("sensores.html", sensores=sensores)

    return render_template("register_user.html")

# Login de usuário
@user_.route('/login', methods=['POST', 'GET'])
def login():
    return render_template("login.html")

@user_.route('/validated_user', methods=['POST'])
def validated_user():
    global sensores 
    if request.method == 'POST':
        email_input = request.form['email']
        senha_input = request.form['password']

        print("Email digitado:", email_input)
        print("Senha digitada:", senha_input)

        usuario = Usuarios.query.filter_by(email=email_input).first()
        print(usuario)

        if usuario and usuario.senha == senha_input:  
            session['user'] = usuario.nome
            session['role'] = usuario.cargo
            session['usuario_id'] = usuario.id
            
            print("Usuario Logado!!")
            sensores = Sensor.query.all()

            if usuario.cargo == 'admin':
                return render_template('sensores.html', sensores=sensores, user=usuario.nome, role='admin')
            else:
                return render_template('sensores.html', sensores=sensores, user=usuario.nome, role='user')
            
        
        else:
            print("Usuario ou senha inválidos!")
            return render_template("login.html", error="Dados inválidos. Tente novamente!")
    else:
        return render_template('login.html')


# Logout do usuário 
@user_.route('/logout')
def logout():
    session.clear()
    return render_template('login.html')

# Editar usuário
@user_.route('/editar_usuario/<username>', methods=['GET', 'POST'])
def editar_usuario(username):
    user = Usuarios.query.filter_by(nome=username).first()
    if not user:
        return "Usuário não encontrado", 404

    error_message = None
    success_message = None

    if request.method == 'POST':
        novo_nome = request.form.get('novo_nome', None)
        novo_email = request.form.get('novo_email', None)
        senha_atual = request.form.get('senha_atual', None)
        nova_senha = request.form.get('nova_senha', None)
        confirmar_senha = request.form.get('confirmar_senha', None)


        if user.senha != senha_atual: 
            error_message = "Senha atual incorreta!"
        else:

            if novo_nome:
                user.nome = novo_nome

            if novo_email:
                email_existe = Usuarios.query.filter_by(email=novo_email).first()
                if email_existe:
                    error_message = "Erro: Email já está em uso!"
                else:
                    user.email = novo_email

            if nova_senha or confirmar_senha:
                if nova_senha != confirmar_senha:
                    error_message = "As novas senhas não conferem!"
                else:
                    user.senha = nova_senha  

            if not error_message:
                db.session.commit()
                success_message = "Informações atualizadas com sucesso!"
                return render_template("users.html", users=Usuarios.get_users(), success_message=success_message)

    return render_template("editar_usuario.html", username=username, error_message=error_message, user=user)

@user_.route('/remove_user')
def remove_user():
    users = Usuarios.query.with_entities(Usuarios.id, Usuarios.nome, Usuarios.cargo).all()
    return render_template("remove_user.html", users=users)


@user_.route('/del_user', methods=['POST'])
def del_user():
    if request.method == 'POST':
        user_id = request.form.get('user') 
        user = Usuarios.query.filter_by(id=user_id).first()

        if user:
            if user.cargo == "admin":
                error_message = "Usuários admin não podem ser removidos!"
                return render_template("remove_user.html", users=Usuarios.get_users(), error_message=error_message)
            
            db.session.delete(user)
            db.session.commit()
            success_message = f"Usuário '{user.nome}' removido com sucesso!"
            return render_template("users.html", users=Usuarios.get_users(), success_message=success_message)
    
    return render_template("remove_user.html", users=Usuarios.get_users())



