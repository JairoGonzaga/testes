import pytest
from alvo import is_nested


# ---------------------------------------------------------------------------
# R1 - exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_aninhado_simples():
    assert is_nested('[[]]') is True


def test_r1_docstring_exemplo_muitos_fechamentos_antes_de_abrir():
    assert is_nested('[]]]]]]][[[[[]') is False


def test_r1_docstring_exemplo_pares_sequenciais():
    assert is_nested('[][]') is False


def test_r1_docstring_exemplo_par_unico():
    assert is_nested('[]') is False


def test_r1_docstring_exemplo_aninhado_com_irmao():
    assert is_nested('[[][]]') is True


def test_r1_docstring_exemplo_aninhado_seguido_de_abertura():
    assert is_nested('[[]][[') is True


# ---------------------------------------------------------------------------
# R1 - caminhos do laço de abertura/fechamento (contagem cnt >= 2)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_false():
    # Nenhum colchete: laço não executa, cnt = 0
    assert is_nested('') is False


def test_r1_somente_aberturas_retorna_false():
    # closing_bracket_index vazio: condição i < l sempre falsa
    assert is_nested('[[[') is False


def test_r1_somente_fechamentos_retorna_false():
    # opening_bracket_index vazio: laço externo não executa
    assert is_nested(']]]') is False


def test_r1_uma_abertura_um_fechamento_retorna_false():
    # cnt = 1 no máximo -> limite inferior do "cnt >= 2"
    assert is_nested('[]') is False


def test_r1_exatamente_dois_pares_aninhados_retorna_true():
    # limite: cnt == 2 -> True
    assert is_nested('[[]]') is True


def test_r1_dois_pares_sequenciais_retorna_false():
    # cnt == 1 (apenas o primeiro '[' encontra fechamento válido)
    assert is_nested('[][]') is False


def test_r1_tres_aberturas_dois_fechamentos_aninhados_retorna_true():
    # cnt >= 2 com excesso de aberturas
    assert is_nested('[[[]]') is True


def test_r1_fechamento_antes_de_abertura_nao_conta():
    # idx < closing_bracket_index[i] falso para ']' antes de '['
    assert is_nested('][') is False


def test_r1_fechamento_antes_de_abertura_mais_aninhamento_valido():
    # Fechamento inicial não pareado, depois um aninhamento válido
    assert is_nested(']][[]]') is True


def test_r1_idx_igual_ao_fechamento_nao_conta():
    # Comparação estrita '<': abertura e fechamento nunca compartilham índice,
    # mas garante que a condição não aceita igualdade (cenário lógico limite)
    assert is_nested('[]') is False


def test_r1_muitos_fechamentos_no_fim_com_aninhamento_inicial():
    assert is_nested('[[]]]]]]]') is True


def test_r1_muitos_fechamentos_antes_do_aninhamento():
    assert is_nested(']]]]][[]]') is True


def test_r1_aninhamento_profundo_retorna_true():
    assert is_nested('[[[[[]]]]]') is True


def test_r1_aninhamento_com_sobra_de_fechamentos_no_meio():
    # Fechamentos extras não usados depois do primeiro par válido
    assert is_nested('[[]]]]') is True




def test_r1_par_irmao_depois_de_aninhado_retorna_true():
    assert is_nested('[[][]][]') is True


# ---------------------------------------------------------------------------
# R1 - entradas inválidas (caracteres fora de '[' e ']')
# O código trata qualquer caractere diferente de '[' como fechamento.
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_colchete_tratado_como_fechamento_true():
    # 'a' é tratado como fechamento; resultado atual é True
    assert is_nested('[[a]]') is True


def test_r1_espacos_tratados_como_fechamento():
    # ' ' é tratado como fechamento
    assert is_nested('[ [ ] ]') is True


def test_r1_parenteses_tratados_como_fechamento_false():
    assert is_nested('(()') is False


def test_r1_string_somente_com_caracteres_nao_abertura_retorna_false():
    assert is_nested('abc') is False
