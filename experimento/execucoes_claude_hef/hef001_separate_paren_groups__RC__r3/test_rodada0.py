import pytest
from alvo import separate_paren_groups


# R1 - Exemplo da docstring
def test_r1_exemplo_da_docstring():
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


# R1 - Caminho: string vazia (laço não executa, retorna lista vazia)
def test_r1_string_vazia_retorna_lista_vazia():
    assert separate_paren_groups('') == []


# R1 - Caminho: apenas espaços (são ignorados, nenhum grupo)
def test_r1_somente_espacos_retorna_lista_vazia():
    assert separate_paren_groups('     ') == []


# R1 - Caminho: um único par de parênteses (depth vai a 1 e volta a 0)
def test_r1_um_unico_par():
    assert separate_paren_groups('()') == ['()']


# R1 - Caminho: um único par com espaços internos e externos
def test_r1_um_par_com_espacos():
    assert separate_paren_groups('  (  )  ') == ['()']


# R1 - Caminho: grupo aninhado de profundidade 2 (depth nunca zera no meio)
def test_r1_grupo_aninhado_profundidade_dois():
    assert separate_paren_groups('(())') == ['(())']


# R1 - Caminho: grupo aninhado de profundidade 3
def test_r1_grupo_aninhado_profundidade_tres():
    assert separate_paren_groups('((()))') == ['((()))']


# R1 - Caminho: grupos consecutivos sem espaço
def test_r1_grupos_consecutivos_sem_espaco():
    assert separate_paren_groups('()()') == ['()', '()']


# R1 - Caminho: grupos consecutivos com espaço entre eles
def test_r1_grupos_consecutivos_com_espaco():
    assert separate_paren_groups('() ()') == ['()', '()']


# R1 - Caminho: múltiplos grupos com profundidades diferentes
def test_r1_multiplos_grupos_profundidades_diferentes():
    assert separate_paren_groups('(()) () ((()))') == ['(())', '()', '((()))']


# R1 - Caminho: espaços dentro de um grupo são removidos do resultado
def test_r1_espacos_internos_sao_removidos_do_resultado():
    assert separate_paren_groups('( ( ) )') == ['(())']


# R1 - Caminho: tabs e quebras de linha NÃO são ignorados pelo código atual
# (só o caractere ' ' é tratado como ignorado; qualquer outro não-parêntese também é ignorado)
def test_r1_outros_caracteres_nao_parenteses_sao_ignorados():
    assert separate_paren_groups('(a)(b)') == ['()', '()']


# R1 - Caminho: grupo que não fecha (depth nunca volta a 0) não é emitido
def test_r1_grupo_nao_fechado_nao_e_emitido():
    assert separate_paren_groups('(()') == []


# R1 - Caminho: grupo não fechado após um grupo válido
def test_r1_grupo_valido_seguido_de_nao_fechado():
    assert separate_paren_groups('() (()') == ['()']


# R1 - Caminho: fechamento sem abertura faz depth ficar negativo e nunca mais é 0
def test_r1_fechamento_sem_abertura_depth_negativo():
    assert separate_paren_groups(')') == []


# R1 - Caminho: fechamento sem abertura seguido de grupo válido
# depth vai a -1 e não volta a 0 no caso ')()': o grupo '()' não é emitido
def test_r1_fechamento_extra_antes_de_grupo_valido():
    assert separate_paren_groups(')()') == []


# R1 - Caminho: abertura excedente após grupo fechado
def test_r1_abertura_sem_fechamento_apos_grupo_valido():
    assert separate_paren_groups('()(') == ['()']


# R1 - Limite: depth exatamente 0 após fechamento dispara emissão (lado igual a 0)
def test_r1_limite_depth_zero_dispara_emissao():
    assert separate_paren_groups('()') == ['()']


# R1 - Limite: depth 1 após fechamento NÃO dispara emissão (lado diferente de 0)
def test_r1_limite_depth_um_nao_dispara_emissao():
    assert separate_paren_groups('(()') == []


# R1 - Limite: depth -1 após fechamento NÃO dispara emissão (lado negativo)
def test_r1_limite_depth_menos_um_nao_dispara_emissao():
    assert separate_paren_groups(')(') == []


# R1 - Entrada inválida: None não é tratado pela função (lança TypeError ao iterar)
def test_r1_entrada_none_lanca_type_error():
    with pytest.raises(TypeError):
        separate_paren_groups(None)


# R1 - Retorno: o tipo de retorno é sempre list
def test_r1_retorno_e_lista():
    assert isinstance(separate_paren_groups('()'), list)


# R1 - Retorno: cada elemento é str
def test_r1_elementos_do_retorno_sao_str():
    resultado = separate_paren_groups('(()) ()')
    assert all(isinstance(g, str) for g in resultado)


# R1 - Retorno: grupos são independentes (clear() não corrompe resultados já adicionados)
def test_r1_grupos_retornados_sao_independentes():
    assert separate_paren_groups('(()) ()') == ['(())', '()']
