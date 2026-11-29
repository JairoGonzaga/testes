import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos


def test_r1_exemplo_string_vazia():
    # Caminho: if s == "" -> return 0
    assert digitSum("") == 0


def test_r1_exemplo_abAB():
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd():
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE():
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld():
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa():
    assert digitSum("aAaaaXa") == 153


# R1 — Caminho do if (s == "") e do retorno da soma (sem maiúsculas)


def test_r1_sem_maiusculas_retorna_zero():
    # Caminho: laço executado, nenhum char satisfaz isupper() -> soma 0
    assert digitSum("abcdef") == 0


def test_r1_somente_minusculas_e_digitos_retorna_zero():
    assert digitSum("abc123xyz") == 0


def test_r1_somente_espacos_e_simbolos_retorna_zero():
    assert digitSum("   !@#$%") == 0


def test_r1_string_nao_vazia_com_um_espaco_retorna_zero():
    # Limite: menor entrada não vazia -> ramo do if não é tomado
    assert digitSum(" ") == 0


# R1 — Um único caractere (limites do isupper)


def test_r1_unico_maiusculo_A():
    assert digitSum("A") == ord("A") == 65


def test_r1_unico_maiusculo_Z():
    # Limite superior do intervalo A-Z
    assert digitSum("Z") == ord("Z") == 90


def test_r1_unico_minusculo_a():
    # Limite inferior logo acima de Z/@ -> não é maiúsculo
    assert digitSum("a") == 0


def test_r1_unico_minusculo_z():
    assert digitSum("z") == 0


def test_r1_unico_arroba_nao_maiuscula():
    # ord('@') == 64, imediatamente abaixo de 'A' (65)
    assert digitSum("@") == 0


def test_r1_unico_colchete_nao_maiuscula():
    # ord('[') == 91, imediatamente acima de 'Z' (90)
    assert digitSum("[") == 0


def test_r1_unico_digito_zero():
    assert digitSum("0") == 0


def test_r1_unico_digito_nove():
    assert digitSum("9") == 0


# R1 — Limites dos dois lados da comparação de maiúsculas em mistura


def test_r1_fronteira_inferior_intervalo_maiusculas():
    # 'A' é incluído; '@' (anterior) é excluído
    assert digitSum("@A") == 65


def test_r1_fronteira_superior_intervalo_maiusculas():
    # 'Z' é incluído; '[' (posterior) é excluído
    assert digitSum("Z[") == 90


def test_r1_fronteira_minusculas_adjacentes_excluidas():
    # '`' (antes de 'a') e '{' (depois de 'z') não somam
    assert digitSum("`{") == 0


def test_r1_intervalo_completo_maiusculas():
    expected = sum(ord(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    assert digitSum("ABCDEFGHIJKLMNOPQRSTUVWXYZ") == expected == 2015


def test_r1_maiusculas_repetidas_somam_todas():
    assert digitSum("AAAA") == 4 * 65 == 260


def test_r1_maiusculas_com_intercalacao_de_outros_caracteres():
    assert digitSum("a1B2c3D") == ord("B") + ord("D") == 66 + 68 == 134


def test_r1_maiusculas_no_inicio_e_no_fim():
    assert digitSum("Ab Cd E") == 65 + 67 + 69 == 201


# R1 — Caracteres não ASCII (comportamento atual: isupper() reconhece Unicode)


def test_r1_maiuscula_acentuada_e_somada_pelo_ord():
    # 'É' (U+00C9) é maiúscula em Unicode; o código a soma com ord()
    assert digitSum("É") == ord("É") == 201


def test_r1_maiuscula_acentuada_misturada():
    assert digitSum("aÉb") == 201


def test_r1_minuscula_acentuada_nao_somada():
    assert digitSum("é") == 0


def test_r1_maiuscula_grega():
    # 'Ω' (U+03A9) é maiúscula
    assert digitSum("Ω") == ord("Ω") == 937


# R1 — Entradas inválidas (comportamento atual do código)


def test_r1_entrada_none_levanta_type_error():
    # None == "" é False; iterar None levanta TypeError
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(123)




def test_r1_entrada_bytes_levanta_type_error():
    # Iterar bytes gera inteiros; int não possui isupper()
    with pytest.raises(AttributeError):
        digitSum(b"AB")


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import digitSum


# R1 — Entrada literal "XXXX" (valor que não deve ser tratado como caso especial)


def test_r1_entrada_XXXX_soma_ascii_maiusculas():
    # Código atual: 'X' (88) x 4 = 352
    assert digitSum("XXXX") == 352


def test_r1_entrada_XXXX_com_prefixo_minusculo():
    assert digitSum("aXXXX") == 352


def test_r1_entrada_XXXX_com_sufixo_minusculo():
    assert digitSum("XXXXa") == 352


def test_r1_entrada_XXX_sem_quarto_caractere():
    # Vizinha de "XXXX": três X não devem ser confundidos com o caso especial
    assert digitSum("XXX") == 264


def test_r1_entrada_XXXXX_cinco_caracteres():
    # Vizinha de "XXXX": cinco X somam 440
    assert digitSum("XXXXX") == 440
