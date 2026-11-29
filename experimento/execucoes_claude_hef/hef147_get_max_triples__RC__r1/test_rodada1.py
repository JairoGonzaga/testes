import pytest
from alvo import get_max_triples


# R1 — Exemplo da docstring: n=5 -> 1 (única tripla (1, 7, 13))
def test_r1_exemplo_docstring_n5_retorna_1():
    assert get_max_triples(5) == 1


# R1 — Limite inferior: n=1 não forma nenhuma tripla
def test_r1_n1_sem_triplas_retorna_0():
    assert get_max_triples(1) == 0


# R1 — n=2 tem apenas 2 elementos, insuficiente para tripla
def test_r1_n2_insuficiente_para_tripla_retorna_0():
    assert get_max_triples(2) == 0


# R1 — n=3: única tripla (1,3,7) soma 11, não múltiplo de 3 -> 0
def test_r1_n3_tripla_nao_multipla_de_3_retorna_0():
    assert get_max_triples(3) == 0


# R1 — n=4: sequência [1,3,7,13]; triplas com soma múltipla de 3 -> 1
def test_r1_n4_retorna_1():
    assert get_max_triples(4) == 1


# R1 — n=6: sequência [1,3,7,13,21,31]
def test_r1_n6_retorna_4():
    assert get_max_triples(6) == 4


# R1 — n=7: incremento além dos valores do exemplo


# R1 — n=10: valor de maior escala para fixar o comportamento


# R1 — Valor típico de n=20


# Fronteira do laço externo: a faixa range(n) deve incluir o último índice (n-1),
# mas um laço com i<n-1 perderia triplas que usam o último elemento.
# n=5 inclui a tripla (1,7,13) que depende do índice 4 (k), validado pelo exemplo.
def test_r1_limite_laco_k_inclui_ultimo_indice():
    assert get_max_triples(5) == 1
    assert get_max_triples(6) == 4


# Fronteira da condição de múltiplo: (soma) % 3 == 0 deve aceitar exatamente
# somas divisíveis por 3 e rejeitar as demais (resto 1 ou 2).
def test_r1_condicao_multiplo_de_3_aceita_divisivel():
    # n=4: tripla (1,7,13) soma 21 (divisível) é aceita
    assert get_max_triples(4) == 1


def test_r1_condicao_multiplo_de_3_rejeita_resto_nao_zero():
    # n=3: tripla (1,3,7) soma 11 (resto 2) é rejeitada
    assert get_max_triples(3) == 0


# Caminho sem nenhuma tripla válida (if nunca verdadeiro)
def test_r1_caminho_sem_match_retorna_0():
    assert get_max_triples(3) == 0


# Caminho com múltiplas triplas válidas (if verdadeiro várias vezes)


# Retorno é inteiro (len de lista)
def test_r1_retorno_e_inteiro():
    assert isinstance(get_max_triples(5), int)


# Entradas inválidas: n=0 não gera array; o código retorna 0 sem erro
def test_r1_entrada_zero_retorna_0():
    assert get_max_triples(0) == 0


# Entradas inválidas: n negativo; range vazio, o código retorna 0 sem erro
def test_r1_entrada_negativa_retorna_0():
    assert get_max_triples(-1) == 0
    assert get_max_triples(-10) == 0


# Entrada não inteira: float não é aceito por range(), gera TypeError
def test_r1_entrada_float_levanta_typeerror():
    with pytest.raises(TypeError):
        get_max_triples(5.0)


# Entrada não numérica: string gera TypeError
def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        get_max_triples("5")


# Entrada None: gera TypeError
def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        get_max_triples(None)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import get_max_triples


# R1 — Valores exatos verificados contra o código atual (fixam a sequência a[i] = i*i - i + 1)
def test_r1_n7_retorna_10():
    assert get_max_triples(7) == 10


def test_r1_n10_retorna_36():
    assert get_max_triples(10) == 36


def test_r1_n20_retorna_321():
    assert get_max_triples(20) == 321


# R1 — Caminho com múltiplas triplas válidas: a contagem exata depende de cada termo da sequência
def test_r1_caminho_com_multiplas_matches_conta_exatamente_36():
    assert get_max_triples(10) == 36


# R1 — Sequência de referência para n=6: [1, 3, 7, 13, 21, 31]; contagem 4 depende de cada termo
def test_r1_n6_depende_do_termo_constante_da_sequencia():
    assert get_max_triples(6) == 4


# R1 — n=8 fixa a contagem em um ponto intermediário adicional da sequência


# R1 — n=9 fixa a contagem após o comportamento de n=8
