import sqlite3

conexao = sqlite3.connect('vendas.db')

cursor = conexao.cursor()

cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    ''')
# CRIANDO USUARIO
def criar_user(nome, email):

    sql = 'INSERT INTO usuarios(nome, email) values(?, ?)'

    cursor.execute(sql, (nome, email))

    conexao.commit()

print("Usuario criado com sucesso")

#LISTANDO USUARIOS
def ver_usuarios():
    sql = 'SELECT * FROM usuarios'

    cursor.execute(sql)

    usuarios = cursor.fetchall()
    return usuarios
 
#ATUALIZANDO USUARIO

def atualizar_user(id_usuario, novo_email):
    sql = "UPDATE usuarios SET email = ? WHERE id = ?"
    
    cursor.execute(sql, (novo_email, id_usuario))
    
    conexao.commit()

    print(f"Usuário {id_usuario} atualizado!")

#DELETAR USUARIO

def deletar_user(id_usuario):
    sql = 'DELETE FROM usuarios WHERE id = ?'

    cursor.execute(sql, (id_usuario,))
    
    conexao.commit()
    
    print(f"Usuario deletado com sucesso: {id_usuario}")


deletar_user(2)

print(ver_usuarios())