import pytest
from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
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
# R1 — Letra isolada como última "palavra" (caminho True)
# ---------------------------------------------------------------------------

def test_r1_letra_minuscula_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_letra_maiuscula_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_letra_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc x") is True


def test_r1_letra_maiuscula_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc Y") is True


# ---------------------------------------------------------------------------
# R1 — Última palavra com mais de um caractere (caminho False por len != 1)
# ---------------------------------------------------------------------------

def test_r1_ultima_palavra_com_duas_letras_retorna_false():
    assert check_if_last_char_is_a_letter("ab") is False


def test_r1_ultima_palavra_longa_retorna_false():
    assert check_if_last_char_is_a_letter("hello world") is False


def test_r1_palavra_unica_longa_retorna_false():
    assert check_if_last_char_is_a_letter("apple") is False


def test_r1_ultima_palavra_com_letra_seguida_de_digito_retorna_false():
    # ultima palavra "a1" tem len 2
    assert check_if_last_char_is_a_letter("x a1") is False


# ---------------------------------------------------------------------------
# R1 — Caractere único que não é letra (caminho False por ord fora do intervalo)
# ---------------------------------------------------------------------------

def test_r1_digito_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("1") is False


def test_r1_digito_isolado_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc 9") is False


def test_r1_simbolo_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("!") is False


def test_r1_simbolo_isolado_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc ?") is False


def test_r1_espaco_isolado_retorna_false():
    # split(' ') em " " gera ['', ''], último é '' (len 0)
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_caractere_nao_ascii_isolado_retorna_false():
    # 'é' tem ord > 122
    assert check_if_last_char_is_a_letter("é") is False


def test_r1_caractere_nao_ascii_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc ç") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite do intervalo ord(check.lower()) entre 97 ('a') e 122 ('z')
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_a_minusculo_retorna_true():
    # ord('a') == 97 (limite inferior incluído)
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_limite_superior_z_minusculo_retorna_true():
    # ord('z') == 122 (limite superior incluído)
    assert check_if_last_char_is_a_letter("z") is True


def test_r1_limite_inferior_menos_um_backtick_retorna_false():
    # ord('`') == 96 (imediatamente abaixo de 'a')
    assert check_if_last_char_is_a_letter("`") is False


def test_r1_limite_superior_mais_um_chave_retorna_false():
    # ord('{') == 123 (imediatamente acima de 'z')
    assert check_if_last_char_is_a_letter("{") is False


def test_r1_limite_inferior_A_maiusculo_retorna_true():
    # 'A'.lower() == 'a' -> ord 97
    assert check_if_last_char_is_a_letter("A") is True


def test_r1_limite_superior_Z_maiusculo_retorna_true():
    # 'Z'.lower() == 'z' -> ord 122
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_arroba_maiuscula_fora_do_intervalo_retorna_false():
    # ord('@') == 64, abaixo de 'A'; lower() não altera
    assert check_if_last_char_is_a_letter("@") is False


def test_r1_colchete_fora_do_intervalo_retorna_false():
    # ord('[') == 91, entre 'Z' e 'a'
    assert check_if_last_char_is_a_letter("[") is False


# ---------------------------------------------------------------------------
# R1 — Espaços finais e múltiplos espaços (split(' ') preserva vazios)
# ---------------------------------------------------------------------------

def test_r1_espaco_final_apos_letra_retorna_false():
    assert check_if_last_char_is_a_letter("a ") is False


def test_r1_multiplos_espacos_finais_retorna_false():
    assert check_if_last_char_is_a_letter("a  ") is False


def test_r1_multiplos_espacos_entre_palavras_com_letra_final_retorna_true():
    assert check_if_last_char_is_a_letter("abc  d") is True


def test_r1_letra_precedida_de_espaco_multiplo_retorna_true():
    assert check_if_last_char_is_a_letter("x   q") is True


# ---------------------------------------------------------------------------
# R1 — Tabulação e quebra de linha não são separadores (split(' ') só usa espaço)
# ---------------------------------------------------------------------------

def test_r1_tabulacao_nao_separa_palavras_retorna_false():
    # "a\tb" é uma única "palavra" de len 3
    assert check_if_last_char_is_a_letter("a\tb") is False


def test_r1_quebra_de_linha_nao_separa_palavras_retorna_false():
    assert check_if_last_char_is_a_letter("a\nb") is False


def test_r1_letra_apos_tabulacao_sem_espaco_retorna_false():
    # "abc\tz" -> split(' ') gera ['abc\tz'], len 5
    assert check_if_last_char_is_a_letter("abc\tz") is False


# ---------------------------------------------------------------------------
# R1 — Comportamento com letra isolada em posições variadas
# ---------------------------------------------------------------------------

def test_r1_letra_isolada_no_meio_nao_afeta_resultado_retorna_false():
    # última palavra é "pie", len 3
    assert check_if_last_char_is_a_letter("a b pie") is False


def test_r1_letra_isolada_no_meio_com_ultima_letra_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("a b c") is True


def test_r1_string_com_apenas_espacos_retorna_false():
    assert check_if_last_char_is_a_letter("   ") is False


def test_r1_retorno_e_booleano_estrito_true():
    result = check_if_last_char_is_a_letter("q")
    assert result is True and isinstance(result, bool)


def test_r1_retorno_e_booleano_estrito_false():
    result = check_if_last_char_is_a_letter("qq")
    assert result is False and isinstance(result, bool)
