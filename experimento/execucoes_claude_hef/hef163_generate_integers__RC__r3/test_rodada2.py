import pytest
from alvo import generate_integers


# R1 - Comportamento descrito na docstring

def test_r1_docstring_exemplo_ordem_crescente():
    # Exemplo 1 da docstring
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_docstring_exemplo_argumentos_invertidos():
    # Exemplo 2 da docstring: a e b invertidos produzem o mesmo resultado
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_docstring_exemplo_sem_pares_no_intervalo():
    # Exemplo 3 da docstring: intervalo fora de 2..8 sem digitos pares
    assert generate_integers(10, 14) == []


def test_r1_a_igual_b_par_no_intervalo():
    assert generate_integers(4, 4) == [4]


def test_r1_a_igual_b_impar_no_intervalo():
    assert generate_integers(5, 5) == []


def test_r1_a_igual_b_fora_da_faixa_inferior():
    assert generate_integers(1, 1) == []


def test_r1_a_igual_b_fora_da_faixa_superior():
    assert generate_integers(9, 9) == []


# Limite inferior: lower = max(2, min(a, b))

def test_r1_limite_inferior_min_abaixo_de_2_usa_2():
    # min(a,b)=0 -> lower=2; 0 nao e par no intervalo util, 2 entra
    assert generate_integers(0, 4) == [2, 4]


def test_r1_limite_inferior_negativo_usa_2():
    assert generate_integers(-5, 4) == [2, 4]


def test_r1_limite_inferior_exatamente_2():
    assert generate_integers(2, 2) == [2]


def test_r1_limite_inferior_1_usa_2():
    # min=1 < 2 -> lower=2, portanto 1 nao entra e 2 entra
    assert generate_integers(1, 3) == [2]


def test_r1_limite_inferior_3_nao_forca_2():
    # min=3 > 2 -> lower=3, 2 nao entra
    assert generate_integers(3, 8) == [4, 6, 8]


# Limite superior: upper = min(8, max(a, b))

def test_r1_limite_superior_max_acima_de_8_usa_8():
    # max=10 > 8 -> upper=8
    assert generate_integers(2, 10) == [2, 4, 6, 8]


def test_r1_limite_superior_exatamente_8():
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_limite_superior_7_nao_inclui_8():
    assert generate_integers(2, 7) == [2, 4, 6]


def test_r1_limite_superior_9_usa_8():
    assert generate_integers(7, 9) == [8]


# Laço e filtro de paridade: i % 2 == 0

def test_r1_filtro_paridade_intervalo_completo():
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_filtro_paridade_intervalo_so_impares():
    assert generate_integers(3, 7) == [4, 6]


def test_r1_filtro_intervalo_de_um_elemento_par():
    assert generate_integers(6, 6) == [6]


def test_r1_filtro_intervalo_de_um_elemento_impar():
    assert generate_integers(7, 7) == []


def test_r1_intervalo_vazio_quando_lower_maior_que_upper():
    # a e b abaixo de 2 e acima de 8 em lados opostos: lower=2, upper=min(8,max)
    # Ex.: a=9, b=10 -> lower=max(2,9)=9, upper=8 -> range vazio
    assert generate_integers(9, 10) == []


def test_r1_intervalo_vazio_entre_impares():
    assert generate_integers(5, 5) == []


# Ordem ascendente e simetria em relacao a a e b

def test_r1_simetria_a_b_trocados():
    assert generate_integers(3, 6) == generate_integers(6, 3)


def test_r1_resultado_em_ordem_ascendente():
    resultado = generate_integers(8, 2)
    assert resultado == sorted(resultado)


def test_r1_resultado_so_contem_digitos_pares():
    resultado = generate_integers(0, 20)
    assert all(d % 2 == 0 for d in resultado)
    assert all(2 <= d <= 8 for d in resultado)


# Tipo de retorno

def test_r1_retorno_e_lista():
    assert isinstance(generate_integers(2, 8), list)


def test_r1_retorno_vazio_e_lista():
    assert generate_integers(10, 14) == []
    assert isinstance(generate_integers(10, 14), list)


# Entradas nao inteiras: o codigo usa range(), que exige inteiros



def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers("2", 8)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers(None, 8)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import generate_integers


# R1 - Limites combinados: detecta trocas entre lower e upper

