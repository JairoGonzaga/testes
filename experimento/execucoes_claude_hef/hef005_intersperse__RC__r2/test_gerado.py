import pytest
from alvo import intersperse


# R1 — Insere 'delimeter' entre cada dois elementos consecutivos da lista.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: if not numbers -> return []
    assert intersperse([], 4) == []


def test_r1_lista_vazia_com_delimitador_zero():
    assert intersperse([], 0) == []


def test_r1_lista_vazia_com_delimitador_negativo():
    assert intersperse([], -7) == []


def test_r1_exemplo_da_docstring():
    # Exemplo literal da especificação
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_um_unico_elemento_nao_recebe_delimitador():
    # Caminho: numbers[:-1] vazio -> laço não executa; apenas append do último
    assert intersperse([5], 9) == [5]


def test_r1_dois_elementos_um_delimitador():
    # Menor caso com laço executando exatamente uma vez
    assert intersperse([1, 2], 0) == [1, 0, 2]


def test_r1_tres_elementos_dois_delimitadores():
    assert intersperse([10, 20, 30], -1) == [10, -1, 20, -1, 30]


def test_r1_delimitador_igual_a_elemento_da_lista():
    # O delimitador não é consumido/filtrado pelos elementos
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


def test_r1_delimitador_zero():
    assert intersperse([1, 2, 3, 4], 0) == [1, 0, 2, 0, 3, 0, 4]


def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -4) == [1, -4, 2, -4, 3]


def test_r1_elementos_negativos_preservados():
    assert intersperse([-1, -2, -3], 5) == [-1, 5, -2, 5, -3]


def test_r1_elementos_repetidos_sao_preservados_na_ordem():
    assert intersperse([3, 1, 3, 1], 2) == [3, 2, 1, 2, 3, 2, 1]


def test_r1_ultimo_elemento_nao_recebe_delimitador_no_fim():
    # Fronteira: o delimitador aparece apenas entre elementos, nunca ao final
    resultado = intersperse([1, 2, 3], 4)
    assert resultado[-1] == 3
    assert resultado[-2] == 4


def test_r1_primeiro_elemento_nao_recebe_delimitador_no_inicio():
    # Fronteira: o primeiro elemento vem antes de qualquer delimitador
    resultado = intersperse([1, 2, 3], 4)
    assert resultado[0] == 1
    assert resultado[1] == 4


def test_r1_tamanho_do_resultado_para_n_elementos():
    # Para n >= 1, o resultado tem 2n - 1 elementos
    for n in range(1, 10):
        lista = list(range(n))
        assert len(intersperse(lista, 99)) == 2 * n - 1


def test_r1_tamanho_do_resultado_para_lista_vazia():
    assert len(intersperse([], 99)) == 0


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3]
    copia = list(entrada)
    intersperse(entrada, 4)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_a_mesma_referencia():
    entrada = [1, 2, 3]
    resultado = intersperse(entrada, 4)
    assert resultado is not entrada


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(intersperse([1, 2], 3), list)
    assert isinstance(intersperse([], 3), list)


def test_r1_lista_grande():
    entrada = list(range(100))
    esperado = []
    for i, v in enumerate(entrada):
        esperado.append(v)
        if i < len(entrada) - 1:
            esperado.append(-1)
    assert intersperse(entrada, -1) == esperado


def test_r1_delimitador_grande():
    assert intersperse([1, 2], 10**12) == [1, 10**12, 2]
