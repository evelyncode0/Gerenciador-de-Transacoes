import pickle

# 1. Carregar o estoque inicial
with open('estoque_inicial.pkl', 'rb') as arq:
    estoque = pickle.load(arq)   # dicionário carregado
    print(f"estoque_inicial: {estoque}")


# 2. Abrir o arquivo de log
log = open('log_de_erros.txt', 'w')

# 3. Processar o arquivo de transações
with open('transacoes.txt', 'r') as arq_trans:
    for linha in arq_trans:

        linha = linha.strip()   # remove \n

        # Ignorar linhas vazias
        if linha == "":
            continue

  
        # 3.1. Validar linha com try/except
        try:
            tipo, nome, qtd = linha.split(',')
            qtd = int(qtd)      # tenta transformar em número
        except:
            log.write(f"Linha inválida: {linha}\n")
            continue   # pula para a próxima

        # 3.2. Processar ENTRADA
        # Adicione a quantidade ao estoque. Se o produto não existir, crie-o no dicionário de estoque.
        if tipo == "ENTRADA":
            estoque[nome] = estoque.get(nome, 0) + qtd
            continue


        # 3.3. Processar SAIDA
        if tipo == "SAIDA":

            # Produto não existe
            if nome not in estoque:
                log.write(f"ERRO: Tentativa de venda de '{nome}', produto não cadastrado.\n")
                continue

            # Estoque insuficiente
            if estoque[nome] < qtd:
                log.write(
                    f"ERRO: Venda de '{nome}' falhou. Estoque: {estoque[nome]}, Pedido: {qtd}.\n"
                )
                continue

            # Venda válida então subtrai
            estoque[nome] -= qtd
            continue


        # 3.4. Tipo inválido (nem ENTRADA nem SAIDA)
        log.write(f"ERRO: Tipo de transação desconhecido: {linha}\n")



# 4. Salvar o estoque final em estoque_final.pkl
with open('estoque_final.pkl', 'wb') as arq:
    pickle.dump(estoque, arq)


# 5. Fechar arquivo de log
log.close()

print("Processamento finalizado! Arquivo 'estoque_final.pkl' gerado.")
print(f"estoque_final: {estoque}")
