# 📝 Projeto Lista de Tarefas - Flask Python

Este é um projeto simples de uma **Lista de Tarefas** criado com o framework **Flask** como parte do curso de **Programação em Python**.  
O objetivo é aplicar conceitos de desenvolvimento web com **Flask**, utilizando o padrão **MVC** (Model-View-Controller).

---

## 🚀 Funcionalidades

- ✅ Adicionar novas tarefas  
- 📋 Exibir lista de tarefas dinamicamente  
- 💅 Interface simples, moderna e responsiva  

---

## 🧠 Tecnologias Utilizadas

- **Python 3**
- **Flask**
- **HTML5 / CSS3**
- **Jinja2** (para renderização dinâmica dos templates)

---

## 📁 Estrutura do Projeto

O projeto segue a arquitetura **MVC**:

```

MVC/
│
├── app.py                # Arquivo principal da aplicação Flask
├── templates/
│   └── index.html        # Template HTML principal
└── static/               # (Opcional) Arquivos CSS, JS, imagens etc.

````

---

## ⚙️ Como Executar o Projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/Hosmairys/Flask-Python.git
cd Flask-Python/MVC
````

### 2️⃣ Criar e ativar um ambiente virtual (recomendado)

```bash
python -m venv venv
source venv/bin/activate      # Linux / Mac
venv\Scripts\activate         # Windows
```

### 3️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Executar o servidor Flask

```bash
python app.py
```

Acesse a aplicação em:
👉 **[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

---

## 💻 Estrutura do Template HTML

O template `index.html` exibe a lista de tarefas e o formulário para adicionar novas:

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width='device-width', initial-scale=1.0">
    <title>Lista de Tarefas</title>
</head>
<body>
    <div class="container">
        <h1>Minha Lista de Tarefas</h1>

        <form method="POST">
            <label>Nova Tarefa:</label>
            <input type="text" name="tarefa" required>
            <button type="submit">Adicionar</button>
        </form>

        <h2>Tarefas Atuais:</h2>

        <ul>
            {% for tarefa in tarefas %}
                <li>{{ tarefa }}</li>
            {% endfor %}
        </ul>
    </div>
</body>
</html>
```

---

## 🧩 Conceitos Aplicados

* Estrutura **MVC**: separação entre Model, View e Controller
* Manipulação de **templates com Jinja2**
* Requisições **HTTP (GET e POST)**
* Renderização dinâmica no **Flask**

---

## 🤝 Contribuições

Contribuições são bem-vindas!
Para colaborar:

1. Faça um **fork** do projeto
2. Crie uma nova **branch** com sua funcionalidade (`git checkout -b minha-feature`)
3. Faça o **commit** das suas alterações (`git commit -m 'Minha nova feature'`)
4. Envie para o repositório remoto (`git push origin minha-feature`)
5. Abra um **Pull Request**

---

## 📜 Licença

Este projeto está sob a licença **MIT**.
Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.

---

### 👩‍💻 Autoria

Projeto desenvolvido por [**Hosmairys**](https://github.com/Hosmairys) durante o curso de **Programação em Python**.

```

---

Deseja que eu adicione um exemplo do código `app.py` (backend Flask) no README também, para complementar a documentação?
```
