import pytest
from alvo import reverse_delete


# R1 — Remove de s todos os caracteres presentes em c e retorna (resultado, é_palíndromo)

# --- Exemplos da docstring ---

def test_r1_exemplo_abcde_ae():
    assert reverse_delete("abcde", "ae") == ('bcd', False)


def test_r1_exemplo_abcdef_b():
    assert reverse_delete("abcdef", "b") == ('acdef', False)


def test_r1_exemplo_abcdedcba_ab_palindromo():
    assert reverse_delete("abcdedcba", "ab") == ('cdedc', True)


# --- Caminhos e valores-limite do laço/filtro ---

def test_r1_c_vazio_mantem_s_inteiro():
    # Nenhum caractere é removido: a condição "char not in c" é sempre verdadeira
    assert reverse_delete("abcde", "") == ('abcde', False)


def test_r1_s_vazio_retorna_string_vazia_e_palindromo():
    # Laço não executa; string vazia é palíndromo
    assert reverse_delete("", "abc") == ('', True)


def test_r1_s_e_c_vazios():
    assert reverse_delete("", "") == ('', True)


def test_r1_remove_todos_os_caracteres_resultado_vazio():
    # Todos os caracteres de s estão em c: resultado vazio, palíndromo
    assert reverse_delete("aaa", "a") == ('', True)


def test_r1_remove_todos_caracteres_distintos():
    assert reverse_delete("abc", "abc") == ('', True)


def test_r1_nenhum_caractere_removido_palindromo():
    # Nenhum caractere de s está em c, mas s já é palíndromo
    assert reverse_delete("aba", "xyz") == ('aba', True)


def test_r1_nenhum_caractere_removido_nao_palindromo():
    assert reverse_delete("abc", "xyz") == ('abc', False)


def test_r1_um_caractere_resultado_palindromo():
    # Uma única letra restante é sempre palíndromo
    assert reverse_delete("abz", "ab") == ('z', True)


def test_r1_um_caractere_inicial_palindromo():
    assert reverse_delete("a", "b") == ('a', True)


def test_r1_um_caractere_inicial_removido():
    assert reverse_delete("a", "a") == ('', True)


# --- Verificação de palíndromo: limites pares/ímpares e simetria ---

def test_r1_resultado_par_palindromo():
    # Comprimento par, simétrico
    assert reverse_delete("xabbax", "x") == ('abba', True)


def test_r1_resultado_par_nao_palindromo():
    assert reverse_delete("abcd", "x") == ('abcd', False)


def test_r1_resultado_impar_palindromo():
    assert reverse_delete("abcba", "x") == ('abcba', True)


def test_r1_resultado_impar_nao_palindromo_quase_simetrico():
    # Difere apenas na última posição
    assert reverse_delete("abcbb", "x") == ('abcbb', False)


def test_r1_diferenca_apenas_no_primeiro_caractere():
    assert reverse_delete("bcda", "x") == ('bcda', False)


def test_r1_palindromo_so_apos_remocao():
    # Antes da remoção não é palíndromo; após remover 'x' é
    assert reverse_delete("axbxa", "x") == ('aba', True)


def test_r1_nao_palindromo_so_apos_remocao():
    # Antes era palíndromo ("aba"+"x"...), após remover fica não palíndromo
    assert reverse_delete("abxcxa", "x") == ('abca', False)


# --- Sensibilidade a maiúsculas e tipos de caractere ---

def test_r1_case_sensitive_nao_remove_maiuscula():
    # 'A' e 'a' são caracteres distintos
    assert reverse_delete("aAa", "a") == ('A', True)


def test_r1_case_sensitive_palindromo_com_maiusculas():
    assert reverse_delete("aAa", "A") == ('aa', True)


def test_r1_espacos_sao_caracteres_comuns():
    assert reverse_delete("a b a", " ") == ('aba', True)


def test_r1_digitos_e_simbolos():
    assert reverse_delete("12321!", "!") == ('12321', True)


def test_r1_caractere_repetido_em_c_nao_afeta_resultado():
    # c com caracteres repetidos produz o mesmo efeito
    assert reverse_delete("abcde", "aaee") == ('bcd', False)


def test_r1_ordem_dos_caracteres_em_c_irrelevante():
    assert reverse_delete("abcde", "ea") == ('bcd', False)


def test_r1_c_com_caractere_fora_de_s_nao_altera_nada():
    assert reverse_delete("abcde", "xyz") == ('abcde', False)


# --- Entradas inválidas / tipos não-string ---

def test_r1_s_nao_string_levanta_erro():
    # ''.join sobre iteração de inteiros falha ao juntar não-strings
    with pytest.raises(TypeError):
        reverse_delete(123, "a")


def test_r1_c_none_levanta_erro():
    # "char not in None" levanta TypeError quando há ao menos um caractere em s
    with pytest.raises(TypeError):
        reverse_delete("abc", None)


def test_r1_s_none_levanta_erro():
    with pytest.raises(TypeError):
        reverse_delete(None, "a")


def test_r1_s_lista_de_caracteres_funciona():
    # Iterável de caracteres: ''.join produz a string resultante normalmente
    assert reverse_delete(["a", "b", "c"], "b") == ('ac', False)
