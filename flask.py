from flask import Flask

#criar aplicação
#__name__ == "__main__"
app = Flask(__name__)#nome do arquivo

@app.route("/")
def helloworld():
    return "Hello world!"

@app.route("/about")
def about():
    return "Pagina sobre"

if __name__ == "__main__":
    app.run(debug=True)
    
'''
#bibliotecas utilizadas
Flask==2.3.0
Flask-SQLAlchemy==3.1.1
Flask-Cors==3.0.10
Werkzeug==2.3.0
'''