import pytest
from alvo import specialFilter


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_segundo():
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 2


# ---------------------------------------------------------------------------
# R1 - Condicao num > 10 (valores-limite de cada lado)
# ---------------------------------------------------------------------------

def test_r1_limite_igual_a_10_nao_conta():
    # 10 nao e > 10, mesmo que primeiro e ultimo digitos sejam impares
    assert specialFilter([10]) == 0


def test_r1_limite_11_conta():
    # 11: primeiro e ultimo digitos = 1 (impares) e 11 > 10
    assert specialFilter([11]) == 1


def test_r1_limite_9_nao_conta():
    # 9 e impar mas nao e > 10
    assert specialFilter([9]) == 0


def test_r1_limite_negativo_nao_conta():
    # Negativos nunca sao > 10
    assert specialFilter([-11]) == 0


def test_r1_zero_nao_conta():
    assert specialFilter([0]) == 0


# ---------------------------------------------------------------------------
# R1 - Primeiro digito impar (1,3,5,7,9) e ultimo digito impar
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("num", [13, 15, 17, 19])
def test_r1_primeiro_digito_1_a_9_impar_ultimo_impar_conta(num):
    # primeiro digito 1 (impar), ultimo impar
    assert specialFilter([num]) == 1


@pytest.mark.parametrize("num", [31, 51, 71, 91])
def test_r1_primeiro_digito_impar_varios_conta(num):
    assert specialFilter([num]) == 1


@pytest.mark.parametrize("num", [21, 41, 61, 81])
def test_r1_primeiro_digito_par_nao_conta(num):
    # primeiro digito par (2,4,6,8), ultimo impar
    assert specialFilter([num]) == 0


@pytest.mark.parametrize("num", [12, 14, 16, 18])
def test_r1_ultimo_digito_par_nao_conta(num):
    # primeiro digito 1 (impar), ultimo digito par
    assert specialFilter([num]) == 0


@pytest.mark.parametrize("num", [22, 44, 66, 88])
def test_r1_primeiro_e_ultimo_pares_nao_conta(num):
    assert specialFilter([num]) == 0


def test_r1_ultimo_digito_zero_nao_conta():
    # 20 > 10, primeiro digito 2 (par) -> nao conta; 30 tem primeiro 3 e ultimo 0 (par)
    assert specialFilter([30]) == 0


def test_r1_primeiro_impar_ultimo_zero_nao_conta():
    assert specialFilter([50]) == 0


# ---------------------------------------------------------------------------
# R1 - Numeros de um digito (primeiro == ultimo digito)
# ---------------------------------------------------------------------------

def test_r1_numero_de_um_digito_nunca_passa_pelo_filtro_maior_que_10():
    # Um digito nunca e > 10; cobre o caminho do if externo como falso
    for n in range(0, 10):
        assert specialFilter([n]) == 0


# ---------------------------------------------------------------------------
# R1 - Numeros com dois digitos (primeiro e ultimo distintos)
# ---------------------------------------------------------------------------

def test_r1_dois_digitos_ambos_impares_conta():
    assert specialFilter([35]) == 1


def test_r1_tres_digitos_primeiro_impar_ultimo_impar_conta():
    assert specialFilter([135]) == 1


def test_r1_tres_digitos_primeiro_par_nao_conta():
    assert specialFilter([235]) == 0


def test_r1_tres_digitos_ultimo_par_nao_conta():
    assert specialFilter([132]) == 0


# ---------------------------------------------------------------------------
# R1 - Numeros negativos (o sinal entra na string; comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_negativo_maior_que_10_em_valor_absoluto_nao_conta():
    # -73 nunca e > 10
    assert specialFilter([-73]) == 0


def test_r1_negativo_com_primeiro_caractere_menos_nao_conta():
    # int('-') levanta ValueError se o caminho for alcancado, mas a condicao
    # num > 10 barra negativos antes disso.
    assert specialFilter([-15]) == 0


# ---------------------------------------------------------------------------
# Lista vazia e contagem acumulada
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert specialFilter([]) == 0


def test_r1_lista_sem_elementos_validos_retorna_zero():
    assert specialFilter([1, 2, 3, 4, 5, 10]) == 0


def test_r1_contagem_acumula_multiplos_elementos_validos():
    # 11, 13, 35 -> todos > 10 e com primeiro e ultimo impares
    assert specialFilter([11, 13, 35]) == 3


def test_r1_mistura_validos_e_invalidos():
    # 11 valido, 10 nao (limite), 12 nao (ultimo par), 33 valido, -33 nao
    assert specialFilter([11, 10, 12, 33, -33]) == 2


def test_r1_nao_conta_elemento_duplicado_extra_alem_da_contagem():
    # Duplicatas contam separadamente
    assert specialFilter([11, 11, 11]) == 3


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada aceitos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_aceita_tupla_como_iteravel():
    assert specialFilter((11, 13, 14)) == 2


def test_r1_aceita_gerador_como_iteravel():
    assert specialFilter(x for x in [11, 13, 14]) == 2


