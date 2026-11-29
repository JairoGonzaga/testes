import pytest
from alvo import histogram


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_todas_letras_com_mesma_contagem():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_empate_entre_duas_letras():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_empate_com_letra_de_menor_frequencia_ignorada():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_uma_letra_domina():
    assert histogram('b b b b a') == {'b': 4}


def test_r1_string_vazia_retorna_dict_vazio():
    assert histogram('') == {}


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite do código
# ---------------------------------------------------------------------------

def test_r1_unico_elemento_retorna_contagem_um():
    # t sobe de 0 para 1; caminho if t>0 verdadeiro
    assert histogram('a') == {'a': 1}


def test_r1_unico_elemento_repetido():
    assert histogram('x x x') == {'x': 3}


def test_r1_contagem_zero_nao_gera_resultado():
    # Entrada vazia: nenhum candidato com count > 0 -> t == 0 -> dict vazio
    assert histogram('') == {}


def test_r1_espacos_multiplos_geram_token_vazio_ignorado():
    # split(" ") produz '' entre espaços consecutivos; o código ignora '' na busca do máximo
    assert histogram('a  a') == {'a': 2}


def test_r1_somente_espacos_retorna_dict_vazio():
    # Tokens são todos '', t permanece 0, dicionário vazio
    assert histogram('   ') == {}


def test_r1_espaco_no_inicio_e_no_fim_ignora_tokens_vazios():
    assert histogram(' a b a ') == {'a': 2}


def test_r1_empate_entre_tres_letras():
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_maximo_nao_e_primeiro_elemento():
    assert histogram('a b c c') == {'c': 2}


def test_r1_maximo_no_meio_da_sequencia():
    assert histogram('a b b c') == {'b': 2}


def test_r1_comparacao_estrita_mantem_maior_contagem():
    # Dois passos: t cresce de 1 para 2; letra com contagem 1 não entra
    assert histogram('a b b c d') == {'b': 2}


def test_r1_empate_so_considera_contagem_maxima_exata():
    # 'a' aparece 3 vezes, 'b' 2 vezes, 'c' 2 vezes -> só 'a'
    assert histogram('a a a b b c c') == {'a': 3}


def test_r1_valor_igual_ao_maximo_e_incluido():
    # Testa o lado de igualdade do if (list1.count(i)==t)
    assert histogram('a a b b') == {'a': 2, 'b': 2}


def test_r1_valor_um_abaixo_do_maximo_e_excluido():
    assert histogram('a a a b b') == {'a': 3}


def test_r1_letras_maiusculas_sao_tratadas_como_distintas():
    # Comportamento atual: sem normalização de caixa
    assert histogram('a A a') == {'a': 2}


def test_r1_caracteres_nao_alfabeticos_sao_tokens_normais():
    assert histogram('1 1 2') == {'1': 2}


def test_r1_tabulacao_nao_separa_tokens():
    # split(" ") não quebra em tab: 'a\tb' é um único token
    assert histogram('a\tb') == {'a\tb': 1}


def test_r1_quebra_de_linha_nao_separa_tokens():
    assert histogram('a\nb') == {'a\nb': 1}


def test_r1_palavras_multi_caractere_sao_tokens_completos():
    assert histogram('ab ab cd') == {'ab': 2}


def test_r1_retorno_e_dicionario():
    resultado = histogram('a b')
    assert isinstance(resultado, dict)


def test_r1_valores_do_dicionario_sao_inteiros():
    resultado = histogram('a b b')
    assert all(isinstance(v, int) for v in resultado.values())


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: o código não valida)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(123)


def test_r1_entrada_lista_levanta_attribute_error():
    # list não possui método split(" ")
    with pytest.raises(AttributeError):
        histogram(['a', 'b'])
