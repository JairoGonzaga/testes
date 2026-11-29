import pytest
from alvo import words_in_sentence


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_this_is_a_test():
    # "This"(4), "is"(2), "a"(1), "test"(4) -> só "is" tem comprimento primo
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_lets_go_for_swimming():
    # "lets"(4), "go"(2), "for"(3), "swimming"(8) -> "go" e "for" são primos
    assert words_in_sentence("lets go for swimming") == "go for"


# ---------------------------------------------------------------------------
# R1 - Caminho: if len(word) == 1 (flg = 1 -> palavra descartada)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_um_caractere_e_descartada():
    assert words_in_sentence("a") == ""


def test_r1_palavra_de_um_caractere_descartada_entre_primos():
    assert words_in_sentence("a is b go") == "is go"


# ---------------------------------------------------------------------------
# R1 - Caminho: len(word) == 2 é sempre aceito (condição especial do if final)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_dois_caracteres_e_aceita():
    assert words_in_sentence("ab") == "ab"




# ---------------------------------------------------------------------------
# R1 - Caminho: laço for i in range(2, len(word)) com len(word) % i == 0
# Comprimentos 3 e 4: testam o limite do laço (range sem o último valor)
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tres_caracteres_primo_e_aceita():
    # len=3: range(2,3) testa i=2 -> 3%2 != 0 -> flg=0 -> aceita
    assert words_in_sentence("abc") == "abc"


def test_r1_palavra_de_quatro_caracteres_composto_e_descartada():
    # len=4: range(2,4) testa i=2 -> 4%2 == 0 -> flg=1 -> descartada
    assert words_in_sentence("abcd") == ""


def test_r1_palavra_de_cinco_caracteres_primo_e_aceita():
    # len=5: range(2,5) testa 2,3,4 -> nenhum divide 5 -> aceita
    assert words_in_sentence("abcde") == "abcde"


def test_r1_palavra_de_seis_caracteres_composto_e_descartada():
    # len=6: i=2 divide 6 -> descartada
    assert words_in_sentence("abcdef") == ""


def test_r1_palavra_de_sete_caracteres_primo_e_aceita():
    assert words_in_sentence("abcdefg") == "abcdefg"


def test_r1_palavra_de_nove_caracteres_composto_e_descartada():
    # len=9: i=3 divide 9 -> descartada (divisor ímpar não-trivial)
    assert words_in_sentence("abcdefghi") == ""


def test_r1_palavra_de_onze_caracteres_primo_e_aceita():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


# ---------------------------------------------------------------------------
# R1 - Caminho: flg == 0 (aceita) vs flg == 1 (descarta) com lista mista
# ---------------------------------------------------------------------------

def test_r1_mistura_primos_e_compostos_preserva_apenas_primos():
    # "This"(4) x, "is"(2) ok, "a"(1) x, "test"(4) x
    assert words_in_sentence("This is a test") == "is"


def test_r1_todas_palavras_compostas_retorna_string_vazia():
    # 4, 6, 8, 9 -> todas compostas e nenhuma de comprimento 2
    assert words_in_sentence("abcd abcdef abcdefgh abcdefghi") == ""


def test_r1_todas_palavras_primas_sao_mantidas():
    # 2, 3, 5, 7 -> todas primas
    assert words_in_sentence("ab abc abcde abcdefg") == "ab abc abcde abcdefg"


# ---------------------------------------------------------------------------
# R1 - Caminho: ordem original é preservada (new_lst.append sequencial)
# ---------------------------------------------------------------------------

def test_r1_ordem_original_das_palavras_e_preservada():
    assert words_in_sentence("go for ab abc") == "go for ab abc"


def test_r1_ordem_invertida_em_relacao_a_entrada_nao_ocorre():
    assert words_in_sentence("abc ab") == "abc ab"


# ---------------------------------------------------------------------------
# R1 - Caminho: sentença de uma única palavra
# ---------------------------------------------------------------------------



def test_r1_uma_palavra_composta_retorna_vazio():
    assert words_in_sentence("lets") == ""


# ---------------------------------------------------------------------------
# R1 - Caminho: split() com múltiplos espaços / espaços nas extremidades
# (comportamento atual: str.split() sem argumento normaliza espaços)
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_entre_palavras_sao_normalizados():
    assert words_in_sentence("is    go") == "is go"


def test_r1_espacos_nas_extremidades_sao_ignorados():
    assert words_in_sentence("   is go   ") == "is go"


# ---------------------------------------------------------------------------
# R1 - Entradas limite de tamanho (Constraints: 1 <= len(sentence) <= 100)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_sentenca_de_um_caractere():
    assert words_in_sentence("x") == ""


def test_r1_limite_superior_sentenca_de_cem_caracteres_com_primos():
    # 100 caracteres: palavras de 2 letras separadas por espaço (34 palavras = 101 chars),
    # usamos 33 palavras "ab" + espaços = 33*2 + 32 = 98 chars, cabe no limite.
    sentence = " ".join(["ab"] * 33)
    assert len(sentence) <= 100
    assert words_in_sentence(sentence) == sentence


def test_r1_limite_superior_sentenca_de_cem_caracteres_sem_primos():
    # Palavras de 4 letras (compostas) ocupando o limite de 100 caracteres
    sentence = " ".join(["abcd"] * 20)  # 20*4 + 19 = 99 chars
    assert len(sentence) <= 100
    assert words_in_sentence(sentence) == ""


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / fora do contrato (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    # Fora do Constraint (len >= 1), mas o código atual retorna ""
    assert words_in_sentence("") == ""


def test_r1_apenas_espacos_retorna_string_vazia():
    assert words_in_sentence("     ") == ""


def test_r1_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(None)


def test_r1_entrada_nao_string_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        words_in_sentence(123)


def test_r1_lista_de_palavras_levanta_attribute_error():
    # list não possui .split()
    with pytest.raises(AttributeError):
        words_in_sentence(["is", "go"])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import words_in_sentence


def test_r1_palavra_de_dois_caracteres_aceita_mesmo_com_vizinhos_compostos():
    # "ab" (2) deve ser aceita; "abcd" (4) descartada
    assert words_in_sentence("abcd ab abcd") == "ab"


def test_r1_palavra_de_dois_caracteres_isolada_e_aceita():
    assert words_in_sentence("zz") == "zz"


def test_r1_palavra_de_dois_caracteres_nao_e_aceita_por_outro_motivo_de_comprimento_tres():
    # "abc" (3, primo) aceita; "ab" (2) aceita; garante que a exceção de 2 não
    # depende do valor 3 do laço
    assert words_in_sentence("ab abc") == "ab abc"


def test_r1_comprimento_dois_com_comprimento_tres_adjacente_mantem_ambos():
    assert words_in_sentence("is the") == "is the"


def test_r1_somente_palavras_de_dois_caracteres_todas_mantidas():
    assert words_in_sentence("ab cd ef gh") == "ab cd ef gh"


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import words_in_sentence

# Nenhum teste adicional: a mutação "linha 31: 2 → 3" é equivalente ao original
# para todas as entradas, pois nunca existe palavra com flg == 1 e len == 2 ou 3.
