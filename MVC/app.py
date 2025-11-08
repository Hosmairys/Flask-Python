
# 1 - Importar 

from flask import Flask, render_template, request, redirect, url_for

# 2. Criação do aplicativo Flask

app = Flask(__name__)

# 3. Nosso "banco de dados" são apenas dados de exemplo para começar.

lista_tarefas = [
    "Aprender HTML",
    "Lutar MMA",
    "Fazer o Almoço"

]

# Rotas 
#GET - Listar, POST Cadastrar
@app.route("/", methods=['GET', 'POST']) #Rota padrão
def index():
    #Se ele quer cadastrar:
    if request.method == 'POST':

        
        nova_tarefa = request.form['tarefa']

        
        lista_tarefas.append(nova_tarefa)

        #Rediciono para o index (recargar a pagina)
        return redirect(url_for('index'))


    return render_template("index.html", tarefas=lista_tarefas) #para retornar site, conectar python com HTML

if __name__ == '__main__': #para o codigo roda precisamos de crear esto
    app.run(debug=True)

