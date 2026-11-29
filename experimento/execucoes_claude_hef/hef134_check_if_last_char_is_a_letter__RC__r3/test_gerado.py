import pytest
from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_apple_pie_retorna_false():
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: letra isolada como única palavra (len(check) == 1, letra válida)
# ---------------------------------------------------------------------------

def test_r1_unica_letra_minuscula_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_unica_letra_maiuscula_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_letra_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("x y") is True


# ---------------------------------------------------------------------------
# R1 - Limites inferior e superior da faixa ord(check.lower()) (97..122)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_a_minusculo_97_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True
    assert ord("a") == 97


def test_r1_limite_superior_z_minusculo_122_retorna_true():
    assert check_if_last_char_is_a_letter("z") is True
    assert ord("z") == 122


def test_r1_limite_abaixo_do_inicio_96_retorna_false():
    # '`' tem ord 96, imediatamente abaixo de 'a'
    assert ord("`") == 96
    assert check_if_last_char_is_a_letter("`") is False


def test_r1_limite_acima_do_fim_123_retorna_false():
    # '{' tem ord 123, imediatamente acima de 'z'
    assert ord("{") == 123
    assert check_if_last_char_is_a_letter("{") is False


def test_r1_limite_maiusculo_A_65_convertido_para_97_retorna_true():
    # 'A'.lower() == 'a' (97): a conversão para minúsculo entra na faixa
    assert ord("A") == 65
    assert check_if_last_char_is_a_letter("A") is True


def test_r1_limite_maiusculo_Z_90_convertido_para_122_retorna_true():
    # 'Z'.lower() == 'z' (122)
    assert ord("Z") == 90
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_limite_maiusculo_antes_de_A_64_retorna_false():
    # '@' tem ord 64, antes de 'A'
    assert ord("@") == 64
    assert check_if_last_char_is_a_letter("@") is False


def test_r1_limite_maiusculo_apos_Z_91_retorna_false():
    # '[' tem ord 91, após 'Z' (lower() não o converte para a faixa)
    assert ord("[") == 91
    assert check_if_last_char_is_a_letter("[") is False


# ---------------------------------------------------------------------------
# R1 - Caracteres não alfabéticos isolados (dígitos, pontuação, símbolos)
# ---------------------------------------------------------------------------

def test_r1_digito_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("1") is False


def test_r1_digito_zero_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("0") is False


def test_r1_ponto_isolado_retorna_false():
    assert check_if_last_char_is_a_letter(".") is False


def test_r1_virgula_isolada_retorna_false():
    assert check_if_last_char_is_a_letter(",") is False


def test_r1_exclamacao_isolada_retorna_false():
    assert check_if_last_char_is_a_letter("!") is False


def test_r1_espaco_unico_retorna_false():
    # split(' ') em " " gera ['', ''], último elemento é '' (len 0)
    assert check_if_last_char_is_a_letter(" ") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: último elemento com mais de um caractere (len(check) != 1)
# ---------------------------------------------------------------------------

def test_r1_ultima_palavra_com_duas_letras_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi") is False


def test_r1_palavra_longa_sem_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("apple") is False


def test_r1_palavra_com_uma_letra_seguida_de_digito_retorna_false():
    # último caractere é alfabético, mas faz parte de palavra maior
    assert check_if_last_char_is_a_letter("ab1") is False


# ---------------------------------------------------------------------------
# R1 - Múltiplos espaços e espaços finais/iniciais (comportamento do split)
# ---------------------------------------------------------------------------

def test_r1_multiplos_espacos_antes_da_letra_retorna_true():
    # split(' ') em "a   b" -> ['a', '', '', 'b'], último 'b'
    assert check_if_last_char_is_a_letter("a   b") is True


def test_r1_multiplos_espacos_no_final_retorna_false():
    # último elemento do split é '' (len 0)
    assert check_if_last_char_is_a_letter("a b  ") is False


def test_r1_espaco_inicial_seguido_de_letra_retorna_true():
    assert check_if_last_char_is_a_letter(" b") is True


def test_r1_tab_nao_e_separador_retorna_false():
    # split(' ') não separa por tabulação; "a\tb" é uma única "palavra"
    assert check_if_last_char_is_a_letter("a\tb") is False


def test_r1_quebra_de_linha_nao_e_separador_retorna_false():
    assert check_if_last_char_is_a_letter("a\nb") is False


# ---------------------------------------------------------------------------
# R1 - Caracteres não ASCII (ord fora da faixa 97..122 mesmo sendo letras)
# ---------------------------------------------------------------------------

def test_r1_letra_acentuada_isolada_retorna_false():
    # 'é' tem ord 233 (> 122)
    assert ord("é") > 122
    assert check_if_last_char_is_a_letter("é") is False


def test_r1_letra_acentuada_maiuscula_isolada_retorna_false():
    # 'É'.lower() == 'é' (233)
    assert check_if_last_char_is_a_letter("É") is False


def test_r1_letra_grega_isolada_retorna_false():
    # 'α' tem ord 945
    assert check_if_last_char_is_a_letter("α") is False


def test_r1_letra_acentuada_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc é") is False


# ---------------------------------------------------------------------------
# R1 - Comportamento com entradas de tipo inválido (fixa o comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(None)


def test_r1_entrada_inteira_levanta_attribute_error():
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(["a", "b"])


# ---------------------------------------------------------------------------
# R1 - Retorno sempre booleano (True/False estritos)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("entrada", ["a", "apple pi e", "apple pie", "", "1"])
def test_r1_retorno_e_sempre_bool(entrada):
    resultado = check_if_last_char_is_a_letter(entrada)
    assert isinstance(resultado, bool)
