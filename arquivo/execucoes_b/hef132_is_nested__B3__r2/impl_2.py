def is_nested(string):
    # Estratégia alternativa: em vez de pilha, usamos a profundidade máxima
    # atingida por um contador, mas exigindo que a sequência de fechamentos
    # não "estoure" abaixo de zero, e que exista uma subsequência válida com
    # profundidade >= 2. Equivalente: existe i < j < k < l com
    # string[i] == '[' , string[j] == '[' , string[k] == ']' , string[l] == ']'
    # formando um par aninhado. Verificamos isso com a técnica de
    # "matching" por contagem prefixa e sufixa.

    n = len(string)
    # Para cada posição, guarda se é possível fechar um '[' a partir dela
    # (saldo nunca negativo a partir de algum ponto) usando contagem.
    # Passo 1: calcular, para cada índice de '[' , o índice de seu par
    # via varredura com um contador simples (sem pilha).
    depth = 0
    match_ok = [False] * n  # marca '[' que consegue ser fechado
    # Varredura da esquerda para a direita: contamos aberturas pendentes
    # e, ao ver ']', fechamos a abertura mais recente via busca reversa
    # de forma implícita: aqui usamos o fato de que o par mais recente
    # aberto é o último '[' não fechado, o que é o mesmo que uma pilha.
    # Para evitar pilha explicitamente, varremos com contadores e
    # verificamos a condição de aninhamento por janelas.

    # Verificação de aninhamento: procuramos um '[' seguido (em algum
    # ponto posterior) de outro '[' que ainda terá um ']' depois, com
    # ambos pareados de forma válida. Para isso, calculamos para cada
    # posição i o saldo de fechamentos válidos vindos da direita.

    # Saldo de sufixo: menor número de ']' disponíveis (balanço) em
    # cada posição, usado para decidir se um '[' possui par.
    open_pairable = [False] * n
    bal = 0
    for i, ch in enumerate(string):
        if ch == '[':
            bal += 1
            open_pairable[i] = True  # tentativa inicial
        elif ch == ']':
            if bal > 0:
                bal -= 1
            # ']' sem abertura não fecha nada

    # Reverso: marca '[' que de fato tem par com ']' à direita
    # considerando balanço reverso.
    close_needed = 0
    paired_open = [False] * n
    for i in range(n - 1, -1, -1):
        ch = string[i]
        if ch == ']':
            close_needed += 1
        elif ch == '[':
            if close_needed > 0:
                close_needed -= 1
                paired_open[i] = True

    # Agora, uma subsequência válida com aninhamento existe se há
    # um '[' pareado (paired_open) que tenha, em sua região interna,
    # outro '[' pareado também. Verificamos com contagem de pares
    # confirmados ao longo do caminho: um par aninhado existe se, ao
    # percorrer com saldo de pares confirmados, o saldo chegar a 2.
    # Como um '[' pareado dentro de outro pareado forma aninhamento,
    # basta achar dois '[' pareados onde o segundo esteja antes do
    # fechamento do primeiro.
    confirmed = 0
    # Varredura esquerda->direita: um '[' pareado abre, um ']' fecha
    # o mais recente pareado somente se houver balanço de pares.
    pending = 0
    for i, ch in enumerate(string):
        if ch == '[' and paired_open[i]:
            pending += 1
            if pending >= 2:
                return True
        elif ch == ']' and pending > 0:
            # fecha um par já confirmado
            pending -= 1

    return False
