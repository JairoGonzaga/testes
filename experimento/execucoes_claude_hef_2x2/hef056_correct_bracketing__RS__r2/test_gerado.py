import pytest

from alvo import correct_bracketing


# R1 - Exemplos da docstring


def test_r1_unico_abre_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_aninhados_balanceados_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing("><<>") is False


# R1 - Caminho: string vazia (laço não executa, depth == 0)


def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# R1 - Caminho: apenas fechamento (depth fica negativo na primeira iteração)


def test_r1_apenas_fechamento_retorna_false():
    assert correct_bracketing(">") is False


def test_r1_multiplos_fechamentos_retornam_false():
    assert correct_bracketing(">>") is False


# R1 - Limite do if depth < 0: depth == 0 não dispara o retorno antecipado


def test_r1_depth_zero_no_meio_continua_e_retorna_true():
    # Após "<>" depth volta a 0 e a execução continua até o fim
    assert correct_bracketing("<><>") is True


def test_r1_depth_zero_no_meio_seguido_de_fechamento_retorna_false():
    # depth chega a 0, depois fica -1: deve retornar False antecipadamente
    assert correct_bracketing("<>>") is False


def test_r1_depth_um_negativo_exatamente_no_limite_retorna_false():
    # Primeiro caractere que leva depth a -1
    assert correct_bracketing("<>>") is False


# R1 - Limite do return depth == 0: sobra de aberturas


def test_r1_uma_abertura_sobrando_retorna_false():
    assert correct_bracketing("<<>") is False


def test_r1_varias_aberturas_sobrando_retornam_false():
    assert correct_bracketing("<<<") is False


def test_r1_abertura_sobrando_apos_par_valido_retorna_false():
    assert correct_bracketing("<><") is False


# R1 - Caminho if b == "<" (ramo verdadeiro) e else (ramo falso)


def test_r1_apenas_caractere_de_abertura_incrementa_depth():
    # Verdadeiro para "<" e falso para ">" são cobertos pelos demais testes;
    # aqui se confirma a contagem em aberturas consecutivas
    assert correct_bracketing("<<<>>>") is True


def test_r1_ramo_else_trata_qualquer_caractere_diferente_de_abre_como_fecha():
    # Caracteres que não são "<" caem no else e decrementam depth
    assert correct_bracketing("a") is False
    assert correct_bracketing("<a>") is True


# R1 - Entradas inválidas / não tratadas explicitamente pela regra


def test_r1_entrada_com_espacos_e_tratada_como_fechamento():
    # Espaço cai no else e decrementa depth
    assert correct_bracketing(" ") is False
    assert correct_bracketing("< >") is True


def test_r1_entrada_nao_string_levanta_erro():
    # Iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        correct_bracketing(123)


# R1 - Sequências mistas maiores


def test_r1_sequencia_longa_balanceada_retorna_true():
    assert correct_bracketing("<" * 50 + ">" * 50) is True


def test_r1_sequencia_longa_desbalanceada_para_fora_retorna_false():
    assert correct_bracketing("<" * 50 + ">" * 49) is False
