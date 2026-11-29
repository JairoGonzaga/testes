import pytest

from alvo import count_up_to


# R1 — Retorna a lista dos primeiros primos estritamente menores que n.

@pytest.mark.parametrize(
    "n, esperado",
    [
        (5, [2, 3]),
        (11, [2, 3, 5, 7]),
        (20, [2, 3, 5, 7, 11, 13, 17, 19]),
        (18, [2, 3, 5, 7, 11, 13, 17]),
    ],
)
def test_r1_exemplos_da_docstring(n, esperado):
    assert count_up_to(n) == esperado


@pytest.mark.parametrize("n", [0, 1])
def test_r1_limite_inferior_retorna_lista_vazia(n):
    assert count_up_to(n) == []


def test_r1_limite_2_nao_inclui_o_proprio_n():
    # n é exclusivo: 2 não é menor que 2, logo nenhum primo é retornado.
    assert count_up_to(2) == []


def test_r1_limite_3_inclui_apenas_o_2():
    assert count_up_to(3) == [2]


def test_r1_n_primo_nao_e_incluido():
    # 7 é primo, mas a regra exige valores estritamente menores que n.
    assert count_up_to(7) == [2, 3, 5]


def test_r1_n_composto_logo_apos_primo():
    # 8 não é primo; 7 é o último primo estritamente menor que 8.
    assert count_up_to(8) == [2, 3, 5, 7]


def test_r1_retorna_lista_ordenada_crescente():
    resultado = count_up_to(30)
    assert resultado == sorted(resultado)


def test_r1_todos_os_elementos_sao_primos_menores_que_n():
    n = 50
    resultado = count_up_to(n)

    def eh_primo(k):
        if k < 2:
            return False
        return all(k % d for d in range(2, int(k ** 0.5) + 1))

    assert all(eh_primo(p) for p in resultado)
    assert all(p < n for p in resultado)
    primos_esperados = [k for k in range(2, n) if eh_primo(k)]
    assert resultado == primos_esperados
