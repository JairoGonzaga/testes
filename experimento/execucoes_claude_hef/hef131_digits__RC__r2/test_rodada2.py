import pytest
from alvo import digits


# ---------------------------------------------------------------------------
# R1 — Produto dos dígitos ímpares; 0 se todos forem pares.
# ---------------------------------------------------------------------------

# Exemplos da docstring


def test_r1_exemplo_docstring_um_digito_impar():
    assert digits(1) == 1


def test_r1_exemplo_docstring_somente_pares_retorna_zero():
    assert digits(4) == 0


def test_r1_exemplo_docstring_235_produto_dos_impares():
    assert digits(235) == 15


# Caminho: odd_count == 0 (todos os dígitos pares) -> return 0


@pytest.mark.parametrize("n", [0, 2, 4, 6, 8, 20, 246, 8888, 40602])
def test_r1_todos_digitos_pares_retorna_zero(n):
    assert digits(n) == 0


def test_r1_zero_isolado_retorna_zero():
    # 0 é par: nenhum dígito ímpar -> retorno 0
    assert digits(0) == 0


# Caminho: odd_count > 0 -> return product


@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 1),
        (3, 3),
        (5, 5),
        (7, 7),
        (9, 9),
    ],
)
def test_r1_um_unico_digito_impar_retorna_o_proprio_digito(n, esperado):
    assert digits(n) == esperado


# Limites do módulo: dígito 1 (menor ímpar) e 9 (maior ímpar),
# e pares adjacentes 0 e 2 / 8 e 0 para cada lado da comparação `% 2 == 1`.


@pytest.mark.parametrize("n, esperado", [(0, 0), (2, 0), (8, 0)])
def test_r1_limite_digito_par_vizinho_do_impar_menor(n, esperado):
    assert digits(n) == esperado


@pytest.mark.parametrize("n, esperado", [(1, 1), (9, 9)])
def test_r1_limite_digitos_impares_extremos(n, esperado):
    assert digits(n) == esperado


def test_r1_mistura_pares_e_impares_ignora_pares():
    # 2 e 4 são ignorados; 3 e 5 entram no produto
    assert digits(2435) == 15


def test_r1_exemplo_multiplas_ocorrencias_do_mesmo_impar():
    # 1 * 1 * 1 = 1
    assert digits(111) == 1


def test_r1_produto_de_impares_repetidos():
    # 3 * 3 * 3 = 27
    assert digits(333) == 27


def test_r1_impares_com_zero_intercalado():
    # 0 é par e não contribui: 5 * 7 = 35
    assert digits(5027) == 35


def test_r1_primeiro_e_ultimo_digito_impares():
    # 1 * 3 * 5 * 7 * 9 = 945
    assert digits(13579) == 945


def test_r1_produto_com_resultado_maior_que_nove():
    # 9 * 9 = 81
    assert digits(99) == 81


def test_r1_numero_grande_com_impares_e_pares():
    # 2 * 3 * 4 * 5 * 6 * 7 -> ímpares 3, 5, 7 -> 105
    assert digits(234567) == 105


def test_r1_numero_grande_somente_pares_retorna_zero():
    assert digits(2468024680) == 0


# Entrada inválida: a implementação converte str(n) e faz int(digit),
# portanto não-inteiros não são tratados pela regra de negócio.
# Fixamos o comportamento atual (exceção) para detectar mudanças.


def test_r1_entrada_negativa_levanta_value_error():
    # str(-5) == "-5"; int("-") levanta ValueError
    with pytest.raises(ValueError):
        digits(-5)


def test_r1_string_nao_numerica_levanta_value_error():
    with pytest.raises(ValueError):
        digits("abc")


def test_r1_float_levanta_value_error():
    # str(2.5) == "2.5"; int(".") levanta ValueError
    with pytest.raises(ValueError):
        digits(2.5)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import digits


def test_r1_valor_inicial_do_produto_e_neutro_para_um_unico_impar_5():
    # Com produto inicial 1, digits(5) == 5. Se o inicial fosse 2, daria 10.
    assert digits(5) == 5


def test_r1_valor_inicial_do_produto_e_neutro_para_um_unico_impar_7():
    # Com produto inicial 1, digits(7) == 7. Se o inicial fosse 2, daria 14.
    assert digits(7) == 7


def test_r1_valor_inicial_do_produto_e_neutro_para_um_unico_impar_3():
    # Com produto inicial 1, digits(3) == 3. Se o inicial fosse 2, daria 6.
    assert digits(3) == 3


def test_r1_valor_inicial_neutro_com_impar_intercalado_por_pares():
    # Produto inicial 1 e único ímpar 9 -> 9, independente de pares ao redor.
    assert digits(2918) == 9


def test_r1_acumulo_e_multiplicacao_dois_impares_distintos():
    # 3 * 5 = 15. Se o acúmulo fosse subtração (1 - 3 - 5 ou similar), o resultado diferiria.
    assert digits(35) == 15


def test_r1_acumulo_e_multiplicacao_dois_impares_com_ordem_invertida():
    # 5 * 3 = 15; garante multiplicação e não soma/subtração.
    assert digits(53) == 15


def test_r1_acumulo_e_multiplicacao_tres_impares():
    # 1 * 3 * 5 = 15. Subtração daria resultado diferente.
    assert digits(135) == 15


def test_r1_acumulo_e_multiplicacao_quatro_impares():
    # 3 * 5 * 7 * 9 = 945
    assert digits(3579) == 945


def test_r1_acumulo_multiplicacao_nao_subtracao_com_impares_iguais():
    # 7 * 7 = 49; subtração daria 0 ou 7 conforme a fórmula.
    assert digits(77) == 49


def test_r1_acumulo_multiplicacao_com_nove_e_tres():
    # 9 * 3 = 27
    assert digits(93) == 27


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import digits


def test_r1_inicial_produto_um_com_digito_impar_1_retorna_exatamente_1():
    # Produto inicial 2 daria 2 * 1 = 2.
    assert digits(1) == 1


def test_r1_inicial_produto_um_com_digito_impar_9_retorna_exatamente_9():
    # Produto inicial 2 daria 18.
    assert digits(9) == 9


def test_r1_inicial_produto_um_com_pares_e_impar_5_retorna_exatamente_5():
    # Produto inicial 2 daria 10.
    assert digits(4052) == 5




def test_r1_acumulo_multiplicacao_nao_soma_dois_impares():
    # 3 + 5 = 8; o esperado é 3 * 5 = 15.
    assert digits(35) == 15


def test_r1_acumulo_multiplicacao_nao_subtracao_dois_impares():
    # 9 - 3 = 6; o esperado é 9 * 3 = 27.
    assert digits(39) == 27


def test_r1_acumulo_multiplicacao_nao_subtracao_com_tres_impares():
    # 1 - 3 - 5 = -7 (ou similar); o esperado é 1 * 3 * 5 = 15.
    assert digits(135) == 15


def test_r1_acumulo_multiplicacao_nao_soma_com_tres_impares():
    # 1 + 3 + 5 = 9; o esperado é 15.
    assert digits(135) == 15


def test_r1_acumulo_multiplicacao_com_impares_repetidos_nao_soma():
    # 7 + 7 = 14; o esperado é 7 * 7 = 49.
    assert digits(77) == 49
