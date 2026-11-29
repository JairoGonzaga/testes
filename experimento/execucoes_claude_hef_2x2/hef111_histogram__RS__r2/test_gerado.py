import pytest
from alvo import histogram


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_letras_distintas():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_exemplo_empate_dois_pares():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_exemplo_empate_com_mais_repeticao_nao_empatada():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_exemplo_unico_maximo():
    assert histogram('b b b b a') == {'b': 4}


def test_r1_string_vazia_retorna_dict_vazio():
    assert histogram('') == {}


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite do código atual
# ---------------------------------------------------------------------------

def test_r1_uma_unica_letra_retorna_contagem_um():
    assert histogram('a') == {'a': 1}


def test_r1_uma_letra_repetida_muitas_vezes():
    assert histogram('z z z z z z z') == {'z': 7}


def test_r1_todas_letras_empatadas_com_contagem_dois():
    assert histogram('a a b b c c') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_todas_letras_empatadas_com_contagem_tres():
    assert histogram('x y z x y z x y z') == {'x': 3, 'y': 3, 'z': 3}


def test_r1_maximo_unico_entre_varias_letras_menos_frequentes():
    # 'a' aparece 3 vezes, demais 1 vez: somente 'a' deve ser retornado
    assert histogram('a b c a d a') == {'a': 3}


def test_r1_maximo_empatado_com_letras_de_menor_frequencia_ignoradas():
    # 'a' e 'b' empatam com 2; 'c' com 1 deve ser ignorada
    assert histogram('a b a b c') == {'a': 2, 'b': 2}


def test_r1_contagem_dois_versus_um_retorna_so_o_maior():
    assert histogram('a a b') == {'a': 2}


def test_r1_contagem_um_versus_dois_retorna_so_o_maior():
    assert histogram('b a a') == {'a': 2}


def test_r1_ordem_de_entrada_nao_altera_resultado_de_empate():
    assert histogram('c b a') == {'a': 1, 'b': 1, 'c': 1}
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


# ---------------------------------------------------------------------------
# R1 - Tratamento de espaços (split por " ")
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_geram_tokens_vazios_que_sao_ignorados():
    # split(" ") produz '' para espaços consecutivos; o código os ignora
    assert histogram('a  a') == {'a': 2}


def test_r1_espaco_inicial_e_final_sao_ignorados():
    assert histogram(' a b ') == {'a': 1, 'b': 1}


def test_r1_somente_espacos_retorna_dict_vazio():
    assert histogram('   ') == {}


def test_r1_string_com_um_espaco_retorna_dict_vazio():
    assert histogram(' ') == {}


def test_r1_tabulacao_nao_e_separador_e_forma_token_unico():
    # split(" ") não quebra em '\t'; o token 'a\tb' é contado como um único item
    assert histogram('a\tb') == {'a\tb': 1}


def test_r1_quebra_de_linha_nao_e_separador():
    assert histogram('a\nb') == {'a\nb': 1}


# ---------------------------------------------------------------------------
# R1 - Entradas com caracteres fora do especificado (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_letras_maiusculas_sao_tratadas_como_tokens_distintos():
    assert histogram('A a A') == {'A': 2, 'a': 1}


def test_r1_palavras_multi_caractere_sao_tokens_inteiros():
    assert histogram('ab ab cd') == {'ab': 2}


def test_r1_digitos_e_simbolos_sao_contados_como_tokens():
    assert histogram('1 1 2 ! !') == {'1': 2, '!': 2}


def test_r1_token_com_espaco_nao_e_considerado_dois_tokens():
    # Apenas caracteres ' ' separam tokens
    assert histogram('ab a') == {'ab': 1, 'a': 1}


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_dicionario():
    assert isinstance(histogram('a b'), dict)


def test_r1_retorno_vazio_e_dicionario():
    assert isinstance(histogram(''), dict)


def test_r1_valores_do_dicionario_sao_inteiros():
    resultado = histogram('a a b b')
    assert all(isinstance(v, int) for v in resultado.values())


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: erro de tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(['a', 'b'])
