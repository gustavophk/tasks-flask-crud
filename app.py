from flask import Flask, request
from models.task import Task

#criar aplicação
#__name__ == "__main__"
app = Flask(__name__)#nome do arquivo

#CRUD - Create, Read, Update, Delete
# Tabela: Tarefa

tasks = []

@app.route('/tasks', methods=['POST'])#podendo adicionar varios metodos na lista de methods
def create_task():
    data = request.get_json() #adicionar
    print(data)
    return "Teste"
if __name__ == "__main__":
    app.run(debug=True)