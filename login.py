from flask import Blueprint, request, render_template, redirect, url_for, session
from sensors import sensores

login_user = Blueprint("login", __name__, template_folder="templates")

users = {
    'user1': '1234',
    'user2': '1234',
    'user0': '1234',
    'user10': '1234'
}

admin = {
    'user1': '1234',
    'user0': '1234',
}


# Cadastrar novo usuário
@login_user.route('/register_user')
def register_user():
    return render_template("register_user.html")

# Lista de usuários
@login_user.route('/list_users')
def list_users():
    global users, admin
    return render_template("users.html", users=users, admin=admin)

# Cadastrar novo usuário
@login_user.route('/add_user', methods=['GET', 'POST'])
def add_user():
    global users, admin
    if request.method == 'POST':
        user = request.form['user']
        password = request.form['password']
        cargo = request.form['cargo']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            return render_template("register_user.html", error="As senhas não coincidem. Tente novamente.")

        if cargo == 'admin':
            admin[user] = password

        users[user] = password
        return redirect(url_for('login.list_users'))

    return render_template("register_user.html")

# Login de usuário
@login_user.route('/login', methods=['POST', 'GET'])
def login():
    return render_template("login.html")

@login_user.route('/validated_user', methods=['POST'])
def validated_user():
    global sensores
    if request.method == 'POST':
        user = request.form['user']
        password = request.form['password']
        if user in users and users[user] == password:
            session['user'] = user
            if user in admin:
                session['role'] = 'admin'
                return render_template('sensores.html', sensores=sensores, user=user, role='admin')
            else:
                session['role'] = 'user'
                return render_template('sensores.html', sensores=sensores, user=user, role='user')
        else:
            return render_template("login.html", error="Dados inválidos. Tente novamente!")
    else:
        return render_template('login.html')

# Logout do usuário 
@login_user.route('/logout')
def logout():
    session.clear()
    return render_template('login.html')

# Remover usuário
@login_user.route('/remove_user')
def remove_user():
    return render_template("remove_user.html", users=users, admin= admin)

@login_user.route('/del_user', methods=['GET', 'POST'])
def del_user():
    global users,admin
    if request.method == 'POST':
        user = request.form['user']
        users.pop(user, None)
        return render_template("users.html", users=users, admin=admin)
    return render_template("remove_user.html", users=users,admin=admin)


# Editar usuário
@login_user.route('/editar_usuario/<username>', methods=['GET', 'POST'])
def editar_usuario(username):
    global users, admin
    error_message = None

    if request.method == 'POST':
        novo_usuario = request.form.get('novo_usuario', None)
        senha_antiga = request.form.get('senha_antiga', None)
        nova_senha = request.form.get('nova_senha', None)
        confirma_senha = request.form.get('confirma_senha', None)

        if username in users and users[username] == senha_antiga:
            if novo_usuario:
                if novo_usuario in users:
                    error_message = "Erro: Nome de usuário já existe!"
                else:
                    users[novo_usuario] = users.pop(username)
                    username = novo_usuario

            if nova_senha and confirma_senha:
                if nova_senha != confirma_senha:
                    error_message = "Erro: Senhas não coincidem!"
                else:
                    users[username] = nova_senha

            return render_template("users.html", users=users, admin=admin, error_message=error_message)
        else:
            error_message = "Erro: Senha antiga incorreta!"

    return render_template("editar_usuario.html", username=username, error_message=error_message)
