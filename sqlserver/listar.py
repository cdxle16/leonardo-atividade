import mysql.connector

def conectar():
    try:
        # Estabelece a conexão com o banco 'db' do XAMPP
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='db'
        )
        
        if conn.is_connected():
            return conn

    except mysql.connector.Error as erro:
        print(f"Erro ao conectar ao banco: {erro}")
        return None

# Teste rápido de conexão
if __name__ == "__main__":
    teste = conectar()
    if teste:
        print("Conexão bem-sucedida!")
        teste.close()

def listar_produtos():
    db = conectar()
    cursor = db.cursor()
    
    cursor.execute("SELECT descricao_produto, categoria, valor_venda, lucro_obtido FROM tb_produtos")
    produtos = cursor.fetchall()
    
    print(f"\n{'DESCRIÇÃO':<20} | {'CATEGORIA':<15} | {'VENDA':<10} | {'LUCRO':<10}")
    print("-" * 65)
    
    for p in produtos:
        print(f"{p[0]:<20} | {p[1]:<15} | R${p[2]:>8.2f} | R${p[3]:>8.2f}")
    
    db.close()

if __name__ == "__main__":
    listar_produtos()
