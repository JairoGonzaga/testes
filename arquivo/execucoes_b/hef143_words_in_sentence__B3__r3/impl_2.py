def words_in_sentence(sentence):
    # Estratégia alternativa: crivo de Eratóstenes pré-computado para os
    # comprimentos possíveis (até 100), em vez de testar primalidade por palavra.
    limite = 101
    crivo = [True] * limite
    crivo[0] = False
    crivo[1] = False
    for i in range(2, int(limite ** 0.5) + 1):
        if crivo[i]:
            for j in range(i * i, limite, i):
                crivo[j] = False

    palavras = sentence.split(" ")
    resultado = [p for p in palavras if p and crivo[len(p)]]
    return " ".join(resultado)
