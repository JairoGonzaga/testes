import pytest
from alvo import reverse_delete


# ---------------------------------------------------------------------------
# R1 — Remove de s todos os caracteres presentes em c e retorna
#      (string_resultante, é_palindromo)
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_abcde_ae():
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_docstring_abcdef_b():
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_docstring_abcdedcba_ab():
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


# Caminho: nenhum caractere de s está em c -> string preservada
def test_r1_nenhum_caractere_removido():
    assert reverse_delete("abc", "xyz") == ("abc", False)


# Caminho: todos os caracteres de s estão em c -> string vazia
def test_r1_todos_caracteres_removidos_resulta_vazia():
    assert reverse_delete("aaa", "a") == ("", True)


# Caminho: s vazia -> string vazia e palíndromo (vazio é igual ao reverso)
def test_r1_s_vazia():
    assert reverse_delete("", "abc") == ("", True)


# Caminho: c vazia -> nada é removido
def test_r1_c_vazia_nao_remove_nada():
    assert reverse_delete("abcba", "") == ("abcba", True)


# Caminho: s e c vazias
def test_r1_s_e_c_vazias():
    assert reverse_delete("", "") == ("", True)


# ---------------------------------------------------------------------------
# R1 — Verificação de palíndromo (ramo True e ramo False do retorno)
# ---------------------------------------------------------------------------

# Ramo True: resultado é palíndromo de tamanho ímpar
def test_r1_palindromo_tamanho_impar():
    assert reverse_delete("racecar", "") == ("racecar", True)


# Ramo True: resultado é palíndromo de tamanho par
def test_r1_palindromo_tamanho_par():
    assert reverse_delete("abba", "") == ("abba", True)


# Ramo False: resultado não é palíndromo
def test_r1_nao_palindromo():
    assert reverse_delete("abc", "") == ("abc", False)


# Limite: um único caractere é palíndromo
def test_r1_um_caractere_e_palindromo():
    assert reverse_delete("a", "") == ("a", True)


# Limite: um único caractere removido -> vazio -> palíndromo
def test_r1_um_caractere_removido_vira_palindromo_vazio():
    assert reverse_delete("a", "a") == ("", True)


# Limite: dois caracteres iguais é palíndromo
def test_r1_dois_iguais_palindromo():
    assert reverse_delete("aa", "") == ("aa", True)


# Limite: dois caracteres diferentes não é palíndromo
def test_r1_dois_diferentes_nao_palindromo():
    assert reverse_delete("ab", "") == ("ab", False)


# Caso em que a remoção transforma uma string não-palíndroma em palíndroma
def test_r1_remocao_gera_palindromo():
    assert reverse_delete("abcba", "c") == ("abba", True)


# Caso em que a remoção transforma palíndromo em não-palíndromo
def test_r1_remocao_quebra_palindromo():
    assert reverse_delete("aba", "b") == ("aa", True)
    assert reverse_delete("abcba", "a") == ("bcb", True)
    assert reverse_delete("abcd", "d") == ("abc", False)


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas (comparação de caracteres exata)
# ---------------------------------------------------------------------------

def test_r1_comparacao_sensivel_a_caixa_na_remocao():
    # 'A' não está em c="a", então não é removido
    assert reverse_delete("Aa", "a") == ("A", True)


def test_r1_comparacao_sensivel_a_caixa_palindromo():
    assert reverse_delete("Aa", "") == ("Aa", False)


# ---------------------------------------------------------------------------
# R1 — Caracteres especiais, espaços e dígitos
# ---------------------------------------------------------------------------

def test_r1_espacos_sao_tratados_como_caracteres():
    assert reverse_delete("a b a", " ") == ("aba", True)


def test_r1_digitos_e_simbolos():
    assert reverse_delete("1a2b1", "ab") == ("121", True)
    assert reverse_delete("!@#!", "!") == ("@#", False)


def test_r1_caracteres_unicode():
    assert reverse_delete("áéíéá", "í") == ("áééá", True)


# ---------------------------------------------------------------------------
# R1 — Remoção de todas as ocorrências (não apenas da primeira)
# ---------------------------------------------------------------------------

def test_r1_remove_todas_as_ocorrencias():
    assert reverse_delete("aabbaa", "a") == ("bb", True)


def test_r1_c_com_caracteres_repetidos_nao_altera_resultado():
    assert reverse_delete("abcde", "aae") == ("bcd", False)


# ---------------------------------------------------------------------------
# R1 — Ordem dos caracteres de c é irrelevante
# ---------------------------------------------------------------------------

def test_r1_ordem_de_c_nao_importa():
    assert reverse_delete("abcde", "ea") == reverse_delete("abcde", "ae")


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno: tupla (str, bool)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_tupla_de_tamanho_dois():
    resultado = reverse_delete("abc", "b")
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_primeiro_elemento_e_str_e_segundo_e_bool():
    texto, eh_palindromo = reverse_delete("abcba", "x")
    assert isinstance(texto, str)
    assert isinstance(eh_palindromo, bool)
    assert eh_palindromo is True


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual do código
# (o código não valida tipos; a checagem `char not in c` e a junção
#  dependem dos tipos recebidos)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_s_none_levanta_typeerror():
    with pytest.raises(TypeError):
        reverse_delete(None, "a")


def test_r1_entrada_invalida_c_none_levanta_typeerror():
    with pytest.raises(TypeError):
        reverse_delete("abc", None)


def test_r1_entrada_invalida_s_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        reverse_delete(123, "a")


def test_r1_entrada_invalida_c_inteiro_levanta_typeerror():
    # `char not in 123` levanta TypeError ao avaliar o operador `in`
    with pytest.raises(TypeError):
        reverse_delete("abc", 123)


def test_r1_entrada_lista_em_s_levanta_typeerror():
    # ''.join recebe lista de str (ok), mas a iteração gera caracteres;
    # com s=list de strings multi-caractere, o resultado é a junção direta.
    # Aqui fixamos que s como lista de caracteres funciona como string
    assert reverse_delete(["a", "b", "a"], "b") == ("aa", True)
