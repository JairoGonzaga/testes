import pytest
from alvo import match_parens


# R1 — Concatenar as duas strings em alguma ordem; retornar 'Yes' se existir
# uma ordem que produza uma string balanceada, 'No' caso contrário.


def test_r1_exemplo_da_docstring_yes():
    # Exemplo explícito da especificação
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_exemplo_da_docstring_no():
    # Exemplo explícito da especificação
    assert match_parens([')', ')']) == 'No'


def test_r1_ordem_invertida_é_necessaria():
    # '(' + '())' ... só é possível balancear invertendo a ordem
    # ')(' inválido; ')' + '()(' inválido; '()(' + ')' -> '()()' ... usar caso claro:
    # ')' + '(' -> ')(' não serve, mas '(' + ')' -> '()' serve.
    assert match_parens([')', '(']) == 'Yes'


def test_r1_concatenacao_direta_balanceada():
    # '(' + ')' == '()' balanceada na ordem dada
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_nenhuma_ordem_balanceia_por_contagem():
    # Quantidade total de parênteses ímpar nunca pode ser balanceada
    assert match_parens(['(', '(']) == 'No'


def test_r1_ambas_abertas_mais_fechadas_que_abertas_no():
    # Duas fechadas: nenhuma ordem produz string balanceada
    assert match_parens([')', ')']) == 'No'


def test_r1_string_resultante_aninhada_yes():
    # '(()' + ')' -> '(())' balanceada
    assert match_parens(['(()', ')']) == 'Yes'


def test_r1_ordem_correta_entre_duas_strings_yes():
    # '())' + '(' -> '())(' não serve, mas '(' + '())' -> '(())' serve
    assert match_parens(['())', '(']) == 'Yes'


def test_r1_nenhuma_ordem_balanceia_no():
    # Mesmo com contagem par, nenhuma ordem dá string balanceada
    # ')(' + '(' ... usar: '))' + '((' -> ')))(('? Ordem '((' + '))' = '(())' é balanceada,
    # então escolhemos um caso sem solução: ')(' e ')('
    assert match_parens([')(', ')(']) == 'No'


def test_r1_strings_vazias_yes():
    # String vazia é balanceada; concatenação de vazias resulta em balanceada
    assert match_parens(['', '']) == 'Yes'


def test_r1_uma_vazia_e_balanceada_yes():
    assert match_parens(['()', '']) == 'Yes'


def test_r1_uma_vazia_e_desbalanceada_no():
    assert match_parens(['(', '']) == 'No'


def test_r1_retorno_é_string_yes_ou_no():
    # Garante o formato de retorno definido na regra
    assert match_parens(['(', ')']) in ('Yes', 'No')
    assert match_parens([')', ')']) in ('Yes', 'No')
