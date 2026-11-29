import pytest
from alvo import histogram


# R1 — Caminho: string vazia -> dict vazio (t permanece 0, nenhum retorno interno)
def test_r1_string_vazia_retorna_dict_vazio():
    assert histogram('') == {}


# R1 — Caminho: todas as letras com ocorrência 1 (t=1, todas retornadas)
def test_r1_letras_distintas_todas_com_contagem_um():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


# R1 — Caminho: empate entre duas letras (ambas retornadas)
def test_r1_empate_retorna_todas_as_letras_com_maior_contagem():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


# R1 — Caminho: maior contagem única entre letras de contagens mistas
def test_r1_maior_contagem_unica_com_contagens_mistas():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


# R1 — Caminho: uma única letra com maior contagem
def test_r1_uma_letra_com_maior_contagem():
    assert histogram('b b b b a') == {'b': 4}


# R1 — Caminho: uma única letra sem repetição
def test_r1_uma_unica_letra():
    assert histogram('a') == {'a': 1}


# R1 — Caminho: uma única letra repetida
def test_r1_uma_unica_letra_repetida():
    assert histogram('z z z') == {'z': 3}


# R1 — Caminho: três letras empatadas com maior contagem
def test_r1_tres_letras_empatadas():
    assert histogram('a a b b c c') == {'a': 2, 'b': 2, 'c': 2}


# R1 — Caminho: empate no máximo com letras de contagem menor fora do resultado
def test_r1_empate_no_maximo_exclui_letras_menores():
    assert histogram('a a b b b c') == {'b': 3}


# R1 — Limite: contagem t inicia em 0; `list1.count(i) > t` com contagem 1 > 0 deve ativar
def test_r1_limite_contagem_um_maior_que_zero_ativa_registro():
    assert histogram('x') == {'x': 1}


# R1 — Limite: sequência com espaços extras gera elemento '' que é ignorado pela condição `i!=''`


# R1 — Limite: somente espaços -> todos os elementos são '' -> t=0 -> dict vazio
def test_r1_somente_espacos_retorna_dict_vazio():
    assert histogram('   ') == {}


# R1 — Limite: espaço à esquerda gera elemento '' ignorado


# R1 — Limite: espaço à direita gera elemento '' ignorado


# R1 — Limite: '' combinado com letras não aparece na saída


# R1 — Limite: quando '' seria o mais frequente, ele é ignorado e a letra real é escolhida
def test_r1_vazio_mais_frequente_nao_entra_no_maximo():
    assert histogram('a   b') == {'a': 1, 'b': 1}


# R1 — Caminho: letras com contagens iguais a 2 vs 1 — só as de maior contagem permanecem
def test_r1_somente_maior_contagem_permanece():
    assert histogram('a a b c') == {'a': 2}


# R1 — Caminho: entrada com muitas letras distintas de contagem 1 e uma de contagem maior
def test_r1_muitas_letras_unicas_e_uma_repetida():
    assert histogram('a b c d e f f') == {'f': 2}


# R1 — Caminho: verifica que o valor do dict é o inteiro t (contagem)
def test_r1_valor_do_dict_e_a_contagem_maxima():
    resultado = histogram('p p q q q')
    assert resultado == {'q': 3}
    assert isinstance(resultado['q'], int)


# R1 — Caminho: resultado é um dict (tipo de retorno fixado)
def test_r1_tipo_de_retorno_e_dict():
    assert isinstance(histogram('a b'), dict)


# R1 — Limite: duas letras com contagem 2 e uma com contagem 3 — apenas a de 3
def test_r1_limite_entre_contagens_adjacentes():
    assert histogram('a a b b c c c') == {'c': 3}


# R1 — Entrada inválida: None não é string; `.split` falha com AttributeError
def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(None)


# R1 — Entrada inválida: inteiro não possui `.split`; deve levantar AttributeError
def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(123)


# R1 — Entrada inválida: lista não possui `.split` com argumento de string; levanta AttributeError
def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(['a', 'b'])


# R1 — Limite: quebras de linha não são separadores; a string inteira vira um só elemento
def test_r1_quebra_de_linha_nao_e_separador():
    assert histogram('a\nb') == {'a\nb': 1}


# R1 — Limite: tabulação não é separador; elemento tratado como token único
def test_r1_tabulacao_nao_e_separador():
    assert histogram('a\tb') == {'a\tb': 1}


# R1 — Caso com letras maiúsculas: tratadas como tokens distintos (sem normalização)
def test_r1_maiusculas_sao_tokens_distintos():
    assert histogram('A a A') == {'A': 2}


# R1 — Caso com caracteres não alfabéticos: tratados como tokens normais
def test_r1_caracteres_nao_alfabeticos_sao_tokens():
    assert histogram('1 1 2') == {'1': 2}


# R1 — Caso com palavra multi-caractere: tratada como token único
def test_r1_palavra_multicaractere_e_token_unico():
    assert histogram('ab ab cd') == {'ab': 2}


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import histogram


# R1 — Mutação linha 23 (> → >=): elemento vazio com contagem igual ao máximo atual
# deve continuar sendo ignorado pelo guarda `i!=''`.


# R1 — Mutação linha 23: vazio empatado com letra no máximo não entra no resultado


# R1 — Mutação linha 23: após t ser fixado por uma letra, '' com contagem igual não altera t


# R1 — Mutação linha 23: vazio com contagem maior que a letra não deve definir o máximo
def test_r1_vazio_com_contagem_maior_nao_define_maximo():
    assert histogram('a    ') == {'a': 1}


# R1 — Mutação linha 23: somente vazios com contagem igual ao t inicial (0) -> dict vazio
def test_r1_somente_vazios_com_contagens_iguais_retorna_dict_vazio():
    assert histogram('   ') == {}


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import histogram


# R1 — Mutação linha 23 (> → >=): elemento vazio com contagem maior que todas as letras
# não deve definir o máximo; o resultado depende apenas das letras.


# R1 — Mutação linha 23: '' com contagem igual ao máximo de letras aparece no resultado
# (o guarda i!='' não o impede de entrar na saída quando count == t).
def test_r1_vazio_com_contagem_igual_a_letra_aparece_no_resultado():
    assert histogram('x  x  y') == {'x': 2, '': 2}


# R1 — Mutação linha 23: '' antes da letra de maior contagem não altera o máximo.
def test_r1_vazio_antes_da_letra_de_maior_contagem_nao_altera_maximo():
    assert histogram('  a a') == {'a': 2, '': 2}


# R1 — Mutação linha 23: '' com contagem menor que o máximo de letras é excluído.
