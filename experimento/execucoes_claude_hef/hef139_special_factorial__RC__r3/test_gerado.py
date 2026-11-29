import pytest
from alvo import special_factorial


# ---------------------------------------------------------------------------
# R1 - Definição: brazilian_factorial(n) = n! * (n-1)! * ... * 1!
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_n4_retorna_288():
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
    assert special_factorial(6) == 24883200


def test_r1_n7_valor_grande_fixado():
    # Fixa o valor exato para detectar mudanças de implementação
    assert special_factorial(7) == 125411328000


def test_r1_resultado_e_inteiro():
    assert isinstance(special_factorial(4), int)


def test_r1_resultado_cresce_monotonicamente():
    valores = [special_factorial(n) for n in range(1, 8)]
    assert all(a < b for a, b in zip(valores, valores[1:]))


# ---------------------------------------------------------------------------
# Caminho do laço: for i in range(1, n+1) - valores-limite do intervalo
# ---------------------------------------------------------------------------

def test_r1_laco_n0_nao_executa_iteracoes_retorna_1():
    # range(1, 1) é vazio -> special_fact permanece 1
    assert special_factorial(0) == 1


def test_r1_laco_n_negativo_nao_executa_iteracoes_retorna_1():
    # range(1, n+1) é vazio para n < 0 -> retorno 1
    assert special_factorial(-1) == 1


def test_r1_laco_n_negativo_grande_retorna_1():
    assert special_factorial(-10) == 1


def test_r1_laco_limite_inferior_primeira_iteracao_n1():
    # Exatamente uma iteração (limite inferior do laço executado)
    assert special_factorial(1) == 1


def test_r1_laco_limite_superior_inclui_n():
    # Verifica que a última iteração (i == n) é incluída
    assert special_factorial(3) == 12  # depende de incluir i = 3
    assert special_factorial(4) == 288  # depende de incluir i = 4


# ---------------------------------------------------------------------------
# Entradas inválidas / não inteiras
# ---------------------------------------------------------------------------

def test_r1_entrada_float_inteiro_equivalente_funciona():
    # range() exige inteiros: float deve levantar TypeError
    with pytest.raises(TypeError):
        special_factorial(4.0)


def test_r1_entrada_float_fracionario_levanta_typeerror():
    with pytest.raises(TypeError):
        special_factorial(2.5)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        special_factorial("4")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        special_factorial(None)


def test_r1_entrada_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        special_factorial([4])


def test_r1_entrada_bool_true_comporta_como_1():
    # bool é subclasse de int: True == 1
    assert special_factorial(True) == 1


def test_r1_entrada_bool_false_comporta_como_0():
    assert special_factorial(False) == 1


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import special_factorial


def test_r1_inicializacao_fact_i_n1_exato():
    # Com fact_i inicial 2, n=1 daria 2 em vez de 1
    assert special_factorial(1) == 1


def test_r1_inicializacao_fact_i_n2_exato():
    # Com fact_i inicial 2, n=2 daria 8 em vez de 2
    assert special_factorial(2) == 2


def test_r1_inicializacao_fact_i_n3_exato():
    # Com fact_i inicial 2, n=3 daria 96 em vez de 12
    assert special_factorial(3) == 12


def test_r1_inicializacao_fact_i_n4_exato():
    # Com fact_i inicial 2, n=4 daria 4608 em vez de 288
    assert special_factorial(4) == 288


def test_r1_inicializacao_fact_i_nao_depende_de_potencia_de_2():
    # Razão entre resultados consecutivos deve ser o próximo fatorial, não 2*
    r2 = special_factorial(2)
    r3 = special_factorial(3)
    assert r3 // r2 == 6  # 12 / 2 = 6 = 3!


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import special_factorial


def test_r1_sequencia_exata_n1_a_n6_fixa_inicializacao():
    # Valores de referência calculados a partir de n!*(n-1)!*...*1!
    esperado = {1: 1, 2: 2, 3: 12, 4: 288, 5: 34560, 6: 24883200}
    for n, valor in esperado.items():
        assert special_factorial(n) == valor


def test_r1_primeiro_termo_nao_sofre_multiplicador_extra():
    # Se o acumulador de fatorial começasse em 2, special_factorial(1) seria 2
    assert special_factorial(1) == 1


def test_r1_razao_entre_resultados_consecutivos_e_fatorial_do_novo_n():
    # special(n) / special(n-1) == n!  (cada passo multiplica por n!)
    for n in range(2, 7):
        razao = special_factorial(n) // special_factorial(n - 1)
        fat = 1
        for k in range(2, n + 1):
            fat *= k
        assert razao == fat


def test_r1_acumulador_especial_inicia_em_um_para_n_um():
    # special(1) = 1! = 1; qualquer valor inicial diferente de 1 quebra isso
    assert special_factorial(1) == 1
    assert special_factorial(1) != 2
