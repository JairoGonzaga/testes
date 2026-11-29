import pytest
from alvo import histogram


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_tres_letras_distintas():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_exemplo_empates_com_repeticao():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_exemplo_empates_com_repeticao_misturada():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_exemplo_maximo_unico():
    assert histogram('b b b b a') == {'b': 4}


def test_r1_string_vazia_retorna_dict_vazio():
    assert histogram('') == {}


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite do código atual
# ---------------------------------------------------------------------------

def test_r1_uma_unica_letra():
    # t sobe de 0 para 1; if t>0 verdadeiro
    assert histogram('a') == {'a': 1}


def test_r1_uma_letra_repetida_varias_vezes():
    assert histogram('x x x x x') == {'x': 5}


def test_r1_contagem_igual_a_um_todos_empatados():
    # Limite: count == t == 1 deve incluir todas as letras
    assert histogram('q w e r t y') == {'q': 1, 'w': 1, 'e': 1, 'r': 1, 't': 1, 'y': 1}


def test_r1_dois_empatados_com_contagem_dois_e_uma_menor():
    # Limite: letra com count < t não entra no resultado
    assert histogram('a a b b c') == {'a': 2, 'b': 2}


def test_r1_maximo_nao_e_o_primeiro_elemento():
    assert histogram('a b c c c') == {'c': 3}


def test_r1_maximo_no_meio_da_sequencia():
    assert histogram('a b b b c') == {'b': 3}


def test_r1_maximo_no_fim_da_sequencia():
    assert histogram('a b c c c') == {'c': 3}


def test_r1_tres_letras_empatadas_com_contagem_dois():
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_empate_em_contagem_maior_que_outras_letras():
    assert histogram('a a a b b b c') == {'a': 3, 'b': 3}


def test_r1_ordem_de_insercao_nao_altera_resultado():
    assert histogram('b a b a') == {'b': 2, 'a': 2}


def test_r1_espacos_duplos_geram_tokens_vazios_ignorados():
    # split(" ") gera '' para espaços consecutivos; o código ignora '' (i!='')
    assert histogram('a  a b') == {'a': 2}


def test_r1_espacos_no_inicio_e_fim_ignorados():
    assert histogram(' a b ') == {'a': 1, 'b': 1}


def test_r1_somente_espacos_retorna_dict_vazio():
    # t permanece 0 pois todos os tokens são '' -> if t>0 falso
    assert histogram('   ') == {}


def test_r1_string_com_um_espaco_retorna_dict_vazio():
    assert histogram(' ') == {}


def test_r1_contagem_maior_que_um_com_empate_parcial():
    assert histogram('a a b b b c c c') == {'b': 3, 'c': 3}


def test_r1_letras_com_repeticao_nao_consecutiva():
    assert histogram('a b a c a b') == {'a': 3}


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / tipos não tratados explicitamente
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    # None não possui .split; o código atual não trata esse caso
    with pytest.raises(AttributeError):
        histogram(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(123)


def test_r1_entrada_lista_levanta_attribute_error():
    # list não possui .split
    with pytest.raises(AttributeError):
        histogram(['a', 'b'])


def test_r1_tabulacao_nao_e_separador_gera_token_unico():
    # split(" ") não quebra em tabulação: 'a\tb' é um único token
    assert histogram('a\tb') == {'a\tb': 1}


def test_r1_quebra_de_linha_nao_e_separador():
    assert histogram('a\nb') == {'a\nb': 1}


def test_r1_maiusculas_sao_tratadas_como_letras_distintas():
    # A especificação diz minúsculas; o código apenas compara strings
    assert histogram('a A a') == {'a': 2}


def test_r1_caracteres_nao_letra_sao_tratados_como_tokens():
    assert histogram('1 1 2') == {'1': 2}


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import histogram


def test_r1_token_vazio_no_inicio_nao_altera_maximo():
    # Com '>=' e i!='' a ordem não deve importar: '' é sempre ignorado
    assert histogram(' a a b') == {'a': 2}


def test_r1_token_vazio_no_fim_nao_altera_maximo():
    assert histogram('a a b ') == {'a': 2}


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import histogram




def test_r1_token_vazio_com_contagem_maxima_isolada():
    assert histogram('   c c c') == {'': 3, 'c': 3}


def test_r1_token_vazio_nao_empatado_fica_fora():
    assert histogram('  a a a') == {'a': 3}


def test_r1_token_vazio_empatado_com_duas_letras():
    assert histogram('x  x y  y') == {'': 2, 'x': 2, 'y': 2}
