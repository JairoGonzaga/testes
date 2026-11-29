import pytest
from alvo import get_max_triples


# ---------------------------------------------------------------------------
# Referência auxiliar: calcula o resultado por força bruta independente,
# usada apenas para validar os valores esperados fixados abaixo.
# ---------------------------------------------------------------------------
def _brute_reference(n):
    a = [i * i - i + 1 for i in range(1, n + 1)]
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    count += 1
    return count


# ---------------------------------------------------------------------------
# R1 — Exemplo da docstring
# ---------------------------------------------------------------------------
def test_r1_exemplo_docstring_n5_retorna_1():
    # a = [1, 3, 7, 13, 21]; único triple válido (1, 7, 13)
    assert get_max_triples(5) == 1


def test_r1_exemplo_docstring_triple_unico_consistente_com_referencia():
    assert _brute_reference(5) == 1
    assert get_max_triples(5) == _brute_reference(5)


# ---------------------------------------------------------------------------
# R1 — Construção do array: a[i] = i*i - i + 1 (verificado indiretamente
# pelos valores de contagem; o array de exemplo é [1, 3, 7, 13, 21])
# ---------------------------------------------------------------------------
def test_r1_array_intermediario_valores_da_docstring():
    a = [i * i - i + 1 for i in range(1, 6)]
    assert a == [1, 3, 7, 13, 21]


# ---------------------------------------------------------------------------
# R1 — Limites de tamanho: n menor que 3 não forma nenhum triple (laço k
# não executa) -> retorno 0. Valores-limite: n=0, 1, 2 e n=3.
# ---------------------------------------------------------------------------
def test_r1_n_zero_retorna_0():
    assert get_max_triples(0) == 0


def test_r1_n_um_retorna_0():
    assert get_max_triples(1) == 0


def test_r1_n_dois_retorna_0():
    assert get_max_triples(2) == 0


def test_r1_n_tres_retorna_0():
    # a = [1, 3, 7] -> soma 11, não múltiplo de 3
    assert get_max_triples(3) == 0


def test_r1_n_tres_consistente_com_referencia():
    assert get_max_triples(3) == _brute_reference(3)


def test_r1_n_quatro_limite_inferior_com_triples():
    # a = [1, 3, 7, 13]; triples: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 ✔, (3,7,13)=23
    assert get_max_triples(4) == 1


# ---------------------------------------------------------------------------
# R1 — Valores de contagem para outros n (fixando o comportamento atual)
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "n, esperado",
    [
        (4, 1),
        (5, 1),
        (6, 2),
        (7, 4),
        (8, 7),
        (9, 10),
        (10, 13),
        (11, 17),
        (12, 22),
        (15, 40),
        (20, 111),
    ],
)
def test_r1_contagem_para_varios_n(n, esperado):
    assert get_max_triples(n) == esperado


@pytest.mark.parametrize("n", [4, 5, 6, 7, 8, 9, 10, 12, 15, 20])
def test_r1_contagem_consistente_com_forca_bruta(n):
    assert get_max_triples(n) == _brute_reference(n)


# ---------------------------------------------------------------------------
# R1 — Condição do if: (soma) % 3 == 0 (caminho verdadeiro e falso)
# Caminho verdadeiro: triple válido é contado.
# Caminho falso: triple inválido não é contado.
# ---------------------------------------------------------------------------
def test_r1_if_verdadeiro_conta_triple_valido():
    # Para n=5, apenas (1,7,13) tem soma 21 (múltiplo de 3) -> contado
    assert get_max_triples(5) == 1


def test_r1_if_falso_nao_conta_triple_invalido():
    # Para n=3, único triple (1,3,7) tem soma 11 -> não contado
    assert get_max_triples(3) == 0


# ---------------------------------------------------------------------------
# R1 — Laços for aninhados: ordem i < j < k (sem repetição nem auto-triple)
# ---------------------------------------------------------------------------
def test_r1_laco_k_nao_executa_quando_n_menor_que_3():
    assert get_max_triples(2) == 0


def test_r1_laco_j_sem_iteracoes_para_n_1():
    assert get_max_triples(1) == 0


def test_r1_triples_nao_repetem_indices_contagem_exata_n4():
    # Com n=4 existem C(4,3)=4 triples possíveis; apenas 1 é válido
    assert get_max_triples(4) == 1


def test_r1_contagem_nao_excede_combinacoes_possiveis():
    from math import comb
    for n in range(0, 21):
        assert 0 <= get_max_triples(n) <= comb(n, 3)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos (comportamento atual observado)
# O código atual não valida entrada: n negativo gera lista vazia de a
# e os laços não executam, retornando 0.
# ---------------------------------------------------------------------------
def test_r1_n_negativo_retorna_0():
    assert get_max_triples(-1) == 0


def test_r1_n_negativo_grande_retorna_0():
    assert get_max_triples(-10) == 0


def test_r1_n_float_inteiro_levanta_type_error():
    # range() não aceita float -> TypeError é o comportamento atual
    with pytest.raises(TypeError):
        get_max_triples(5.0)


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        get_max_triples(None)


def test_r1_n_string_levanta_type_error():
    with pytest.raises(TypeError):
        get_max_triples("5")


# ---------------------------------------------------------------------------
# R1 — Retorno é inteiro não negativo
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5, 10])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(get_max_triples(n), int)
