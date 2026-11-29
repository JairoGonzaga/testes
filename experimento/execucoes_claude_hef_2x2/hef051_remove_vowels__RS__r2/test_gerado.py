import pytest

from alvo import remove_vowels


# ---------------------------------------------------------------------------
# R1 — remove_vowels retorna a string sem vogais (a, e, i, o, u, em qualquer caixa)
# ---------------------------------------------------------------------------

# Exemplos literais da docstring


def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_quebra_de_linha_preservada_e_vogais_removidas():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_minusculas_de_palavra():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_apenas_vogais_minusculas_retorna_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_vogais_maiusculas_e_minusculas_removidas_consoante_maiuscula_mantida():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_string_sem_vogais_retorna_inalterada():
    assert remove_vowels('zbcd') == 'zbcd'


# Caminhos e valores-limite do código atual:
# "".join([s for s in text if s.lower() not in ["a","e","i","o","u"]])


def test_r1_cada_vogal_minuscula_individual_e_removida():
    for vogal in ['a', 'e', 'i', 'o', 'u']:
        assert remove_vowels(vogal) == ''


def test_r1_cada_vogal_maiuscula_individual_e_removida():
    for vogal in ['A', 'E', 'I', 'O', 'U']:
        assert remove_vowels(vogal) == ''


def test_r1_vogais_em_todas_as_posicoes_da_string_removidas():
    assert remove_vowels('aXeYiZoWu') == 'XYZW'


def test_r1_limite_logo_antes_de_a_nao_e_vogal_e_e_mantido():
    # '`' (0x60) é imediatamente anterior a 'a' (0x61)
    assert remove_vowels('`') == '`'


def test_r1_limite_logo_depois_de_a_nao_e_vogal_e_e_mantido():
    # 'b' é imediatamente posterior a 'a'
    assert remove_vowels('b') == 'b'


def test_r1_limite_logo_antes_de_u_t_e_mantido():
    assert remove_vowels('t') == 't'


def test_r1_limite_logo_depois_de_u_v_e_mantido():
    assert remove_vowels('v') == 'v'


def test_r1_limite_logo_antes_de_A_e_maiuscula_mantida():
    # '@' (0x40) é imediatamente anterior a 'A' (0x41), mas 'A' é vogal e removida;
    # '@' deve ser mantido
    assert remove_vowels('@') == '@'


def test_r1_limite_logo_depois_de_U_V_maiuscula_mantida():
    assert remove_vowels('V') == 'V'


def test_r1_digitos_e_pontuacao_mantidos():
    assert remove_vowels('0123456789!?.,;:') == '0123456789!?.,;:'


def test_r1_espacos_e_tabulacoes_mantidos():
    assert remove_vowels(' \t a \t') == ' \t \t'


def test_r1_quebras_de_linha_multiplas_preservadas():
    assert remove_vowels('a\nb\n\ne\n') == 'b\n\n\n'


def test_r1_caracteres_nao_ascii_mantidos():
    assert remove_vowels('çãõñé') == 'çãõñ'


def test_r1_vogais_acentuadas_nao_sao_removidas():
    # Apenas os cinco caracteres ASCII a/e/i/o/u são considerados vogais
    assert remove_vowels('áéíóú') == 'áéíóú'


def test_r1_palavra_mista_com_vogais_maiusculas_e_minusculas():
    assert remove_vowels('Programacao') == 'Prgrmcc'


def test_r1_string_longa_com_mistura_de_caracteres():
    entrada = 'Hello, World! 123 AEIOUaeiou xyz'
    assert remove_vowels(entrada) == 'Hll, Wrld! 123  xyz'


def test_r1_espaco_entre_vogais_preservado():
    assert remove_vowels('a e i o u') == '    '


def test_r1_entrada_com_y_nao_e_tratada_como_vogal():
    assert remove_vowels('yY') == 'yY'


def test_r1_entrada_nao_modificada_retorna_nova_string_igual():
    original = 'bcdfg'
    resultado = remove_vowels(original)
    assert resultado == 'bcdfg'
    assert original == 'bcdfg'


def test_r1_entrada_com_unicode_fora_do_bmp_mantida():
    assert remove_vowels('a😀e') == '😀'


def test_r1_resultado_nao_contem_nenhuma_vogal():
    entrada = 'The quick brown fox jumps over the lazy dog AEIOUaeiou'
    resultado = remove_vowels(entrada)
    for vogal in 'aeiouAEIOU':
        assert vogal not in resultado


# Entradas inválidas: o código não as trata explicitamente.
# Fixamos o comportamento atual (exceção levantada pela iteração sobre o objeto).


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        remove_vowels(123)


def test_r1_entrada_lista_de_strings_levanta_attribute_error_ou_retorna_comportamento_atual():
    # Lista contendo strings: cada elemento tem .lower(), então a lista é
    # processada elemento a elemento e o resultado é uma string
    # (a comparação s.lower() not in [...] é feita sobre cada item).
    assert remove_vowels(['a', 'b', 'E', 'c']) == 'bc'


def test_r1_entrada_lista_de_inteiros_levanta_attribute_error():
    with pytest.raises(AttributeError):
        remove_vowels([1, 2, 3])
