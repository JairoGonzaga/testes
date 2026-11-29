def is_nested(string):
    # Estratégia alternativa: em vez de pilha, mapeamos cada colchete para +1/-1
    # e rastreamos a profundidade máxima já alcançada por um par "[" que se fecha
    # dentro de outro par. Um subsequência válida com aninhamento existe se, ao
    # percorrer a string, a profundidade atingida ao abrir um colchete for >= 2
    # considerando apenas colchetes que ainda podem ser casados.
    #
    # Abordagem: calculamos, para cada posição, o saldo de abertura não casado
    # (abertos - fechados) de forma gulosa. Um aninhamento válido existe quando
    # um "[" é aberto enquanto já há pelo menos um "[" pendente que será
    # fechado depois, ou seja, quando o saldo ao abrir chega a 1 antes de um
    # fechamento posterior que o consuma.

    # Passo 1: calcular, para cada "[" , se existe um "]" posterior que o possa fechar
    # (casamento guloso da esquerda para a direita, identificando aberturas
    # que são efetivamente fechadas).
    pending = 0          # aberturas ainda não fechadas (guloso)
    matched_opens = []   # índices de aberturas que foram casadas por algum ']'
    stack_positions = []
    for i, ch in enumerate(string):
        if ch == '[':
            stack_positions.append(i)
        elif ch == ']':
            if stack_positions:
                matched_opens.append(stack_positions.pop())
    # matched_opens contém os índices de '[' que têm um ']' correspondente.
    # Ordenamos esses índices para inspecionar a sequência de casamentos.
    matched_set = set(matched_opens)

    # Passo 2: reconstruir a profundidade considerando somente os pares casados
    # (uma subsequência válida). Se em algum ponto a profundidade for >= 2,
    # há aninhamento.
    depth = 0
    for i, ch in enumerate(string):
        if ch == '[' and i in matched_set:
            depth += 1
            if depth >= 2:
                return True
        elif ch == ']' and depth > 0:
            # Fecha o par mais recente; só conta se seu '[' foi casado
            depth -= 1
    return False
