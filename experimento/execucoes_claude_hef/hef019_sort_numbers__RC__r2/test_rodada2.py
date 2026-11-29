import pytest
from alvo import sort_numbers


# R1 — Ordenação crescente de números por extenso ('zero' a 'nine')

def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordenacao_completa_de_zero_a_nove():
    entrada = 'nine eight seven six five four three two one zero'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_ja_ordenado_permanece_igual():
    assert sort_numbers('zero one two') == 'zero one two'


def test_r1_ordem_invertida_de_dois_elementos():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_elementos_repetidos_sao_mantidos():
    assert sort_numbers('two zero two one') == 'zero one two two'


def test_r1_valor_unico():
    assert sort_numbers('seven') == 'seven'


def test_r1_limite_menor_valor_zero_primeiro():
    assert sort_numbers('one zero') == 'zero one'


def test_r1_limite_maior_valor_nine_por_ultimo():
    assert sort_numbers('nine one') == 'one nine'


def test_r1_todos_os_valores_iguais():
    assert sort_numbers('four four four') == 'four four four'


# R1 — Entradas vazias e espaços (caminho do filtro `if x`)

def test_r1_string_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_apenas_um_espaco_retorna_string_vazia():
    assert sort_numbers(' ') == ''


def test_r1_apenas_multiplos_espacos_retorna_string_vazia():
    assert sort_numbers('     ') == ''


def test_r1_espacos_extras_entre_palavras_sao_ignorados():
    assert sort_numbers('three  one   five') == 'one three five'


def test_r1_espaco_no_inicio_e_no_fim_sao_ignorados():
    assert sort_numbers('  three one five  ') == 'one three five'


def test_r1_espaco_inicial_com_um_unico_elemento():
    assert sort_numbers(' five ') == 'five'


# R1 — Entradas inválidas (código atual levanta KeyError ao consultar value_map)

def test_r1_palavra_invalida_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten five')


def test_r1_digito_numerico_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('1 two')


def test_r1_maiusculas_levantam_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('Three One')


def test_r1_palavra_invalida_isolada_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('eleven')


# R1 — Separador: somente espaço é delimitador (tabs e vírgulas não separam)

def test_r1_tab_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three\tone')


def test_r1_virgula_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three,one')


# R1 — Tipo de retorno

def test_r1_retorno_e_do_tipo_str():
    assert isinstance(sort_numbers('two one'), str)


def test_r1_retorno_vazio_e_do_tipo_str():
    assert isinstance(sort_numbers(''), str)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import sort_numbers


# R1 — 'nine' deve ser ordenado como 9: maior que 'eight' e menor que qualquer valor acima de 9

def test_r1_nine_vem_depois_de_eight():
    assert sort_numbers('nine eight') == 'eight nine'


def test_r1_eight_vem_antes_de_nine_em_ordem_crescente():
    assert sort_numbers('eight nine') == 'eight nine'


def test_r1_nine_vem_depois_de_seven():
    assert sort_numbers('nine seven') == 'seven nine'


def test_r1_nine_vem_depois_de_six():
    assert sort_numbers('nine six') == 'six nine'


def test_r1_nine_vem_depois_de_cinco():
    assert sort_numbers('nine five') == 'five nine'


def test_r1_nine_vem_depois_de_quatro():
    assert sort_numbers('nine four') == 'four nine'


def test_r1_nine_vem_depois_de_tres():
    assert sort_numbers('nine three') == 'three nine'


def test_r1_nine_vem_depois_de_dois():
    assert sort_numbers('nine two') == 'two nine'


def test_r1_nine_vem_depois_de_um():
    assert sort_numbers('nine one') == 'one nine'


def test_r1_nine_vem_depois_de_zero():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_nine_e_eight_com_outros_valores_intermediarios():
    assert sort_numbers('nine seven eight') == 'seven eight nine'


def test_r1_nine_entre_valores_menores_e_eight_no_meio():
    assert sort_numbers('eight nine one') == 'one eight nine'


def test_r1_nine_com_todos_os_outros_digitos_em_ordem_reversa():
    entrada = 'nine eight seven six five four three two one zero'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_nine_com_todos_os_outros_digitos_em_ordem_crescente():
    entrada = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_nine_com_todos_os_outros_digitos_embaralhados():
    entrada = 'five nine zero eight two seven one four six three'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_nine_repetido_fica_depois_de_eight_repetido():
    assert sort_numbers('nine eight nine eight') == 'eight eight nine nine'


def test_r1_nine_repetido_com_valores_menores():
    assert sort_numbers('nine one nine zero') == 'zero one nine nine'


def test_r1_nine_nao_fica_antes_de_eight_com_espacos_extras():
    assert sort_numbers('  nine   eight  ') == 'eight nine'


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import sort_numbers


# R1 — A ordem de saída deve refletir o valor numérico real de cada dígito

VALORES = {
    'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
    'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
}


def _valores_da_saida(saida):
    return [VALORES[p] for p in saida.split(' ') if p]


def test_r1_nine_valor_numerico_menor_que_dez_na_ordenacao_com_todos_os_pares():
    # Para cada dígito d, 'nine' deve ser ordenado de acordo com 9, não com um valor maior
    for outro, valor_outro in VALORES.items():
        if outro == 'nine':
            continue
        resultado = sort_numbers(f'nine {outro}')
        esperado = ' '.join(sorted(['nine', outro], key=lambda p: VALORES[p]))
        assert resultado == esperado, f'falhou para par nine/{outro}'


def test_r1_saida_esta_em_ordem_numerica_crescente_com_todos_os_digitos():
    entrada = 'nine seven zero five eight one six two three four'
    resultado = sort_numbers(entrada)
    valores = _valores_da_saida(resultado)
    assert valores == sorted(valores)


def test_r1_saida_esta_em_ordem_numerica_crescente_com_nine_e_eight_isolados():
    resultado = sort_numbers('nine eight')
    valores = _valores_da_saida(resultado)
    assert valores == [8, 9]


def test_r1_saida_esta_em_ordem_numerica_crescente_com_nine_e_zero_isolados():
    resultado = sort_numbers('nine zero')
    valores = _valores_da_saida(resultado)
    assert valores == [0, 9]


def test_r1_nine_nao_e_maior_que_dez_comparado_a_todos_os_digitos_de_zero_a_eight():
    # Se 'nine' valesse 10, ele estaria após todos os dígitos; aqui verificamos que
    # 'nine' não fica depois de um dígito com valor maior que 9 (inexistente), e
    # que o valor de 'nine' é exatamente 9 pela posição relativa ao maior dígito válido
    entrada = 'eight nine'
    resultado = sort_numbers(entrada)
    assert resultado.split(' ') == ['eight', 'nine']
    assert _valores_da_saida(resultado)[-1] == 9


def test_r1_valor_de_nine_e_exatamente_nove_pela_posicao_relativa_a_oito_e_sete():
    resultado = sort_numbers('nine seven eight')
    assert _valores_da_saida(resultado) == [7, 8, 9]


def test_r1_nine_com_repeticao_mantem_valor_nove_na_saida():
    resultado = sort_numbers('nine nine')
    assert _valores_da_saida(resultado) == [9, 9]


def test_r1_nine_com_repeticao_e_eight_mantem_ordem_numerica():
    resultado = sort_numbers('nine eight nine')
    assert _valores_da_saida(resultado) == [8, 9, 9]
