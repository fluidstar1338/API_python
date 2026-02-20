from flask import Flask, jsonify, request

app = Flask(__name__)

livros = [
            {
        'id': 1,
        'titulo': '1984',
        'autor': 'George Orwell'
    },
    {
        'id': 2,
        'titulo': 'Dom Casmurro',
        'autor': 'Machado de Assis'
    },
    {
        'id': 3,
        'titulo': 'O Pequeno Príncipe',
        'autor': 'Antoine de Saint-Exupéry'
    },
    {
        'id': 4,
        'titulo': 'A Revolução dos Bichos',
        'autor': 'George Orwell'
    },
    {
        'id': 5,
        'titulo': 'O Hobbit',
        'autor': 'J.R.R. Tolkien'
    },
    {
        'id': 6,
        'titulo': 'Orgulho e Preconceito',
        'autor': 'Jane Austen'
    },
    {
        'id': 7,
        'titulo': 'O Código Da Vinci',
        'autor': 'Dan Brown'
    },
    {
        'id': 8,
        'titulo': 'Percy Jackson e o Ladrão de Raios',
        'autor': 'Rick Riordan'
    },
    {
        'id': 9,
        'titulo': 'A Menina que Roubava Livros',
        'autor': 'Markus Zusak'
    },
    {
        'id': 10,
        'titulo': 'O Alquimista',
        'autor': 'Paulo Coelho'
    }
]

@app.route("/livros",methods=['GET'])
def obter_livros():
    return jsonify(livros)

@app.route('/livros/<int:id>',methods=['GET'])
def obter_livro_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)
        
@app.route('/livros/<int:id>',methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])

@app.route('/livros',methods=['POST'])
def incluir_novo_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro)

    return jsonify(livros)

@app.route('/livros/<int:id>', methods=['DELETE'])
def excluir_livro(id):
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            del livros[indice]

    return jsonify(livros)

app.run(port=5000, host='localhost',debug=True)        