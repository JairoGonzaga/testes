import pytest
from alvo import count_up_to


# R1 — Retorna a lista dos primeiros primos estritamente menores que n.

@pytest.mark.parametrize(
    "n, esperado",
    [
        (5, [2, 3]),
        (11, [2, 3, 5, 7]),
        (0, []),
        (20, [2, 3, 5, 7, 11, 13, 17, 19]),
        (1, []),
        (18, [2, 3, 5, 7, 11, 13, 17]),
    ],
)
def test_r1_exemplos_da_docstring(n, esperado):
    assert count_up_to(n) == esperado


def test_r1_valor_limite_zero_retorna_lista_vazia():
    assert count_up_to(0) == []


def test_r1_valor_limite_um_retorna_lista_vazia():
    assert count_up_to(1) == []


def test_r1_valor_limite_dois_nao_inclui_o_proprio_n():
    # 2 não é menor que 2, portanto não deve ser incluído
    assert count_up_to(2) == []


def test_r1_valor_limite_tres_inclui_apenas_o_dois():
    assert count_up_to(3) == [2]


def test_r1_n_primo_nao_e_incluido_no_resultado():
    # 5 é primo, mas não é menor que 5
    assert count_up_to(5) == [2, 3]


def test_r1_n_composto_inclui_primos_ate_n_menos_um():
    # 4 é composto; resultado deve parar em 3
    assert count_up_to(4) == [2, 3]


def test_r1_resultado_e_lista_de_inteiros_em_ordem_crescente():
    resultado = count_up_to(30)
    assert isinstance(resultado, list)
    assert all(isinstance(x, int) for x in resultado)
    assert resultado == sorted(resultado)


def test_r1_todos_os_elementos_sao_primos_e_menores_que_n():
    n = 50
    resultado = count_up_to(n)
    for x in resultado:
        assert x < n
        assert x >= 2
        assert all(x % d != 0 for d in range(2, int(x ** 0.5) + 1))


def test_r1_resultado_contem_todos_os_primos_menores_que_n():
    n = 50
    esperado = [
        p for p in range(2, n)
        if all(p % d != 0 for d in range(2, int(p ** 0.5) + 1))
    ]
    assert count_up_to(n) == esperado
