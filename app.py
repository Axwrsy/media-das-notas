from flask import Flask, render_template, request, session, flash, redirect,url_for

app = Flask(__name__)
app.secret_key = 'secret_key'

USERNAME = 'aluno'
PASSWORD = 'a1234'

@app.route('/')
def home():
    # Quando for criado um login, cria-se um valor, gerando uma chave-valor
    # sessões ficam no cookies
    if "username" in session:
        return render_template('home.html', username=session['username'])

    return redirect(url_for('login'))

#rota login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == USERNAME and password == PASSWORD:
            session['username'] = username
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('home'))
        else:
            flash("Credenciais inválidas!", 'danger')
    return render_template('login.html')


@app.route('/notas') #rota notas
def notas():
    resultado = None
    media = None

    notaUm = request.args.get('notaUm')
    notaDois = request.args.get('notaDois')

    

    if notaUm and notaDois:
        notaUm = float(notaUm)
        notaDois = float(notaDois)

        media = (notaUm + notaDois)/ 2
        if media >= 7:
            resultado = 'Aprovado'
        elif media >= 4:
            resultado = 'Recuperação'
        else:
            resultado = 'Reprovado'
    #p poder retornar a url
    return render_template('notas.html', media=media, resultado=resultado)


@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('Logout realizado com sucesso!', 'info')
    return redirect(url_for('login'))






if __name__ == '__main__':
    app.run(debug=True)