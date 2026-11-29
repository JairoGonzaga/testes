import pytest
from alvo import words_in_sentence


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_docstring():
    assert words_in_sentence("lets go for swimming") == "go for"


# ---------------------------------------------------------------------------
# R1 — Caminho: len(word) == 1 (flg = 1, não é 2, não é adicionado)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_1_e_descartada():
    assert words_in_sentence("a") == ""


def test_r1_palavra_de_tamanho_1_descartada_entre_primos():
    assert words_in_sentence("I am a cat") == "am cat"


# ---------------------------------------------------------------------------
# R1 — Caminho: len(word) == 2 (sempre adicionado, mesmo com flg = 1 pelo laço)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_2_e_mantida():
    assert words_in_sentence("ab") == "ab"




# ---------------------------------------------------------------------------
# R1 — Caminho: laço range(2, len) com divisor encontrado (flg = 1 -> descartada)
# ---------------------------------------------------------------------------

def test_r1_palavra_composta_4_e_descartada():
    # 4 % 2 == 0 -> flg = 1
    assert words_in_sentence("four") == ""


def test_r1_palavra_composta_6_e_descartada():
    assert words_in_sentence("cheese") == ""  # 6 letras, divisível por 2 e 3


def test_r1_palavra_composta_9_e_descartada():
    assert words_in_sentence("bitterly") == ""  # 9 letras, divisível por 3


def test_r1_palavra_composta_com_divisor_no_fim_do_laco():
    # 25 letras não é testável diretamente sem sentença longa; usa 25 (5*5)
    palavra = "a" * 25
    assert words_in_sentence(palavra) == ""


# ---------------------------------------------------------------------------
# R1 — Caminho: laço sem divisor (flg = 0 -> adicionada)
# ---------------------------------------------------------------------------

def test_r1_palavra_primo_3_e_mantida():
    assert words_in_sentence("cat") == "cat"


def test_r1_palavra_primo_5_e_mantida():
    assert words_in_sentence("hello") == "hello"




def test_r1_palavra_primo_11_e_mantida():
    palavra = "a" * 11
    assert words_in_sentence(palavra) == palavra


def test_r1_palavra_primo_97_e_mantida():
    palavra = "a" * 97
    assert words_in_sentence(palavra) == palavra


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho de palavra (ao redor de 1, 2, 3, 4)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("tamanho, esperado_mantida", [
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (6, False),
])
def test_r1_limites_de_tamanho_de_palavra(tamanho, esperado_mantida):
    palavra = "a" * tamanho
    resultado = words_in_sentence(palavra)
    if esperado_mantida:
        assert resultado == palavra
    else:
        assert resultado == ""


# ---------------------------------------------------------------------------
# R1 — Ordem das palavras preservada
# ---------------------------------------------------------------------------

def test_r1_ordem_original_preservada():
    assert words_in_sentence("cat dog ab hello") == "cat dog ab hello"




# ---------------------------------------------------------------------------
# R1 — Separação por espaços (str.split sem argumento)
# ---------------------------------------------------------------------------

def test_r1_multiplos_espacos_entre_palavras_sao_tratados_como_um():
    assert words_in_sentence("cat    dog") == "cat dog"


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert words_in_sentence("   cat dog   ") == "cat dog"


# ---------------------------------------------------------------------------
# R1 — Saída como string com separador de espaço simples
# ---------------------------------------------------------------------------

def test_r1_saida_separada_por_espaco_simples():
    resultado = words_in_sentence("cat dog hello")
    assert resultado == "cat dog hello"
    assert "  " not in resultado


# ---------------------------------------------------------------------------
# R1 — Nenhuma palavra válida resulta em string vazia
# ---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
# R1 — Entrada vazia / somente espaços (fora das constraints, comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert words_in_sentence("") == ""


def test_r1_somente_espacos_retorna_string_vazia():
    assert words_in_sentence("     ") == ""


# ---------------------------------------------------------------------------
# R1 — Sentença de tamanho máximo (constraint: len <= 100)
# ---------------------------------------------------------------------------

def test_r1_sentenca_no_limite_maximo_de_100_caracteres():
    sentenca = " ".join(["cat"] * 25)  # 25*3 + 24 espaços = 99 caracteres
    esperado = sentenca
    assert words_in_sentence(sentenca) == esperado


# ---------------------------------------------------------------------------
# R1 — Caracteres não-letras (constraint diz "only letters"; comportamento atual
#      apenas conta comprimento, então dígitos e pontuação contam como caracteres)
# ---------------------------------------------------------------------------

def test_r1_palavra_com_digito_conta_como_caractere():
    assert words_in_sentence("ab3") == "ab3"  # len 3, primo


def test_r1_palavra_com_pontuacao_conta_como_caractere():
    assert words_in_sentence("ok!") == "ok!"  # len 3, primo


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import words_in_sentence


def test_r1_palavra_de_tamanho_2_isolada_e_mantida():
    assert words_in_sentence("ab") == "ab"


def test_r1_duas_palavras_de_tamanho_2_sao_mantidas():
    assert words_in_sentence("ab cd") == "ab cd"




def test_r1_palavra_de_tamanho_2_com_palavra_de_tamanho_1_ao_redor():
    assert words_in_sentence("a ab b") == "ab"


def test_r1_palavra_de_tamanho_3_nao_e_afetada_pelo_limite_2():
    # 3 é primo e deve ser mantida; garante que o caminho de flg==0 funciona
    assert words_in_sentence("abc") == "abc"


def test_r1_tamanho_2_e_incluido_mas_tamanho_4_nao():
    assert words_in_sentence("ab abcd") == "ab"


def test_r1_palavra_de_tamanho_2_com_digitos():
    assert words_in_sentence("a1") == "a1"


@pytest.mark.parametrize("palavra", ["ab", "xy", "zz", "q!"])
def test_r1_qualquer_palavra_de_tamanho_2_e_mantida(palavra):
    assert words_in_sentence(palavra) == palavra


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import words_in_sentence


def test_r1_palavra_de_tamanho_2_entre_descartes_mantida_com_primo_depois():
    assert words_in_sentence("four ab six") == "ab six"


def test_r1_palavra_de_tamanho_2_no_fim_apos_descarte():
    assert words_in_sentence("four ab") == "ab"


def test_r1_palavra_de_tamanho_3_nao_depende_do_limite_2():
    assert words_in_sentence("six") == "six"


def test_r1_palavra_de_tamanho_2_seguida_de_tamanho_3():
    assert words_in_sentence("ab six") == "ab six"


def test_r1_palavra_de_tamanho_2_precedida_de_tamanho_3():
    assert words_in_sentence("six ab") == "six ab"


@pytest.mark.parametrize("palavra", ["ab", "xy", "zz", "q!"])
def test_r1_palavra_de_tamanho_2_mantida_em_lista_com_compostos(palavra):
    assert words_in_sentence(f"four {palavra} nine") == palavra
