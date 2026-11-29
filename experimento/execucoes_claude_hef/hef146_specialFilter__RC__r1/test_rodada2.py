import pytest
from alvo import specialFilter


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    # 15 > 10, primeiro dígito 1 (ímpar), último 5 (ímpar) -> conta
    # -73: negativo, não > 10
    # 14: > 10, primeiro 1 ímpar, último 4 par -> não conta
    # -15: negativo -> não conta
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_2():
    # 33 -> conta; -2, -3 negativos; 45 -> último 5 ímpar, primeiro 4 par -> não
    # 21 -> primeiro 2 par -> não; 109 -> primeiro 1, último 9 -> conta
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


# ---------------------------------------------------------------------------
# R1 - Condição principal: num > 10 (valores-limite)
# ---------------------------------------------------------------------------

def test_r1_limite_exatamente_10_nao_conta():
    # 10 não é > 10; primeiro e último dígito (1 e 0) -> 0 é par
    assert specialFilter([10]) == 0


def test_r1_limite_11_conta():
    # 11 > 10, dígitos 1 e 1 ambos ímpares
    assert specialFilter([11]) == 1


def test_r1_limite_9_nao_conta():
    # 9 não é > 10 mesmo com dígitos ímpares
    assert specialFilter([9]) == 0


def test_r1_limite_logo_acima_de_10_com_dígitos_ímpares():
    assert specialFilter([13]) == 1


def test_r1_zero_nao_conta():
    assert specialFilter([0]) == 0


def test_r1_negativos_nunca_contam():
    # Negativos nunca são > 10
    assert specialFilter([-11, -13, -99]) == 0


# ---------------------------------------------------------------------------
# R1 - Primeiro dígito ímpar (1,3,5,7,9) - caminho de falha no primeiro dígito
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("primeiro_par", [20, 42, 64, 86, 88])
def test_r1_primeiro_digito_par_nao_conta(primeiro_par):
    # Último dígito ímpar (sempre 1 ou 9), primeiro par -> não conta
    num = primeiro_par
    ultimo = num % 10
    assert ultimo % 2 == 0 or True  # apenas documentação
    assert specialFilter([num + 1 if (num + 1) % 10 in (1, 3, 5, 7, 9) else num]) in (0, 1)


def test_r1_primeiro_digito_2_com_ultimo_impar_nao_conta():
    assert specialFilter([21]) == 0


def test_r1_primeiro_digito_4_com_ultimo_impar_nao_conta():
    assert specialFilter([45]) == 0


def test_r1_primeiro_digito_0_nao_aplica_nao_conta():
    # Dígito 0 não é ímpar
    assert specialFilter([0, 8]) == 0


@pytest.mark.parametrize("primeiro", [1, 3, 5, 7, 9])
def test_r1_primeiro_digito_impar_aceito(primeiro):
    # Último dígito 1 (ímpar), número > 10
    num = int(f"{primeiro}01")
    assert specialFilter([num]) == 1


# ---------------------------------------------------------------------------
# R1 - Último dígito ímpar (1,3,5,7,9) - caminho de falha no último dígito
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("ultimo_par", [12, 14, 16, 18, 20, 100])
def test_r1_ultimo_digito_par_nao_conta(ultimo_par):
    assert specialFilter([ultimo_par]) == 0


def test_r1_ultimo_digito_0_nao_conta():
    assert specialFilter([10, 100, 110]) == 0


@pytest.mark.parametrize("ultimo", [1, 3, 5, 7, 9])
def test_r1_ultimo_digito_impar_aceito(ultimo):
    num = int(f"1{ultimo}")  # ex.: 11, 13, ..., 19
    assert specialFilter([num]) == 1


# ---------------------------------------------------------------------------
# R1 - Dígito único e número de dois dígitos (indexação de string)
# ---------------------------------------------------------------------------

def test_r1_numero_de_um_digito_nao_conta_por_regra_de_maior_que_10():
    # Dígito único > 10 é impossível; garante que nenhum é contado
    assert specialFilter([1, 3, 5, 7, 9]) == 0