def test_r1_float_maior_que_10_gera_erro_na_conversao_para_string():
    # 11.5 > 10 passa a condicao, mas str(11.5)[0]='1' e str(11.5)[-1]='5'
    # -> ambos impares, entao conta; fixa o comportamento atual
    assert specialFilter([11.5]) == 1


def test_r1_float_com_ultimo_digito_par_nao_conta():
    # str(11.2)[-1] = '2' (par)
    assert specialFilter([11.2]) == 0


def test_r1_none_na_lista_levanta_type_error():
    # None > 10 levanta TypeError em Python 3
    with pytest.raises(TypeError):
        specialFilter([None])


def test_r1_string_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        specialFilter(["11"])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        specialFilter(11)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import specialFilter


# ---------------------------------------------------------------------------
# Limite da condicao num > 10 (fixa o lado exato da comparacao)
# ---------------------------------------------------------------------------

def test_r1_limite_exato_10_isolado_em_lista_com_outros_validos():
    # 10 nao deve ser contado mesmo acompanhado de elementos validos
    assert specialFilter([11, 10, 13]) == 2


def test_r1_limite_10_com_digitos_impares_nao_conta_em_lote():
    # 10 possui primeiro digito 1 e ultimo 0 (par), entao nao conta por digito;
    # aqui isolamos o efeito do limite com um numero cujos digitos
    # seriam impares caso o limite fosse >=
    assert specialFilter([10, 10, 10]) == 0


def test_r1_limite_10_vs_11_diferenca_de_contagem():
    # Se o limite mudar para >=, 10 nao tem digitos impares nas pontas,
    # entao a contagem nao muda por digito; o teste fixa a diferenca
    # entre 10 e 11 na mesma lista.
    assert specialFilter([10, 11]) == 1


def test_r1_limite_nao_inclui_zero_nem_valores_menores_que_10_com_pontas_impares():
    # 1, 3, 5, 7, 9 sao impares nas pontas e menores que 10: nao contam
    assert specialFilter([1, 3, 5, 7, 9]) == 0


def test_r1_limite_nao_inclui_valores_menores_com_pontas_impares_mistos():
    assert specialFilter([1, 3, 5, 7, 9, 11, 13]) == 2


def test_r1_limite_nao_inclui_negativo_com_pontas_impares_em_modulo():
    # -11 tem pontas impares em modulo, mas nunca e > 10
    assert specialFilter([-11, -13, -15]) == 0


def test_r1_limite_mistura_negativos_e_zero_nao_conta():
    assert specialFilter([0, -1, -3, -5]) == 0


def test_r1_limite_exatamente_11_conta_mas_10_nao_na_mesma_lista():
    assert specialFilter([10, 11, 10, 11]) == 2


def test_r1_limite_12_nao_conta_por_ultimo_digito_par_enquanto_11_conta():
    assert specialFilter([11, 12]) == 1


def test_r1_limite_valores_entre_10_e_20_com_pontas_impares():
    # 11 (1..1), 13 (1..3), 15 (1..5), 17 (1..7), 19 (1..9) -> todos contam
    assert specialFilter([11, 13, 15, 17, 19]) == 5


def test_r1_limite_valores_entre_10_e_20_pontas_pares_nao_contam():
    # 12, 14, 16, 18 (ultimo digito par) e 10 (limite) nao contam
    assert specialFilter([10, 12, 14, 16, 18]) == 0


def test_r1_limite_numero_de_dois_digitos_igual_a_10_isolado():
    assert specialFilter([10]) == 0


def test_r1_limite_numero_11_isolado_conta():
    assert specialFilter([11]) == 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import specialFilter


def test_r1_limite_10_nao_altera_contagem_com_pontas_impares_vizinhas():
    # 10 nao tem ultimo digito impar; a contagem so depende de 11 e 9
    assert specialFilter([9, 10, 11]) == 1


def test_r1_limite_10_e_equivalente_a_zero_para_contagem():
    # Qualquer lista com 10 deve dar o mesmo resultado sem o 10
    assert specialFilter([10, 13, 35]) == specialFilter([13, 35]) == 2


def test_r1_limite_10_repetido_nao_contribui():
    assert specialFilter([10] * 50) == 0


def test_r1_limite_float_10_0_nao_conta():
    # str(10.0) = '10.0' -> primeiro '1', ultimo '0' (par)
    assert specialFilter([10.0]) == 0




def test_r1_limite_float_logo_acima_de_10_conta_com_pontas_impares():
    # str(10.1) = '10.1' -> primeiro '1', ultimo '1' (ambos impares), 10.1 > 10
    assert specialFilter([10.1]) == 1


def test_r1_limite_float_logo_acima_de_10_nao_conta_com_ultimo_par():
    # str(10.2) = '10.2' -> ultimo '2' (par)
    assert specialFilter([10.2]) == 0


def test_r1_limite_inteiro_11_fronteira_inferior_com_mutacao_de_limite():
    # Se o limite mudar para >= 11, 11 continua contando; se mudar para > 11,
    # 11 deixaria de contar. Fixa que 11 conta.
    assert specialFilter([11]) == 1


def test_r1_limite_inteiro_13_nao_muda_com_limite():
    assert specialFilter([13]) == 1
