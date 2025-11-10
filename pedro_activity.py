import mysql.connector
from mysql.connector import Error

try:

    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="banco_dados"
    )

    if conexao.is_connected():
        print("✅ VOCÊ CONECTOU NO BANCO DE DADOS\n")

        cursor = conexao.cursor()


        produtos = [
            ("BORRACHA", 2.5, 4),
            ("CANETA_AZUL", 4.3, 5),
            ("CANETAO_PRETO", 5.2, 7)
        ]

        for nome, preco_inicial, preco_atualizado in produtos:
            sql = "INSERT INTO b_produtos (nm_produto, vl_produto) VALUES (%s, %s)"
            valores = (nome, preco_inicial)
            cursor.execute(sql, valores)

        conexao.commit()
        print("✅ PRODUTOS INSERIDOS COM SUCESSO!\n")

 
        cursor.execute("SELECT * FROM b_produtos")
        linhas = cursor.fetchall()

        print("📦 TABELA DE PRODUTOS:")
        print("-" * 40)
        print(f"{'ID':<5} {'PRODUTO':<20} {'VALOR':<10}")
        print("-" * 40)

        for linha in linhas:
            id_produto, nm_produto, vl_produto = linha
            print(f"{id_produto:<5} {nm_produto:<20} {vl_produto:<10.2f}")

        print("-" * 40)

except Error as e:
    print("❌ ERRO AO CONECTAR NO BANCO DE DADOS:", e)

finally:
    if conexao.is_connected():
        cursor.close()
        conexao.close()
        print("\n🔒 CONEXÃO ENCERRADA.")
