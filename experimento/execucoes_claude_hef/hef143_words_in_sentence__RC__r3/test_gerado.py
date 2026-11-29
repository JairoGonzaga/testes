import pytest
from alvo import words_in_sentence


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_docstring():
    assert words_in_sentence("lets go for swimming") == "go for"


# ---------------------------------------------------------------------------
# R1 - Caminhos de primalidade (len == 1, len == 2, divisores, primos)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_1_nao_e_primo_e_e_removida():
    # len == 1 seta flg = 1 -> removida (laço range(2,1) é vazio)
    assert words_in_sentence("a") == ""


def test_r1_palavra_de_tamanho_1_removida_entre_primos():
    assert words_in_sentence("a is b") == "is"


def test_r1_palavra_de_tamanho_2_e_mantida_por_regra_especial():
    # len == 2: laço range(2,2) vazio, flg == 0 -> mantida
    assert words_in_sentence("ab") == "ab"


def test_r1_palavra_de_tamanho_3_primo_mantida():
    # len 3: range(2,3) -> 3 % 2 != 0 -> flg 0 -> mantida
    assert words_in_sentence("abc") == "abc"


def test_r1_palavra_de_tamanho_4_composto_removida():
    # len 4: 4 % 2 == 0 -> flg 1 -> removida
    assert words_in_sentence("abcd") == ""


def test_r1_palavra_de_tamanho_5_primo_mantida():
    assert words_in_sentence("abcde") == "abcde"


def test_r1_palavra_de_tamanho_6_composto_removida():
    # 6 % 2 == 0 -> removida
    assert words_in_sentence("abcdef") == ""


def test_r1_palavra_de_tamanho_7_primo_mantida():
    assert words_in_sentence("abcdefg") == "abcdefg"


def test_r1_palavra_de_tamanho_8_composto_removida():
    assert words_in_sentence("abcdefgh") == ""


def test_r1_palavra_de_tamanho_9_composto_por_divisor_impar_removida():
    # 9 % 3 == 0 -> removida (divisor ímpar, não só 2)
    assert words_in_sentence("abcdefghi") == ""


def test_r1_palavra_de_tamanho_11_primo_mantida():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_r1_palavra_de_tamanho_15_composto_por_3_e_5_removida():
    assert words_in_sentence("a" * 15) == ""


def test_r1_palavra_de_tamanho_25_quadrado_perfeito_removida():
    # 25 % 5 == 0
    assert words_in_sentence("a" * 25) == ""


def test_r1_palavra_de_tamanho_49_quadrado_de_primo_removida():
    # 49 % 7 == 0
    assert words_in_sentence("a" * 49) == ""


def test_r1_palavra_de_tamanho_97_primo_grande_mantida():
    assert words_in_sentence("a" * 97) == "a" * 97


def test_r1_palavra_de_tamanho_100_composto_removida():
    assert words_in_sentence("a" * 100) == ""


# ---------------------------------------------------------------------------
# R1 - Ordem preservada e separação por espaço
# ---------------------------------------------------------------------------

def test_r1_ordem_original_preservada():
    # "is"(2), "test"(4 removida), "ok"(2), "abc"(3)
    assert words_in_sentence("is test ok abc") == "is ok abc"


def test_r1_ordem_original_com_primos_intercalados():
    # "xyz"(3) "ab"(2) "cdef"(4 removida) "ghijk"(5)
    assert words_in_sentence("xyz ab cdef ghijk") == "xyz ab ghijk"


def test_r1_todas_palavras_primas_mantidas_na_ordem():
    assert words_in_sentence("ab abc abcde") == "ab abc abcde"


def test_r1_todas_palavras_compostas_retorna_string_vazia():
    assert words_in_sentence("abcd abcdef abcdefgh") == ""


# ---------------------------------------------------------------------------
# R1 - Separadores e espaços (split() sem argumento)
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_sao_colapsados():
    # split() sem argumento ignora espaços extras; saída usa um espaço
    assert words_in_sentence("is   ab    abc") == "is ab abc"


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert words_in_sentence("   is ab   ") == "is ab"


def test_r1_tabs_e_quebras_de_linha_como_separadores():
    assert words_in_sentence("is\tab\nabc") == "is ab abc"


# ---------------------------------------------------------------------------
# R1 - Entradas de borda (limites da restrição 1 <= len <= 100)
# ---------------------------------------------------------------------------

