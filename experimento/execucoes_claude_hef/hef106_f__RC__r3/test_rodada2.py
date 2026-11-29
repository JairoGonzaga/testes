import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 — Comportamento principal: lista de tamanho n; índice i (1-based):
#      i par  -> i!
#      i ímpar -> soma 1..i
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_f5():
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_tamanho_da_lista_igual_a_n():
    for n in range(0, 15):
        assert len(f(n)) == n


def test_r1_n_zero_retorna_lista_vazia():
    # Caminho: range(1, 1) vazio -> nenhum laço executa
    assert f(0) == []


def test_r1_n_um_retorna_soma_do_primeiro_termo():
    # i=1 é ímpar -> soma 1..1 = 1
    assert f(1) == [1]


def test_r1_n_dois_primeiro_impar_segundo_par():
    # i=1 -> 1 ; i=2 (par) -> 2! = 2
    assert f(2) == [1, 2]


def test_r1_n_tres_ultimo_impar():
    # i=3 (ímpar) -> 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_r1_n_quatro_ultimo_par():
    # i=4 (par) -> 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_r1_n_seis_valores_mistos():
    # 1:1  2:2  3:6  4:24  5:15  6:720
    assert f(6) == [1, 2, 6, 24, 15, 720]


# ---------------------------------------------------------------------------
# R1 (fronteira par/ímpar) — o resto de i % 2 nos dois lados da comparação
# ---------------------------------------------------------------------------

def test_r1_fronteira_primeiro_indice_impar_usa_soma():
    # i=1: i%2 == 1 (ramo else) -> soma 1
    assert f(1)[0] == 1  # soma e fatorial coincidem em 1, valor complementar:
    assert f(3)[2] == 6  # i=3 soma (6), fatorial seria 6 também; reforça ramo else
    assert f(5)[4] == 15  # i=5 soma (15) != fatorial (120)


def test_r1_fronteira_primeiro_indice_par_usa_fatorial():
    # i=2: i%2 == 0 (ramo if) -> fatorial 2 (soma seria 3)
    assert f(2)[1] == 2
    assert f(4)[3] == 24  # fatorial 4! (soma seria 10)


# ---------------------------------------------------------------------------
# R1 — ramo do fatorial (laço interno com x *= j)
# ---------------------------------------------------------------------------

def test_r1_fatorial_de_numeros_pares_ate_dez():
    esperado = {2: 2, 4: 24, 6: 720, 8: 40320, 10: 3628800}
    resultado = f(10)
    for i, fat in esperado.items():
        assert resultado[i - 1] == fat


# ---------------------------------------------------------------------------
# R1 — ramo da soma (laço interno com x += j)
# ---------------------------------------------------------------------------

def test_r1_soma_de_numeros_impares_ate_dez():
    esperado = {1: 1, 3: 6, 5: 15, 7: 28, 9: 45}
    resultado = f(10)
    for i, soma in esperado.items():
        assert resultado[i - 1] == soma


def test_r1_soma_segue_formula_gauss_para_impares():
    # soma 1..i = i*(i+1)/2 para i ímpar
    resultado = f(21)
    for i in range(1, 22, 2):
        assert resultado[i - 1] == i * (i + 1) // 2


def test_r1_fatorial_segue_definicao_para_pares():
    import math
    resultado = f(20)
    for i in range(2, 21, 2):
        assert resultado[i - 1] == math.factorial(i)


# ---------------------------------------------------------------------------
# R1 — tipos e retorno
# ---------------------------------------------------------------------------

def test_r1_retorna_lista():
    assert isinstance(f(3), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in f(8))




def test_r1_chamadas_independentes_nao_compartilham_estado():
    a = f(4)
    b = f(4)
    assert a == b
    assert a is not b


# ---------------------------------------------------------------------------
# Entradas inválidas / limites negativos
# (o código não valida: range(1, n+1) com n negativo resulta em lista vazia)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_retorna_lista_vazia():
    assert f(-1) == []


def test_r1_n_muito_negativo_retorna_lista_vazia():
    assert f(-100) == []


def test_r1_n_nao_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        f(2.5)


def test_r1_n_none_levanta_erro():
    with pytest.raises(TypeError):
        f(None)


def test_r1_n_string_levanta_erro():
    with pytest.raises(TypeError):
        f("5")


# ---- testes adicionais (rodada 1) ----
import math
import pytest
from alvo import f


def test_r1_fatorial_exato_no_menor_indice_par():
    # i=2 deve ser exatamente 2! = 2; com acumulador 2 resultaria em 4
    assert f(2) == [1, 2]
    assert f(2)[1] != 4


def test_r1_fatorial_nao_superestimado_para_i_par_quatro():
    # i=4 deve ser exatamente 24; com acumulador 2 resultaria em 48
    assert f(4)[3] == 24
    assert f(4)[3] != 48


def test_r1_fatorial_exato_para_todos_pares_ate_doze():
    resultado = f(12)
    for i in range(2, 13, 2):
        assert resultado[i - 1] == math.factorial(i)


def test_r1_fatorial_de_dois_isolado_sem_fator_extra():
    # Garante que o produto parte de 1 e não de outro valor inicial
    assert f(2)[1] == math.factorial(2) == 2


def test_r1_fatorial_de_seis_exato():
    assert f(6)[5] == 720


def test_r1_fatorial_de_vinte_exato():
    assert f(20)[19] == math.factorial(20)


# ---- testes adicionais (rodada 2) ----
import math
from alvo import f


def test_r1_acumulador_fatorial_inicia_em_um_para_indice_dois():
    # Se o acumulador do fatorial começasse em 2, f(2)[1] seria 4
    assert f(2)[1] == 2


def test_r1_acumulador_soma_inicia_em_zero_para_indice_um():
    # Se o acumulador da soma começasse em 2, f(1)[0] seria 3
    assert f(1)[0] == 1


def test_r1_acumulador_soma_inicia_em_zero_para_indice_tres():
    # Se o acumulador da soma começasse em 2, f(3)[2] seria 8
    assert f(3)[2] == 6


def test_r1_acumulador_soma_inicia_em_zero_para_indice_cinco():
    assert f(5)[4] == 15


def test_r1_acumulador_fatorial_inicia_em_um_para_indice_quatro():
    assert f(4)[3] == 24


def test_r1_acumulador_fatorial_inicia_em_um_para_indice_dez():
    assert f(10)[9] == math.factorial(10)


def test_r1_soma_e_fatorial_exatos_para_n_sete():
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_r1_soma_exata_para_todos_impares_ate_quinze():
    resultado = f(15)
    for i in range(1, 16, 2):
        assert resultado[i - 1] == sum(range(1, i + 1))
