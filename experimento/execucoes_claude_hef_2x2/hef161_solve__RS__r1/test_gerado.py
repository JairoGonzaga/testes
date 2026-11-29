import pytest
from alvo import solve


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_somente_digitos_inverte_string():
    assert solve("1234") == "4321"


def test_r1_exemplo_somente_letras_troca_caixa():
    assert solve("ab") == "AB"


def test_r1_exemplo_misto_preserva_nao_letras():
    assert solve("#a@C") == "#A@c"


# ---------------------------------------------------------------------------
# R1 - Caminho com letras (flg = 1): inverte caixa de cada letra
# ---------------------------------------------------------------------------

def test_r1_minuscula_vira_maiuscula():
    assert solve("a") == "A"


def test_r1_maiuscula_vira_minuscula():
    assert solve("A") == "a"


def test_r1_palavra_mista_inverte_todas_as_letras():
    assert solve("Hello") == "hELLO"


def test_r1_letras_com_naos_letras_entre_elas():
    assert solve("a1b2C3") == "A1B2c3"


def test_r1_letra_no_inicio_e_no_fim():
    assert solve("aXYz") == "AxyZ"


def test_r1_nao_letras_permanecem_iguais_com_letra_no_meio():
    assert solve("12a34") == "12A34"


def test_r1_string_com_espacos_e_pontuacao_e_letras():
    assert solve("ab cd!") == "AB CD!"


def test_r1_letras_acentuadas_sao_trocadas_de_caixa():
    assert solve("é") == "É"
    assert solve("É") == "é"


def test_r1_letra_unicode_de_outro_alfabeto_e_trocada():
    assert solve("ß") == "SS"


# ---------------------------------------------------------------------------
# R2 - Sem letras (flg = 0): inverte a string inteira
# ---------------------------------------------------------------------------

def test_r2_string_somente_digitos_e_invertida():
    assert solve("12345") == "54321"


def test_r2_string_somente_simbolos_e_invertida():
    assert solve("#@!") == "!@#"


def test_r2_string_com_espacos_sem_letras_e_invertida():
    assert solve("1 2 3") == "3 2 1"


def test_r2_um_unico_caractere_nao_letra_permanece():
    assert solve("7") == "7"


def test_r2_string_sem_letras_com_um_caractere_simbolo():
    assert solve("#") == "#"


# ---------------------------------------------------------------------------
# R2 - Limites: string vazia
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_vazia():
    assert solve("") == ""


# ---------------------------------------------------------------------------
# Limites do laço e de índice: um caractere (letra e não letra)
# ---------------------------------------------------------------------------

def test_limite_um_caractere_letra_minuscula():
    assert solve("z") == "Z"


def test_limite_um_caractere_letra_maiuscula():
    assert solve("Z") == "z"


def test_limite_um_caractere_espaco():
    assert solve(" ") == " "


def test_limite_duas_letras_iguais_caixas_diferentes():
    assert solve("aA") == "Aa"


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos não string
# ---------------------------------------------------------------------------

def test_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        solve(None)


def test_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        solve(123)


def test_entrada_lista_de_caracteres_levanta_type_error():
    with pytest.raises(TypeError):
        solve(["a", "b"])