def test_r1_upper_limitado_por_8_com_a_maior_que_8():
    # max(a,b)=12 > 8 -> upper deve ser 8; a mutacao sem o min(8,...) incluiria 10 e 12
    assert generate_integers(10, 12) == []


def test_r1_upper_limitado_por_8_inclui_8_e_nao_passa_dele():
    # 8 entra; 10 e 12 nao devem aparecer mesmo com max(a,b)=12
    assert generate_integers(6, 12) == [6, 8]


def test_r1_lower_limitado_por_2_com_min_abaixo_de_2():
    # min(a,b)=-3 -> lower=2; 0 nao deve aparecer, 2 e 4 entram
    assert generate_integers(-3, 4) == [2, 4]


def test_r1_lower_limitado_por_2_e_upper_limitado_por_8_simultaneos():
    # min=-10 -> lower=2; max=20 -> upper=8
    assert generate_integers(-10, 20) == [2, 4, 6, 8]


def test_r1_intervalo_totalmente_acima_de_8_nao_vaza_para_faixa_util():
    # lower=max(2,min)=9, upper=min(8,max)=8 -> vazio
    assert generate_integers(9, 14) == []


def test_r1_intervalo_totalmente_abaixo_de_2_nao_vaza_para_faixa_util():
    # lower=2, upper=min(8,max)=min(8,1)=1 -> vazio
    assert generate_integers(-5, 1) == []


def test_r1_intervalo_que_cruza_a_faixa_inteira_com_extremos_fora():
    # min=0 -> lower=2; max=9 -> upper=8
    assert generate_integers(0, 9) == [2, 4, 6, 8]


def test_r1_a_maior_que_8_b_dentro_da_faixa():
    # max=10 -> upper=8; min=5 -> lower=5 -> [6, 8]
    assert generate_integers(10, 5) == [6, 8]


def test_r1_a_menor_que_2_b_dentro_da_faixa():
    # min=1 -> lower=2; max=6 -> upper=6 -> [2, 4, 6]
    assert generate_integers(1, 6) == [2, 4, 6]


def test_r1_ambos_fora_acima_da_faixa_nao_gera_resultado():
    assert generate_integers(20, 30) == []


def test_r1_ambos_fora_abaixo_da_faixa_nao_gera_resultado():
    assert generate_integers(-20, -10) == []


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import generate_integers


# R1 - Upper deve ser min(8, max(a,b)); cenarios que expõem a ausencia dessa linha

def test_r1_upper_recebe_8_quando_max_e_9_e_min_esta_na_faixa():
    # max=9 -> upper=8; min=3 -> lower=3 -> [4, 6, 8]
    assert generate_integers(3, 9) == [4, 6, 8]


def test_r1_upper_recebe_8_quando_max_e_11_e_min_esta_na_faixa():
    # max=11 -> upper=8; min=2 -> lower=2 -> [2, 4, 6, 8]
    assert generate_integers(2, 11) == [2, 4, 6, 8]


def test_r1_upper_nao_ultrapassa_8_com_max_muito_grande():
    # max=100 -> upper=8; 10..100 pares nao devem vazar
    assert generate_integers(4, 100) == [4, 6, 8]


def test_r1_upper_usa_max_quando_max_esta_na_faixa_de_2_a_8():
    # max=5 < 8 -> upper=5; ninguem acima de 5 deve entrar
    assert generate_integers(2, 5) == [2, 4]


def test_r1_upper_igual_a_max_quando_max_e_6():
    # max=6 -> upper=6; 8 nao deve entrar
    assert generate_integers(4, 6) == [4, 6]


def test_r1_upper_depende_de_max_nao_de_min_com_a_maior_que_b():
    # a=9 (max), b=4 (min): upper=8, lower=4 -> [4, 6, 8]
    assert generate_integers(9, 4) == [4, 6, 8]


def test_r1_upper_com_a_maior_fora_e_b_menor_dentro():
    # a=12 (max), b=7 (min): upper=8, lower=7 -> [8]
    assert generate_integers(12, 7) == [8]


def test_r1_upper_com_max_exatamente_9_e_min_abaixo_de_2():
    # max=9 -> upper=8; min=0 -> lower=2 -> [2, 4, 6, 8]
    assert generate_integers(0, 9) == [2, 4, 6, 8]
