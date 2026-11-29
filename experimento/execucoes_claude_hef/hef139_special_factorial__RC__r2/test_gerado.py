import pytest
from alvo import special_factorial


# ---------------------------------------------------------------------------
# R1 — Fatorial brasileiro: special_factorial(n) = n! * (n-1)! * ... * 1!
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_n4_retorna_288():
    # Exemplo oficial da docstring: 4! * 3! * 2! * 1! = 24 * 6 * 2 * 1 = 288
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


def test_r1_n7_valor_grande_exato():
    # Verifica que inteiros grandes são exatos (sem overflow/float)
    esperado = 1
    fat = 1
    for i in range(1, 8):
        fat *= i
        esperado *= fat
    assert special_factorial(7) == esperado == 125411328000


def test_r1_resultado_e_inteiro():
    assert isinstance(special_factorial(4), int)


def test_r1_resultado_cresce_monotonicamente_para_n_maior():
    # Cada termo adicional é >= 1, então o resultado não decresce
    valores = [special_factorial(n) for n in range(1, 8)]
    assert all(a < b for a, b in zip(valores, valores[1:]))


# ---------------------------------------------------------------------------
# R1 — Caminho do laço: valores-limite do range (1..n)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_do_laco_n1_executa_uma_iteracao():
    # range(1, 2) executa exatamente uma vez
    assert special_factorial(1) == 1


def test_r1_limite_superior_do_laco_inclui_n():
    # Se o laço excluísse n, special_factorial(2) seria 1 em vez de 2
    assert special_factorial(2) == 2


# ---------------------------------------------------------------------------
# Entradas fora do domínio (n > 0): comportamento atual do código
# ---------------------------------------------------------------------------

def test_r1_n0_retorna_1_comportamento_atual():
    # range(1, 1) vazio -> retorna o valor inicial special_fact = 1
    assert special_factorial(0) == 1


def test_r1_n_negativo_retorna_1_comportamento_atual():
    # range(1, n+1) vazio para n negativo -> retorna 1
    assert special_factorial(-1) == 1
    assert special_factorial(-5) == 1


def test_r1_n_negativo_grande_retorna_1_comportamento_atual():
    assert special_factorial(-100) == 1


def test_r1_n_zero_e_negativo_nao_levantam_excecao():
    # Regressão: o código atual não valida a entrada e não lança erro
    special_factorial(0)
    special_factorial(-1)


def test_r1_entrada_float_inteiro_levanta_type_error():
    # range() não aceita float; o código atual falha com TypeError
    with pytest.raises(TypeError):
        special_factorial(4.0)


def test_r1_entrada_float_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        special_factorial(3.5)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        special_factorial(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        special_factorial("4")


def test_r1_entrada_bool_true_equivale_a_1():
    # bool é subclasse de int em Python: True -> n = 1 -> resultado 1
    assert special_factorial(True) == 1


def test_r1_entrada_bool_false_equivale_a_0():
    # False -> n = 0 -> range vazio -> resultado 1
    assert special_factorial(False) == 1


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import special_factorial


def test_r1_n0_retorna_exatamente_1_fator_inicial_do_acumulador():
    # Fixa o valor inicial do acumulador special_fact (1). Se ele mudar, n=0 falha.
    assert special_factorial(0) == 1


def test_r1_n_menos_1_retorna_exatamente_1_fator_inicial_do_acumulador():
    assert special_factorial(-1) == 1


def test_r1_n_menos_2_retorna_exatamente_1_fator_inicial_do_acumulador():
    assert special_factorial(-2) == 1


def test_r1_n_menos_10_retorna_exatamente_1_fator_inicial_do_acumulador():
    assert special_factorial(-10) == 1


def test_r1_valores_fora_do_dominio_inferior_sao_constantes_iguais_a_1():
    # Todos os valores não positivos devem retornar exatamente o mesmo valor base
    resultados = {special_factorial(n) for n in range(-5, 1)}
    assert resultados == {1}


def test_r1_n1_depende_do_acumulador_inicial_igual_a_1():
    # Para n=1: fact_i=1, special_fact = acumulador_inicial * 1 = 1.
    # Se o acumulador iniciasse em 2, o resultado seria 2.
    assert special_factorial(1) == 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import special_factorial


def test_r1_n2_valor_exato_fixa_acumuladores_iniciais():
    # 2! * 1! = 2. Se fact_i ou special_fact começarem em 2, o resultado muda.
    assert special_factorial(2) == 2


def test_r1_n3_valor_exato_fixa_acumuladores_iniciais():
    # 3! * 2! * 1! = 12
    assert special_factorial(3) == 12


def test_r1_n4_valor_exato_fixa_acumuladores_iniciais():
    # 4! * 3! * 2! * 1! = 288 (exemplo da docstring)
    assert special_factorial(4) == 288


def test_r1_n5_valor_exato_fixa_acumuladores_iniciais():
    # 5! * 4! * 3! * 2! * 1! = 34560
    assert special_factorial(5) == 34560


def test_r1_n6_valor_exato_fixa_acumuladores_iniciais():
    # 6! * 5! * 4! * 3! * 2! * 1! = 24883200
    assert special_factorial(6) == 24883200


def test_r1_n1_nao_depende_de_acumulador_inicial_diferente_de_1():
    # Para n=1: special_fact = inicial * (1!) = inicial. Deve ser exatamente 1.
    assert special_factorial(1) == 1


def test_r1_n0_e_n_menos_1_retornam_1_nao_2():
    # Caso que a mutação 1 -> 2 em special_fact alteraria para 2
    assert special_factorial(0) != 2
    assert special_factorial(-1) != 2
    assert special_factorial(0) == 1
    assert special_factorial(-1) == 1
