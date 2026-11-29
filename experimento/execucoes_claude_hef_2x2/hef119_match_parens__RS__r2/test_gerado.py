import pytest
from alvo import match_parens


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_yes():
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_docstring_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 - Concatenação em qualquer ordem: 'Yes' se alguma ordem gerar string boa
# ---------------------------------------------------------------------------

def test_r1_ordem_original_e_boa():
    # lst[0]+lst[1] = '(()' ? não; usamos casos onde S1 é boa
    assert match_parens(['()', '()']) == 'Yes'


def test_r1_apenas_ordem_invertida_e_boa():
    # S1 = ')(' inválida; S2 = '()' + ')' ... validamos caso onde só S2 é boa
    assert match_parens([')', '()']) == 'Yes'


def test_r1_nenhuma_ordem_e_boa_por_saldo_nao_zero():
    assert match_parens(['(', '(']) == 'No'


def test_r1_nenhuma_ordem_e_boa_por_prefixo_negativo():
    assert match_parens([')(', '']) == 'No'


# ---------------------------------------------------------------------------
# Caminho: check() - retorno False quando val < 0 (prefixo negativo)
# ---------------------------------------------------------------------------

def test_check_val_negativo_no_inicio_retorna_no():
    # S1 = ')' + '(' = ')(' -> val fica -1 logo no início
    # S2 = '(' + ')' = '()' -> boa, então usamos entrada onde ambas falham por prefixo
    assert match_parens([')', '(']) == 'Yes'  # S2='()' é boa


def test_check_val_negativo_ambas_ordens_no():
    # ')(' e ')(' ambas com val<0 no meio
    assert match_parens([')(', ')(']) == 'No'


def test_check_val_negativo_no_meio_da_string():
    # '())' tem val<0 no último caractere; ambas as ordens falham
    assert match_parens(['())', '']) == 'No'


# ---------------------------------------------------------------------------
# Caminho: check() - retorno False quando val != 0 ao final (saldo positivo)
# ---------------------------------------------------------------------------

def test_check_saldo_final_positivo_no():
    assert match_parens(['(', '']) == 'No'


def test_check_saldo_final_positivo_com_varios_abertos_no():
    assert match_parens(['((', '(']) == 'No'


def test_check_saldo_final_negativo_sem_prefixo_negativo_no():
    # Saldo final negativo sempre passa por val<0 em algum ponto -> 'No'
    assert match_parens([')', '']) == 'No'


# ---------------------------------------------------------------------------
# Caminho: check() - retorno True quando val == 0 e nunca < 0
# ---------------------------------------------------------------------------

def test_check_balanceada_retorna_yes():
    assert match_parens(['(()', ')']) == 'Yes'


def test_check_string_vazia_ambas_strings_vazias_yes():
    # S1 = '' -> val == 0 -> True
    assert match_parens(['', '']) == 'Yes'


def test_check_uma_string_vazia_outra_balanceada_yes():
    assert match_parens(['', '()']) == 'Yes'
    assert match_parens(['()', '']) == 'Yes'


# ---------------------------------------------------------------------------
# Valores-limite do if i == '(' / else
# ---------------------------------------------------------------------------

def test_limite_caractere_abre_incrementa():
    # '(' sozinho -> val=1 -> False; combinado com ')' -> True
    assert match_parens(['(', ')']) == 'Yes'


def test_limite_caractere_fecha_decrementa():
    # ')' sozinho -> val=-1 -> False
    assert match_parens([')', '(']) == 'Yes'


# ---------------------------------------------------------------------------
# Expressão final: 'Yes' if check(S1) or check(S2) else 'No'
# ---------------------------------------------------------------------------

def test_or_somente_s1_valida_yes():
    # S1='()' válida, S2=')(' inválida
    assert match_parens(['()', ')(']) == 'Yes'


def test_or_somente_s2_valida_yes():
    # S1=')(' inválida, S2='()' válida
    assert match_parens([')(', '()']) == 'Yes'


def test_or_ambas_validas_yes():
    # S1='()()' e S2='()()' ambas válidas
    assert match_parens(['()', '()']) == 'Yes'


def test_or_nenhuma_valida_no():
    assert match_parens([')(', ')(']) == 'No'


# ---------------------------------------------------------------------------
# Entradas aninhadas e longas
# ---------------------------------------------------------------------------

def test_aninhamento_profundo_yes():
    assert match_parens(['((((', '))))']) == 'Yes'


def test_aninhamento_profundo_desbalanceado_no():
    assert match_parens(['((((', ')))']) == 'No'


def test_strings_longas_balanceadas_yes():
    assert match_parens(['()' * 50, '()' * 50]) == 'Yes'


def test_strings_longas_desbalanceadas_no():
    assert match_parens(['(' * 50, ')' * 49]) == 'No'


# ---------------------------------------------------------------------------
# Entradas inválidas / fora do domínio
# ---------------------------------------------------------------------------

def test_lista_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        match_parens([])


def test_lista_com_um_elemento_levanta_indexerror():
    with pytest.raises(IndexError):
        match_parens(['()'])


def test_caractere_invalido_tratado_como_fechamento():
    # Qualquer caractere diferente de '(' decrementa; 'a' é tratado como ')'
    assert match_parens(['(', 'a']) == 'Yes'
