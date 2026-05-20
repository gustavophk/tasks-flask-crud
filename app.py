from flask import Flask, request, jsonify
from models.task import Task

#criar aplicação
#__name__ == "__main__"
app = Flask(__name__)#nome do arquivo

#CRUD - Create, Read, Update, Delete
# Tabela: Tarefa

#armazena instancias do task
tasks = []
task_id_control = 1
#CREATE
@app.route('/tasks', methods=['POST'])#podendo adicionar varios metodos na lista de methods
def create_task():
    global task_id_control #global pega ref fora do metodo
    data = request.get_json() #adicionar
    new_task = Task(id=task_id_control ,title=data.get("title"), description=data.get("description", ""))
    task_id_control += 1
    tasks.append(new_task)
    print(tasks)
    return jsonify({'message': "Nova tarefa criada com sucesso"})

#READ
@app.route('/tasks', methods=['GET'])
def get_tasks():
    task_list = [ task.to_dict() for task in tasks] #cria lista criando lista convertendo o objeto em dicionario
    output ={
            "tasks": task_list,
            "total_tasks": 0
            }
    
    return jsonify(output)

if __name__ == "__main__":
    app.run(debug=True)


'''
Detalhes: 

Sem persistência de dados, toda vez que for testar endpoints, adicionar uma task com POST e depois GET
Banco de dados proporciona persistencia de dados para isso.
'''