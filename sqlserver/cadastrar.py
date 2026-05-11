def cadastrar_produto():
    conn = conectar()
    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        print("\n--- CADASTRO DE PRODUTO (MARGEM 20%) ---")
        
        descricao = input("Descrição do Produto: ")
        categoria = input("Categoria: ")
        v_compra = float(input("Valor de Compra: "))

        # Calcula automaticamente
        v_venda = v_compra * 1.20
        lucro = v_venda - v_compra

        sql_insert = """
        INSERT INTO tb_produtos 
        (descricao_produto, categoria, valor_compra, lucro_obtido, valor_venda) 
        VALUES (%s, %s, %s, %s, %s)
        """
        valores = (descricao, categoria, v_compra, lucro, v_venda)
        cursor.execute(sql_insert, valores)
        conn.commit()

        last_id = cursor.lastrowid

        cursor.execute("""
        SELECT descricao_produto, categoria, valor_venda, lucro_obtido 
        FROM tb_produtos 
        WHERE id_produto = %s
        """, (last_id,))

        resultado = cursor.fetchone()

        if resultado:
            print("\n" + "="*30)
            print("   PRODUTO CADASTRADO NO DB")
            print("="*30)
            print(f"Descrição: {resultado[0]}")
            print(f"Categoria: {resultado[1]}")
            print(f"Valor Venda: R$ {resultado[2]:.2f}")
            print(f"Lucro: R$ {resultado[3]:.2f}")
            print("="*30)

    except ValueError:
        print("\n[Erro]: Digite apenas números válidos (ex: 10.50).")
    except Exception as e:
        print(f"\n[Erro]: {e}")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
