from flask import Flask, render_template, request, redirect, url_for
from markupsafe import escape

app = Flask(__name__)


@app.route('/')
def index():
    # Halaman utama langsung diarahkan ke form login
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Form dikirim -> ambil data lalu arahkan ke halaman success
        user = request.form['nm']
        return redirect(url_for('success', name=user))

    # GET -> Flask yang menampilkan halaman form login
    return render_template('login.html')


@app.route('/success/<name>')
def success(name):
    return f'Welcome {escape(name)}'


if __name__ == '__main__':
    app.run(debug=True)