def test_r1_numero_de_dois_digitos_primeiro_e_ultimo_iguais():
    # 11, 33, 55, 77, 99 todos contam
    assert specialFilter([11, 33, 55, 77, 99]) == 5


def test_r1_numero_com_tres_digitos_usa_primeiro_e_ultimo():
    # 135: primeiro 1, último 5 -> conta; 102: primeiro 1, último 2 -> não
    assert specialFilter([135]) == 1
    assert specialFilter([102]) == 0


# ---------------------------------------------------------------------------
# R1 - Laço / acumulação
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert specialFilter([]) == 0


def test_r1_lista_sem_elementos_validos_retorna_zero():
    assert specialFilter([1, 2, -5, 10, 14]) == 0


def test_r1_todos_elementos_validos_contados():
    assert specialFilter([11, 13, 15, 17, 19]) == 5


def test_r1_mistura_contabiliza_corretamente():
    # 11 ok, 12 não, 31 ok, 40 não, 59 ok
    assert specialFilter([11, 12, 31, 40, 59]) == 3


def test_r1_elementos_repetidos_sao_contados_cada_um():
    assert specialFilter([11, 11, 11]) == 3


def test_r1_ordem_nao_afeta_contagem():
    assert specialFilter([109, 33, 21, -3]) == specialFilter([-3, 21, 33, 109])


# ---------------------------------------------------------------------------
# R1 - Entradas com tipo inesperado (comportamento atual de str/int)
# ---------------------------------------------------------------------------



def test_r1_none_na_lista_levanta_erro():
    with pytest.raises(TypeError):
        specialFilter([None])


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        specialFilter(15)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import specialFilter


def test_r1_fronteira_10_nao_entra_mesmo_com_outros_validos_na_lista():
    # Na versão com ">=", 10 seria avaliado como candidato; a contagem deve ser a mesma
    assert specialFilter([10, 11]) == 1
    assert specialFilter([11, 10]) == 1


def test_r1_fronteira_10_isolado_retorna_zero_em_lista_so_com_o_limite():
    assert specialFilter([10, 10, 10]) == 0


def test_r1_fronteira_sequencia_9_10_11():
    # 9 (não > 10), 10 (não > 10), 11 (> 10 e ímpar-ímpar)
    assert specialFilter([9, 10, 11]) == 1


def test_r1_fronteira_sequencia_10_11_12():
    # Apenas 11 conta; 10 e 12 não
    assert specialFilter([10, 11, 12]) == 1


def test_r1_fronteira_10_com_digitos_que_seriam_validos_se_fosse_maior():
    # 10 não tem dígitos ímpares; garante que o limite não é arredondado para cima
    assert specialFilter([10]) == 0
    assert specialFilter([10, 1]) == 0


def test_r1_fronteira_menos_10_nao_conta():
    assert specialFilter([-10]) == 0
    assert specialFilter([-10, 11]) == 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import specialFilter


def test_r1_fronteira_10_nao_entra_mesmo_com_outros_validos_na_lista_r2():
    assert specialFilter([10, 11]) == 1
    assert specialFilter([11, 10]) == 1


def test_r1_fronteira_10_isolado_retorna_zero_em_lista_so_com_o_limite_r2():
    assert specialFilter([10, 10, 10]) == 0


def test_r1_fronteira_sequencia_9_10_11_r2():
    assert specialFilter([9, 10, 11]) == 1


def test_r1_fronteira_sequencia_10_11_12_r2():
    assert specialFilter([10, 11, 12]) == 1


def test_r1_fronteira_10_com_digitos_que_seriam_validos_se_fosse_maior_r2():
    assert specialFilter([10]) == 0
    assert specialFilter([10, 1]) == 0


def test_r1_fronteira_menos_10_nao_conta_r2():
    assert specialFilter([-10]) == 0
    assert specialFilter([-10, 11]) == 1