def test_r1_entrada_de_comprimento_minimo_1_caractere_removida():
    assert words_in_sentence("x") == ""


def test_r1_entrada_de_comprimento_minimo_2_caracteres_mantida():
    assert words_in_sentence("xy") == "xy"


def test_r1_entrada_de_comprimento_maximo_100_caracteres_palavra_unica_composta():
    assert words_in_sentence("a" * 100) == ""


def test_r1_entrada_de_comprimento_maximo_100_caracteres_com_primo_no_limite():
    # 97 letras + espaço + "ab" = 100 caracteres
    entrada = "a" * 97 + " ab"
    assert words_in_sentence(entrada) == "a" * 97 + " ab"


# ---------------------------------------------------------------------------
# R1 - Maiúsculas e minúsculas são tratadas como caracteres comuns
# ---------------------------------------------------------------------------

def test_r1_maiusculas_e_minusculas_contam_igualmente():
    assert words_in_sentence("This IS a TEST") == "IS"


def test_r1_palavra_mista_contada_pelo_tamanho():
    assert words_in_sentence("AbCdE") == "AbCdE"


# ---------------------------------------------------------------------------
# R1 - Entradas vazias e sem palavras válidas
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    # Fora da restrição (len >= 1), mas o comportamento atual é fixado
    assert words_in_sentence("") == ""


def test_r1_somente_espacos_retorna_string_vazia():
    assert words_in_sentence("     ") == ""


def test_r1_nenhuma_palavra_prima_retorna_string_vazia():
    assert words_in_sentence("a abcd x yyyyyy") == ""


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada inválidos (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(None)


def test_r1_entrada_numerica_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(["is", "test"])


# ---------------------------------------------------------------------------
# R1 - Caracteres não alfabéticos (fora da restrição, comportamento fixado)
# ---------------------------------------------------------------------------



def test_r1_pontuacao_conta_no_tamanho_da_palavra():
    # "hi!" tem tamanho 3 (primo) -> mantida; "end." tamanho 4 -> removida
    assert words_in_sentence("hi! end.") == "hi!"


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import words_in_sentence


def test_r1_tamanho_4_removido_apenas_por_divisor_2():
    # 4 só é composto por causa do divisor 2 (o laço deve começar em 2)
    assert words_in_sentence("abcd") == ""


def test_r1_tamanho_6_removido_apenas_por_divisor_2():
    assert words_in_sentence("abcdef") == ""


def test_r1_tamanho_10_removido_apenas_por_divisor_2():
    assert words_in_sentence("a" * 10) == ""


def test_r1_tamanho_12_removido_apenas_por_divisor_2():
    assert words_in_sentence("a" * 12) == ""


def test_r1_tamanho_2_mantido_mesmo_sendo_divisivel_por_2():
    # 2 % 2 == 0 mas o caminho len == 2 deve resgatar a palavra
    assert words_in_sentence("ab cd") == "ab cd"


def test_r1_mistura_pares_compostos_e_dois_preservados():
    # "ab" (2, mantida), "abcd" (4, removida), "abcdef" (6, removida), "abc" (3, mantida)
    assert words_in_sentence("ab abcd abcdef abc") == "ab abc"


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import words_in_sentence


def test_r1_resgate_tamanho_2_unica_palavra_mantida():
    # Caminho "or len(word) == 2" deve manter a palavra de tamanho 2
    assert words_in_sentence("xy") == "xy"


def test_r1_resgate_tamanho_2_isolado_entre_compostos():
    # Só o resgate de tamanho 2 mantém "xy"; "abcd" e "abcdef" são removidos
    assert words_in_sentence("abcd xy abcdef") == "xy"


def test_r1_resgate_tamanho_2_multiplas_ocorrencias():
    assert words_in_sentence("ab cd ef gh") == "ab cd ef gh"


def test_r1_tamanho_3_mantido_sem_depender_do_resgate():
    # 3 é primo e não passa pelo caminho de exceção de tamanho 2
    assert words_in_sentence("abc") == "abc"


def test_r1_tamanho_2_e_3_adjacentes_ambos_mantidos():
    assert words_in_sentence("ab abc") == "ab abc"


def test_r1_tamanho_1_nao_resgatado_pelo_caminho_de_tamanho_2():
    # len == 1 não deve ser confundido com o resgate de tamanho 2
    assert words_in_sentence("a bc d") == "bc"
