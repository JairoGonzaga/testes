import pytest
from alvo import histogram


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_todas_letras_com_contagem_um():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_exemplo_empate_entre_duas_letras():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_exemplo_empate_com_letras_intercaladas():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_exemplo_unica_letra_mais_frequente():
    assert histogram('b b b b a') == {'b': 4}


def test_r1_entrada_vazia_retorna_dicionario_vazio():
    assert histogram('') == {}


# ---------------------------------------------------------------------------
# R1 - Caminho: laço de contagem (if list1.count(i) > t and i != '')
# ---------------------------------------------------------------------------

def test_r1_letra_unica_retorna_contagem_um():
    # t passa de 0 para 1: primeira comparação verdadeira
    assert histogram('a') == {'a': 1}


def test_r1_contagem_zero_nao_atualiza_maximo_quando_todas_vazias():
    # Somente espaços: split gera apenas strings vazias, filtradas por i != ''
    assert histogram(' ') == {}


def test_r1_multiplos_espacios_sao_ignorados_na_contagem():
    # 'a  a' gera ['a', '', 'a']; string vazia nunca conta como máximo
    assert histogram('a  a') == {'a': 2}


def test_r1_espaco_inicial_e_final_nao_afetam_resultado():
    assert histogram(' a b ') == {'a': 1, 'b': 1}


def test_r1_string_vazia_nao_entra_no_dicionario_mesmo_com_maior_contagem():
    # '' aparece mais vezes que 'a', mas deve ser ignorada
    assert histogram('a   ') == {'a': 1}


# ---------------------------------------------------------------------------
# R1 - Caminho: condição `if t > 0` (falso e verdadeiro)
# ---------------------------------------------------------------------------

def test_r1_t_zero_quando_somente_strings_vazias_retorna_vazio():
    assert histogram('   ') == {}


def test_r1_t_maior_que_zero_preenche_dicionario():
    assert histogram('x') == {'x': 1}


# ---------------------------------------------------------------------------
# R1 - Caminho: laço de preenchimento (if list1.count(i) == t)
# ---------------------------------------------------------------------------

def test_r1_inclui_todas_as_letras_empatadas_no_maximo():
    assert histogram('a b c d') == {'a': 1, 'b': 1, 'c': 1, 'd': 1}


def test_r1_exclui_letras_abaixo_do_maximo():
    assert histogram('a a b') == {'a': 2}


def test_r1_empate_tres_letras_no_maximo():
    assert histogram('a a b b c c d') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_maximo_nao_e_o_primeiro_elemento():
    assert histogram('a b b b c') == {'b': 3}


def test_r1_maximo_no_final_da_string():
    assert histogram('a b c c c') == {'c': 3}


def test_r1_valor_do_dicionario_e_a_contagem_maxima():
    resultado = histogram('z z z y y x')
    assert resultado == {'z': 3}
    assert resultado['z'] == 3


# ---------------------------------------------------------------------------
# R1 - Valores-limite de contagem
# ---------------------------------------------------------------------------

def test_r1_limite_contagem_igual_a_dois_versus_um():
    # Duas ocorrências ganham da primeira ocorrência de outra letra
    assert histogram('a a b') == {'a': 2}


def test_r1_limite_contagem_muito_grande():
    entrada = ' '.join(['k'] * 100)
    assert histogram(entrada) == {'k': 100}


# ---------------------------------------------------------------------------
# R1 - Entradas com caracteres não-letra (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_maiusculas_sao_tratadas_como_letras_distintas():
    assert histogram('A a A') == {'A': 2}


def test_r1_digitos_sao_tratados_como_tokens():
    assert histogram('1 1 2') == {'1': 2}


def test_r1_tokens_multicaracteres_sao_contados_como_palavras():
    assert histogram('ab ab c') == {'ab': 2}


def test_r1_tabulacao_nao_separa_tokens():
    # split(" ") só separa por espaço; '\t' faz parte do token
    assert histogram('a\tb a\tb') == {'a\tb': 2}


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(None)


def test_r1_entrada_inteira_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(['a', 'b'])
