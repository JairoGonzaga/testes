import pytest
from alvo import special_factorial


# ---------------------------------------------------------------------------
# R1 — Fórmula: brazilian_factorial(n) = n! * (n-1)! * ... * 1!
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_n4_retorna_288():
    # Exemplo literal da docstring: special_factorial(4) == 288
    assert special_factorial(4) == 288


def test_r1_n1_retorna_1():
    # Único termo: 1! = 1
    assert special_factorial(1) == 1


def test_r1_n2_retorna_2():
    # 2! * 1! = 2 * 1 = 2
    assert special_factorial(2) == 2


def test_r1_n3_retorna_12():
    # 3! * 2! * 1! = 6 * 2 * 1 = 12
    assert special_factorial(3) == 12


def test_r1_n5_retorna_34560():
    # 5! * 4! * 3! * 2! * 1! = 120 * 24 * 6 * 2 * 1 = 34560
    assert special_factorial(5) == 34560


def test_r1_n6_retorna_24883200():
    # 6! * 5! * 4! * 3! * 2! * 1! = 720 * 120 * 24 * 6 * 2 * 1 = 24883200
    assert special_factorial(6) == 24883200


def test_r1_n10_valor_grande_fixado():
    # Fixa o valor atual para n maior, garantindo que o laço de multiplicação
    # acumulada continua produzindo o mesmo resultado.
    esperado = 1
    fat = 1
    for i in range(1, 11):
        fat *= i
        esperado *= fat
    assert special_factorial(10) == esperado
    assert special_factorial(10) == 215288945418093940000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000


def test_r1_resultado_e_inteiro():
    assert isinstance(special_factorial(5), int)


# ---------------------------------------------------------------------------
# R2 — Caminho do laço: n >= 1 (range(1, n+1) executa ao menos uma vez)
# ---------------------------------------------------------------------------

def test_r2_limite_inferior_n1_executa_uma_iteracao():
    # n=1 é o menor valor com iteração: range(1, 2) produz apenas i=1
    assert special_factorial(1) == 1


def test_r2_limite_n2_duas_iteracoes():
    # Dois passos do laço: i=1 e i=2
    assert special_factorial(2) == 2


def test_r2_crescimento_monotonico_entre_iteracoes_consecutivas():
    # Cada incremento de n acrescenta um novo termo fatorial ao produto
    for n in range(1, 8):
        assert special_factorial(n + 1) > special_factorial(n)


# ---------------------------------------------------------------------------
# R2 — Caminho do laço: n = 0 (range(1, 1) é vazio, laço não executa)
# ---------------------------------------------------------------------------

def test_r2_n0_laco_nao_executa_retorna_1():
    # Com n=0 o range é vazio; o valor inicial special_fact=1 é devolvido
    assert special_factorial(0) == 1


def test_r2_n0_e_limite_inferior_do_laco_vazio():
    # Fronteira: n=0 (vazio) versus n=1 (uma iteração)
    assert special_factorial(0) == 1
    assert special_factorial(1) == 1
    assert special_factorial(0) == special_factorial(1)


# ---------------------------------------------------------------------------
# R2 — Entradas negativas: range(1, n+1) é vazio para n < 0, retorna 1
# ---------------------------------------------------------------------------

def test_r2_n_negativo_menos1_retorna_1():
    assert special_factorial(-1) == 1


def test_r2_n_negativo_menos5_retorna_1():
    assert special_factorial(-5) == 1


def test_r2_n_negativo_grande_retorna_1():
    assert special_factorial(-100) == 1


# ---------------------------------------------------------------------------
# R2 — Acumuladores: fact_i e special_fact são inicializados em 1
# ---------------------------------------------------------------------------

def test_r2_acumulador_inicial_nao_afeta_n1():
    # Se fact_i ou special_fact fossem inicializados diferente de 1, n=1 quebraria
    assert special_factorial(1) == 1


def test_r2_produto_acumulado_igual_ao_produto_manual_n4():
    # Verifica a estrutura interna: 1! * 2! * 3! * 4! = 1 * 2 * 6 * 24 = 288
    fat = 1
    produto = 1
    for i in range(1, 5):
        fat *= i
        produto *= fat
    assert special_factorial(4) == produto == 288


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada: o código não valida tipo, aplica range(1, n+1)
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_levanta_type_error():
    # range() não aceita float: o comportamento atual é levantar TypeError
    with pytest.raises(TypeError):
        special_factorial(4.0)


def test_r1_float_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        special_factorial(3.5)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        special_factorial(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        special_factorial("4")


def test_r1_bool_true_comporta_como_inteiro_1():
    # bool é subclasse de int em Python: True == 1, range(1, 2) funciona
    assert special_factorial(True) == 1


def test_r1_bool_false_comporta_como_inteiro_0():
    # False == 0: range(1, 1) é vazio, retorna 1
    assert special_factorial(False) == 1
