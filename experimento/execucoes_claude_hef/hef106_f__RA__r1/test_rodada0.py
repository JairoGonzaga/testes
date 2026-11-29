import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 - Comportamento principal (exemplo da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_f5():
    # i=1 (ímpar): soma 1..1 = 1
    # i=2 (par): 2! = 2
    # i=3 (ímpar): soma 1..3 = 6
    # i=4 (par): 4! = 24
    # i=5 (ímpar): soma 1..5 = 15
    assert f(5) == [1, 2, 6, 24, 15]


# ---------------------------------------------------------------------------
# R1 - Caminho "ímpar" (if i%2 == 0 falso -> else)
# ---------------------------------------------------------------------------

def test_r1_primeiro_elemento_impar_soma_1():
    # i=1 é ímpar: soma de 1 até 1 = 1
    assert f(1) == [1]


def test_r1_impar_3_soma_1_a_3():
    # i=3 ímpar: 1+2+3 = 6 (valor já na posição 3 de f(3))
    assert f(3) == [1, 2, 6]


def test_r1_impar_5_soma_1_a_5():
    # i=5 ímpar: 1+2+3+4+5 = 15
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_impar_7_soma_1_a_7():
    # i=7 ímpar: 1+...+7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


# ---------------------------------------------------------------------------
# R1 - Caminho "par" (if i%2 == 0 verdadeiro -> fatorial)
# ---------------------------------------------------------------------------

def test_r1_primeiro_par_fatorial_de_2():
    # i=2 par: 2! = 2 (f(2) = [1, 2])
    assert f(2) == [1, 2]


def test_r1_par_4_fatorial_de_4():
    # i=4 par: 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_r1_par_6_fatorial_de_6():
    # i=6 par: 6! = 720
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_r1_par_8_fatorial_de_8():
    # i=8 par: 8! = 40320
    assert f(8) == [1, 2, 6, 24, 15, 720, 28, 40320]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho do retorno (len == n)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
def test_r1_tamanho_da_lista_igual_a_n(n):
    assert len(f(n)) == n


# ---------------------------------------------------------------------------
# R1 - Valores-limite do laço externo (range(1, n+1))
# ---------------------------------------------------------------------------

def test_r1_limite_n_zero_retorna_lista_vazia():
    # range(1, 1) é vazio -> lista vazia
    assert f(0) == []


def test_r1_limite_n_negativo_retorna_lista_vazia():
    # range(1, n+1) com n<0 é vazio -> lista vazia
    assert f(-1) == []
    assert f(-5) == []


def test_r1_limite_n_um_retorna_um_elemento():
    assert f(1) == [1]


def test_r1_limite_n_dois_retorna_dois_elementos():
    assert f(2) == [1, 2]


# ---------------------------------------------------------------------------
# R1 - Fronteira da paridade (i%2 == 0 para par, else para ímpar)
# ---------------------------------------------------------------------------

def test_r1_fronteira_paridade_alterna_corretamente():
    # Verifica a alternância de fatorial/soma nas fronteiras par/ímpar
    resultado = f(6)
    # índices pares (i=2,4,6) -> fatoriais; ímpares (i=1,3,5) -> somas
    assert resultado[1] == 2     # 2!
    assert resultado[3] == 24    # 4!
    assert resultado[5] == 720   # 6!
    assert resultado[0] == 1     # soma 1..1
    assert resultado[2] == 6     # soma 1..3
    assert resultado[4] == 15    # soma 1..5


# ---------------------------------------------------------------------------
# R1 - Laço interno do fatorial (range(1, i+1), x *= j, x começa em 1)
# ---------------------------------------------------------------------------

def test_r1_fatorial_interno_multiplicacao_inicia_em_1():
    # Para i=2 o fatorial é 1*2 = 2, não 0 (x começa em 1)
    assert f(2)[1] == 2


def test_r1_fatorial_interno_nao_zera_resultado():
    # Garante que o produto não colapsa para 0
    assert f(10)[9] == 3628800  # 10!


# ---------------------------------------------------------------------------
# R1 - Laço interno da soma (range(1, i+1), x += j, x começa em 0)
# ---------------------------------------------------------------------------

def test_r1_soma_interna_inicia_em_0_para_i_1():
    # Para i=1 a soma é 0 + 1 = 1
    assert f(1)[0] == 1


def test_r1_soma_interna_acumula_corretamente():
    # Para i=9 (ímpar): 1+2+...+9 = 45
    assert f(9)[8] == 45


# ---------------------------------------------------------------------------
# R1 - Entradas de tipo não inteiro (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_float_levanta_typeerror():
    # range() não aceita float -> TypeError
    with pytest.raises(TypeError):
        f(3.0)


def test_r1_entrada_none_levanta_typeerror():
    # n+1 com None -> TypeError
    with pytest.raises(TypeError):
        f(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        f("5")


# ---------------------------------------------------------------------------
# R1 - Tipo do retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(f(5), list)


def test_r1_retorno_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in f(7))


# ---------------------------------------------------------------------------
# R1 - Valores de referência fixados (regressão)
# ---------------------------------------------------------------------------

def test_r1_regressao_f10_completo():
    assert f(10) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


def test_r1_regressao_f0_e_negativos_vazios():
    assert f(0) == []
    assert f(-10) == []
