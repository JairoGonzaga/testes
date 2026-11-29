import pytest
from alvo import histogram


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_todas_letras_distintas():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_exemplo_empate_entre_a_e_b():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_exemplo_empate_com_mais_ocorrencias():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_exemplo_unica_letra_mais_frequente():
    assert histogram('b b b b a') == {'b': 4}


def test_r1_exemplo_string_vazia_retorna_dict_vazio():
    assert histogram('') == {}


# ---------------------------------------------------------------------------
# R1 - Caminhos do código (if de t>0, laço de contagem, condição i != '')
# ---------------------------------------------------------------------------

def test_r1_caminho_string_vazia_nao_entra_no_if_t_maior_zero():
    # t permanece 0, o bloco "if t>0" é ignorado
    assert histogram('') == {}


def test_r1_caminho_apenas_espacos_gera_tokens_vazios_ignorados():
    # split(" ") de "   " gera tokens '' que são descartados pela condition i != ''
    assert histogram('   ') == {}








def test_r1_caminho_token_vazio_nao_vira_chave_mesmo_com_mais_repeticoes():
    # Vários tokens vazios não devem superar 'a' nem aparecer como chave
    assert histogram('a   ') == {'a': 1}


def test_r1_caminho_uma_unica_letra():
    assert histogram('a') == {'a': 1}


def test_r1_caminho_letra_repetida_sem_separador_nao_e_contada_como_repeticao():
    # 'aa' é um único token, não duas ocorrências de 'a'
    assert histogram('aa') == {'aa': 1}


def test_r1_caminho_case_sensitive_letras_maiusculas_sao_distintas():
    assert histogram('a A a') == {'a': 2}


def test_r1_caminho_tokens_multicaracteres_sao_tratados_como_palavras():
    assert histogram('ab ab cd') == {'ab': 2}


# ---------------------------------------------------------------------------
# R1 - Limites da comparação list1.count(i) > t (t inicia em 0)
# ---------------------------------------------------------------------------

def test_r1_limite_contagem_igual_a_um_inicializa_t():
    # count == 1 > 0 -> t passa a 1
    assert histogram('x') == {'x': 1}


def test_r1_limite_contagem_igual_ao_maximo_atual_nao_substitui_mas_e_incluida():
    # Todas com a mesma contagem máxima devem ser incluídas
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_limite_maximo_estritamente_maior_substitui_candidatos_anteriores():
    assert histogram('a b b') == {'b': 2}


def test_r1_limite_dois_empates_com_maximo_intermediario():
    # a=1, b=2, c=2 -> apenas b e c
    assert histogram('a b c b c') == {'b': 2, 'c': 2}


def test_r1_limite_empate_de_tres_letras():
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_limite_ordem_de_chegada_do_maximo_nao_importa():
    assert histogram('b b a a c') == {'b': 2, 'a': 2}


def test_r1_limite_maximo_no_final_da_lista():
    assert histogram('a b c c') == {'c': 2}


def test_r1_limite_maximo_no_inicio_da_lista():
    assert histogram('c c a b') == {'c': 2}


# ---------------------------------------------------------------------------
# R1 - Comportamento com 'if i' ausente e atribuição dict1[i] = t
# ---------------------------------------------------------------------------

def test_r1_atribuicao_todas_as_chaves_recebem_o_mesmo_valor_t():
    resultado = histogram('a a b b c c')
    assert resultado == {'a': 2, 'b': 2, 'c': 2}
    assert set(resultado.values()) == {2}


def test_r1_retorno_e_dicionario():
    assert isinstance(histogram('a b'), dict)


def test_r1_retorno_chaves_sao_strings_originais():
    resultado = histogram('a b a')
    assert all(isinstance(k, str) for k in resultado)


def test_r1_retorno_valores_sao_inteiros():
    resultado = histogram('a b a')
    assert all(isinstance(v, int) for v in resultado.values())


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(None)


def test_r1_entrada_invalida_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(123)


def test_r1_entrada_invalida_lista_levanta_type_error_no_split():
    # list não possui split(" ") -> AttributeError
    with pytest.raises(AttributeError):
        histogram(['a', 'b'])


def test_r1_entrada_com_quebra_de_linha_nao_separa_tokens():
    # split(" ") não trata '\n'; 'a\nb' é um único token
    assert histogram('a\nb') == {'a\nb': 1}


def test_r1_entrada_com_tab_nao_separa_tokens():
    assert histogram('a\tb') == {'a\tb': 1}


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import histogram




def test_r1_fronteira_token_vazio_empata_com_letra_e_e_incluido():
    # 'a' aparece 2 vezes; tokens vazios aparecem 2 vezes (espaço inicial + final)
    assert histogram(' a a ') == {'a': 2, '': 2}


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import histogram


def test_r1_fronteira_token_vazio_com_contagem_maior_que_letra_nao_define_t():
    # ['a', '', ''] -> t definido só pela letra (1); '' (2) não é igual a 1
    assert histogram('a  ') == {'a': 1}


def test_r1_fronteira_dois_espacos_sem_letras_retorna_vazio():
    # ['', '', ''] -> sem letras, t = 0, if t > 0 impede saída
    assert histogram('  ') == {}


def test_r1_fronteira_tokens_vazios_iguais_ao_maximo_de_letra_entram_no_dict():
    # ['a', 'a', '', ''] -> t = 2 (letra 'a'); '' tem contagem 2, igual a t, entra
    assert histogram('a a  ') == {'a': 2, '': 2}


def test_r1_fronteira_token_vazio_com_contagem_igual_ao_maximo_detectado_so_pelo_empate():
    # ['x', 'y', '', ''] -> t = 1 (x e y); '' tem contagem 2 > 1, não entra
    assert histogram('x y  ') == {'x': 1, 'y': 1}


def test_r1_fronteira_token_vazio_nao_redefine_maximo_de_letra_menor():
    # ['b', 'b', 'b', '', ''] -> t = 3; '' com contagem 2 não entra
    assert histogram('b b b  ') == {'b': 3}


def test_r1_fronteira_token_vazio_com_contagem_igual_a_letra_unica_entra():
    # ['x', '', ''] -> t = 1 (x); '' tem contagem 2, não é igual a 1
    assert histogram('x  ') == {'x': 1}
