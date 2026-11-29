import pytest
from alvo import generate_integers


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_ordem_crescente():
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_ordem_invertida_mesmo_resultado():
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_intervalo_sem_pares_entre_10_e_14():
    assert generate_integers(10, 14) == []


# ---------------------------------------------------------------------------
# R1 — Ramo lower = max(2, min(a, b)): caminho em que min(a, b) < 2
# ---------------------------------------------------------------------------

def test_r1_lower_clampado_para_2_quando_a_menor_que_2():
    # min(a, b) = 0 -> lower = max(2, 0) = 2
    assert generate_integers(0, 4) == [2, 4]


def test_r1_lower_clampado_para_2_com_negativos():
    assert generate_integers(-5, 4) == [2, 4]


def test_r1_lower_igual_a_2_nao_e_alterado():
    # min(a, b) = 2 -> lower = 2 (limite exato)
    assert generate_integers(2, 4) == [2, 4]


def test_r1_lower_acima_de_2_usa_min_dos_argumentos():
    # min(a, b) = 3 -> lower = 3, pares a partir de 4
    assert generate_integers(3, 8) == [4, 6, 8]


def test_r1_lower_com_argumentos_invertidos_acima_de_2():
    assert generate_integers(8, 3) == [4, 6, 8]


# ---------------------------------------------------------------------------
# R1 — Ramo upper = min(8, max(a, b)): caminho em que max(a, b) > 8
# ---------------------------------------------------------------------------

def test_r1_upper_clampado_para_8_quando_maior_que_8():
    # max(a, b) = 10 -> upper = min(8, 10) = 8
    assert generate_integers(2, 10) == [2, 4, 6, 8]


def test_r1_upper_clampado_para_8_com_argumentos_invertidos():
    assert generate_integers(10, 2) == [2, 4, 6, 8]


def test_r1_upper_igual_a_8_nao_e_alterado():
    # max(a, b) = 8 -> upper = 8 (limite exato)
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_upper_abaixo_de_8_usa_max_dos_argumentos():
    # max(a, b) = 7 -> upper = 7, pares até 6
    assert generate_integers(2, 7) == [2, 4, 6]


def test_r1_upper_com_argumentos_invertidos_abaixo_de_8():
    assert generate_integers(7, 2) == [2, 4, 6]


# ---------------------------------------------------------------------------
# R1 — Laço e filtro de paridade (i % 2 == 0)
# ---------------------------------------------------------------------------

def test_r1_filtro_paridade_seleciona_somente_pares():
    assert generate_integers(3, 7) == [4, 6]


def test_r1_filtro_paridade_inclui_extremos_pares():
    assert generate_integers(4, 6) == [4, 6]


def test_r1_filtro_paridade_extremo_impar_inferior_excluido():
    assert generate_integers(5, 8) == [6, 8]


def test_r1_filtro_paridade_extremo_impar_superior_excluido():
    assert generate_integers(2, 5) == [2, 4]


def test_r1_intervalo_de_um_unico_elemento_par():
    assert generate_integers(4, 4) == [4]


def test_r1_intervalo_de_um_unico_elemento_impar():
    # lower = upper = 5 -> range vazio para pares
    assert generate_integers(5, 5) == []


def test_r1_intervalo_vazio_quando_lower_maior_que_upper():
    # a, b >= 9 -> lower = 2, upper = 8 ... usar caso de intervalo vazio real:
    # a = b = 1 -> lower = 2, upper = 1 -> range(2, 2) vazio
    assert generate_integers(1, 1) == []


# ---------------------------------------------------------------------------
# R1 — Casos de contorno combinados e simetria
# ---------------------------------------------------------------------------

def test_r1_intervalo_completo_de_2_a_8():
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_intervalo_amplo_clampado_nos_dois_lados():
    # lower = 2, upper = 8, independentemente de a e b estarem fora do intervalo
    assert generate_integers(-100, 100) == [2, 4, 6, 8]


def test_r1_intervalo_fora_do_alcance_superior_retorna_vazio():
    # lower = max(2, 9) = 9, upper = min(8, 14) = 8 -> range vazio
    assert generate_integers(9, 14) == []


def test_r1_simetria_entre_ordem_dos_argumentos():
    assert generate_integers(3, 7) == generate_integers(7, 3)
    assert generate_integers(1, 9) == generate_integers(9, 1)


def test_r1_argumentos_iguais_par_no_limite():
    assert generate_integers(8, 8) == [8]


def test_r1_argumentos_iguais_impar():
    assert generate_integers(7, 7) == []


def test_r1_retorno_e_lista():
    assert isinstance(generate_integers(2, 8), list)


def test_r1_retorno_vazio_e_lista():
    assert generate_integers(10, 14) == []
    assert isinstance(generate_integers(10, 14), list)


