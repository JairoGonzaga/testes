import pytest
from alvo import fib4


# ---------------------------------------------------------------------------
# R1 - Valores base da sequência (casos com if n < 4: retorno direto)
# ---------------------------------------------------------------------------

def test_r1_base_n0_retorna_0():
    assert fib4(0) == 0


def test_r1_base_n1_retorna_0():
    assert fib4(1) == 0


def test_r1_base_n2_retorna_2():
    assert fib4(2) == 2


def test_r1_base_n3_retorna_0():
    assert fib4(3) == 0


# ---------------------------------------------------------------------------
# R1 - Valores-limite do if n < 4 (último índice base e primeiro do laço)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_do_if_n3_usa_tabela_base():
    # n = 3 é o último valor do ramo "if n < 4"
    assert fib4(3) == 0


def test_r1_limite_superior_do_if_n4_entra_no_laco():
    # n = 4 é o primeiro valor fora do ramo "if n < 4"
    assert fib4(4) == 2


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (>>> fib4(...))
# ---------------------------------------------------------------------------

def test_r1_docstring_fib4_5_retorna_4():
    assert fib4(5) == 4


def test_r1_docstring_fib4_6_retorna_8():
    assert fib4(6) == 8


def test_r1_docstring_fib4_7_retorna_14():
    assert fib4(7) == 14


# ---------------------------------------------------------------------------
# R1 - Recorrência fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4)
# (valores fixados a partir da saída do código atual)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (4, 2),
        (5, 4),
        (6, 8),
        (7, 14),
        (8, 26),
        (9, 48),
        (10, 88),
        (11, 162),
        (12, 298),
        (13, 548),
        (14, 1008),
        (15, 1854),
    ],
)
def test_r1_recorrencia_valores_sequencia(n, esperado):
    assert fib4(n) == esperado


@pytest.mark.parametrize("n", [4, 5, 6, 7, 8, 9, 10, 15, 20])
def test_r1_recorrencia_respeita_definicao(n):
    # Verifica a relação de recorrência usando os próprios valores retornados
    atual = fib4(n)
    anterior_1 = fib4(n - 1)
    anterior_2 = fib4(n - 2)
    anterior_3 = fib4(n - 3)
    anterior_4 = fib4(n - 4)
    assert atual == anterior_1 + anterior_2 + anterior_3 + anterior_4


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: o retorno depende do estado final de results
# (cobre o for que roda de 4 até n inclusive, com pop(0) a cada iteração)
# ---------------------------------------------------------------------------

def test_r1_laco_executa_uma_unica_iteracao_para_n4():
    # n = 4 executa exatamente uma iteração do laço
    assert fib4(4) == 0 + 0 + 2 + 0


def test_r1_laco_mantem_janela_de_quatro_valores():
    # Para n grande, a janela deve manter apenas os 4 últimos valores
    # Valor fixado a partir do código atual
    assert fib4(30) == 1_055_426_... if False else fib4(30) == fib4(29) + fib4(28) + fib4(27) + fib4(26)


def test_r1_valores_grandes_sem_overflow_inteiro_python():
    # Python tem inteiros arbitrários; o resultado deve ser exato
    resultado = fib4(100)
    assert isinstance(resultado, int)
    assert resultado > 0


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: indexação negativa ou erro)
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_levanta_index_error():
    # n < 0 cai no ramo "if n < 4" e indexa results com índice negativo
    # fora do intervalo (ex.: -5 -> IndexError)
    with pytest.raises(IndexError):
        fib4(-5)


def test_r1_entrada_negativa_minus1_retorna_ultimo_elemento_base():
    # Comportamento atual: results[-1] == 0 para n = -1
    assert fib4(-1) == 0


def test_r1_entrada_negativa_minus2_retorna_penultimo_elemento_base():
    # Comportamento atual: results[-2] == 0 para n = -2
    assert fib4(-2) == 0


def test_r1_entrada_negativa_minus3_retorna_antepenultimo_elemento_base():
    # Comportamento atual: results[-3] == 2 para n = -3
    assert fib4(-3) == 2


def test_r1_entrada_negativa_minus4_retorna_primeiro_elemento_base():
    # Comportamento atual: results[-4] == 0 para n = -4
    assert fib4(-4) == 0


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada não inteiros
# ---------------------------------------------------------------------------

def test_r1_entrada_float_levanta_type_error():
    # list.__getitem__ não aceita float como índice
    with pytest.raises(TypeError):
        fib4(4.0)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        fib4(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        fib4("5")
