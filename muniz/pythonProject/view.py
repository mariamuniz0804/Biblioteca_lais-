from flask import Flask, jsonify, request
from main import app, con

@app.route('/listar_livros', methods=['GET'])
def listar_livros():
    try:
        cur = con.cursor()
        cur.execute('select id_livro, titulo, autor, ano_publicacao from livro')
        livros = cur.fetchall()

        livros_lista = []
        for livro in livros:
            livros_lista.append({
                'id_livro': livro[0],
                'titulo': livro[1],
                'autor': livro[2],
                'ano_publicacao': livro[3]
            })

        return jsonify(mensagem= "Lista de livros", livros=livros_lista)
    except Exception as e:
        return jsonify({"message": "Erro ao consultar o banco de dados: {e}"}), 500
    finally:
        cur.close()


@app.route('/criar_livro', methods=['POST'])
def criar_livro():

    try:
        dados = request.get_json()

        titulo = dados.get('titulo')
        autor = dados.get('autor')
        ano_publicacao = dados.get('ano_publicacao')

        cur = con.cursor()

        cur.execute('select 1 from livro where titulo = ?', (titulo,))
        if cur.fetchone():
            return jsonify({"message": "Livro já cadastrado"}), 400

        cur.execute('insert into livro (titulo, autor, ano_publicacao) values (?, ?, ?)',
                    (titulo, autor, ano_publicacao))

        con.commit()
        return jsonify({"message": "Livro criado com sucesso",
                'livro': {
                "titulo": titulo,
                "autor": autor,
                "ano_publicacao": ano_publicacao
        }
        }), 201

    except Exception as e:
        return jsonify({"message": "Erro cadastrar o livro:"}), 500
    finally:
        cur.close()

@app.route('/editar_livro/<int:id>', methods=['PUT'])
def editar_livro(id):
    cur = con.cursor()
    cur.execute("select id_livro, titulo, autor, ano_publicacao from livro where id_livro = ?", (id,))
    tem_livro = cur.fetchone()

    if not tem_livro:
        cur.close()
        return jsonify({"message": "Livro não encontrado"}), 404
    dados = request.get_json()
    titulo = dados.get('titulo')
    autor = dados.get('autor')
    ano_publicacao = dados.get('ano_publicacao')

    cur.execute("update livro set titulo = ?, autor = ?, ano_publicacao = ? where id_livro = ?",(titulo, autor, ano_publicacao, id))

    con.commit()
    cur.close()

    return jsonify({"message": "Livro atualizado com sucesso",
                    "livro": {
                        "id_livro": id,
                        "titulo": titulo,
                        "autor": autor,
                        "ano_publicacao": ano_publicacao
                    }
                    })

@app.route('/deletar_livro/<int:id>', methods=['DELETE'])
def deletar_livro(id):
    cur = con.cursor()

    cur.execute('select id_livro from livro where id_livro = ?', (id,))

    if not cur.fetchone():
        cur.close()
        return jsonify({"error": "Livro não encontrado"}), 404

    cur.execute("delete from livro where id_livro = ?", (id,))
    con.commit()
    cur.close()

    return jsonify({"message": "Livro deletado com sucesso", 'id_livro':id})


@app.route('/criar_usuario', methods=['POST'])
def criar_usuario():

    try:
        dados = request.get_json()

        nome = dados.get('nome')
        senha = dados.get('senha')

        cur = con.cursor()

        cur.execute('select 1 from usuario where nome = ?', (nome,))
        if cur.fetchone():
            return jsonify({"message": "Usuário já cadastrado"}), 400

        cur.execute('insert into usuario (nome, senha ) values (?, ?)',
                    (nome, senha))

        con.commit()
        return jsonify({"message": "Usuário criado com sucesso",
                'usuario': {
                "nome": nome,
                "senha": senha,
        }
        }), 201

    except Exception as e:
        return jsonify({"message": "Erro cadastrar ao cadastrar o usuário:"}), 500
    finally:
        cur.close()
