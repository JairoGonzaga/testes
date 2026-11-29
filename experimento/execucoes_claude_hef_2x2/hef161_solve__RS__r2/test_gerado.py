import pytest
from alvo import solve


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_somente_digitos_inverte_string():
    assert solve("1234") == "4321"


def test_r1_exemplo_somente_letras_inverte_caixa():
    assert solve("ab") == "AB"


def test_r1_exemplo_misto_inverte_apenas_letras():
    assert solve("#a@C") == "#A@c"


# ---------------------------------------------------------------------------
# R1 - Caminho com letras (flg = 1): inverte caixa das letras, mantém o resto
# ---------------------------------------------------------------------------

def test_r1_letra_minuscula_vira_maiuscula():
    assert solve("a") == "A"


def test_r1_letra_maiuscula_vira_minuscula():
    assert solve("A") == "a"


def test_r1_palavra_toda_minuscula_vira_maiuscula():
    assert solve("hello") == "HELLO"


def test_r1_palavra_toda_maiuscula_vira_minuscula():
    assert solve("WORLD") == "world"


def test_r1_mistura_de_caixas_e_invertida_letra_a_letra():
    assert solve("HeLLo WoRLD") == "hEllO wOrld"


def test_r1_nao_inverte_a_ordem_quando_ha_letras():
    # Mesmo com letras, a ordem dos caracteres deve permanecer
    assert solve("abc") == "ABC"
    assert solve("ab1cd") == "AB1CD"


def test_r1_caracteres_nao_alfabeticos_sao_preservados_na_posicao():
    assert solve("a1b2c3") == "A1B2C3"


def test_r1_espacos_sao_preservados():
    assert solve("a b c") == "A B C"


def test_r1_pontuacao_e_preservada():
    assert solve("!a?b.") == "!A?B."


def test_r1_letra_unica_cercada_de_simbolos():
    assert solve("#a#") == "#A#"


def test_r1_string_com_letra_no_inicio_e_no_fim():
    assert solve("a123z") == "A123Z"


# ---------------------------------------------------------------------------
# R2 - Caminho sem letras (flg = 0): inverte a string inteira
# ---------------------------------------------------------------------------

def test_r2_somente_digitos_e_invertido():
    assert solve("12345") == "54321"


def test_r2_somente_simbolos_e_invertido():
    assert solve("#@!") == "!@#"


def test_r2_somente_espacos_e_invertido():
    assert solve("   ") == "   "


def test_r2_espacos_intercalados_sao_invertidos():
    assert solve("a b") == "A B"
    assert solve("1 2 3") == "3 2 1"


def test_r2_sem_letras_com_mistura_de_simbolos_e_digitos():
    assert solve("1#2$3%") == "%3$2#1"


def test_r2_sem_letras_nao_altera_caracteres_apenas_ordem():
    assert solve("9-8") == "8-9"


# ---------------------------------------------------------------------------
# R2 - Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_vazia():
    assert solve("") == ""


def test_r2_um_unico_digito_retorna_igual():
    assert solve("7") == "7"


def test_r2_um_unico_simbolo_retorna_igual():
    assert solve("#") == "#"


def test_r2_um_unico_espaco_retorna_igual():
    assert solve(" ") == " "


def test_r1_um_unico_caractere_letra_limite_inferior_do_caminho_com_letras():
    # Limite: menor entrada que ativa flg = 1
    assert solve("x") == "X"


# ---------------------------------------------------------------------------
# Limites da comparação i.isalpha() - caracteres próximos a letras
# ---------------------------------------------------------------------------

def test_r1_digito_nao_e_tratado_como_letra():
    # '0' e '9' estão logo ao lado do intervalo de letras
    assert solve("0") == "0"
    assert solve("9") == "9"


def test_r2_digitos_nos_limites_ascii_sem_letras():
    assert solve("09") == "90"


def test_r1_letra_acentuada_e_considerada_letra():
    # isalpha() aceita letras Unicode; o código atual as inverte pela caixa
    assert solve("é") == "É"
    assert solve("É") == "é"


def test_r1_letra_acentuada_misturada_com_digitos():
    assert solve("1é2") == "1É2"


def test_r2_caracteres_fora_do_alfabeto_sem_letras_sao_invertidos():
    # Símbolos de controle e pontuação não são letras
    assert solve("\t\n") == "\n\t"


# ---------------------------------------------------------------------------
# Entradas de tipo inválido - comportamento atual (não-string)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        solve(None)


def test_r1_entrada_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        solve(123)


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        solve(["a", "b"])