# ---------------------------------------------------------------------------
# R1 — Entradas não inteiras (comportamento atual: propaga TypeError de range)
# ---------------------------------------------------------------------------



def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers("2", 8)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers(None, 8)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import generate_integers


# R1 — Sensibilidade ao uso de min(a, b) no cálculo de lower e de max(a, b) em upper
# Casos em que trocar min/max na linha de lower ou upper altera o resultado.

def test_r1_lower_usa_min_nao_max_com_a_maior_que_b_acima_de_2():
    # min(a, b) = 4 -> lower = 4 (versão correta). Se lower usasse max(a, b)=10,
    # a lista seria vazia ou diferente.
    assert generate_integers(10, 4) == [4, 6, 8]


def test_r1_lower_usa_min_com_a_menor_que_b_acima_de_2():
    assert generate_integers(4, 10) == [4, 6, 8]


def test_r1_upper_usa_max_com_a_menor_que_b_acima_de_8():
    # max(a, b) = 12 -> upper = min(8, 12) = 8. Se upper usasse min(a, b)=3,
    # o resultado seria [4, 6]? Não: min(8, 3)=3 -> [2]. Diferença observável.
    assert generate_integers(3, 12) == [4, 6, 8]


def test_r1_upper_usa_max_com_a_maior_que_b_acima_de_8():
    assert generate_integers(12, 3) == [4, 6, 8]


def test_r1_ambos_fora_do_intervalo_superior_retorna_vazio():
    # min(a,b)=9, max(a,b)=12 -> lower=9, upper=8 -> vazio.
    # Mutação que troque a ordem de min/max poderia gerar lista não vazia.
    assert generate_integers(9, 12) == []


def test_r1_ambos_abaixo_do_intervalo_inferior_retorna_lista_completa():
    # min(a,b)=-3, max(a,b)=1 -> lower=2, upper=1 -> vazio (intervalo invertido).
    assert generate_integers(-3, 1) == []


def test_r1_lower_clampado_e_upper_clampado_simultaneamente():
    # min=-5 -> lower=2; max=20 -> upper=8.
    assert generate_integers(-5, 20) == [2, 4, 6, 8]


def test_r1_lower_clampado_upper_nao_clampado():
    # min=0 -> lower=2; max=5 -> upper=5 -> [2, 4]
    assert generate_integers(0, 5) == [2, 4]


def test_r1_lower_nao_clampado_upper_clampado():
    # min=5 -> lower=5; max=20 -> upper=8 -> [6, 8]
    assert generate_integers(5, 20) == [6, 8]


def test_r1_limite_superior_8_inclusivo_quando_max_maior():
    assert generate_integers(8, 100) == [8]


def test_r1_limite_inferior_2_inclusivo_quando_min_menor():
    assert generate_integers(-100, 2) == [2]


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import generate_integers


# R1 — Sensibilidade direta ao limite superior upper = min(8, max(a, b))

def test_r1_upper_efetivo_8_quando_max_excede_8_lista_inclui_8():
    # upper deve ser 8: 8 é par e deve aparecer no resultado
    assert 8 in generate_integers(1, 15)


def test_r1_upper_efetivo_8_quando_max_excede_8_nao_inclui_10():
    # se upper não fosse limitado a 8, 10 apareceria
    assert 10 not in generate_integers(1, 15)


def test_r1_upper_efetivo_8_quando_max_excede_8_exato_9():
    assert generate_integers(2, 9) == [2, 4, 6, 8]


def test_r1_upper_efetivo_max_quando_max_menor_que_8_exato_6():
    # upper = max(a, b) = 6 -> pares até 6
    assert generate_integers(2, 6) == [2, 4, 6]


def test_r1_upper_efetivo_max_quando_max_menor_que_8_exato_5():
    assert generate_integers(2, 5) == [2, 4]


def test_r1_upper_efetivo_max_com_argumentos_invertidos_menor_que_8():
    assert generate_integers(6, 2) == [2, 4, 6]


def test_r1_upper_limita_resultado_quando_lower_clampado_em_2():
    # lower = 2 (clamp), upper = 7 -> [2, 4, 6]
    assert generate_integers(-10, 7) == [2, 4, 6]


def test_r1_upper_8_com_lower_clampado_retorna_todos_pares_do_intervalo():
    assert generate_integers(-10, 50) == [2, 4, 6, 8]


def test_r1_upper_e_lower_ambos_definidos_pelos_argumentos_no_meio():
    # lower = 3, upper = 7 -> [4, 6]
    assert generate_integers(3, 7) == [4, 6]


def test_r1_upper_8_nao_produz_numero_acima_de_8():
    resultado = generate_integers(2, 100)
    assert max(resultado) == 8
