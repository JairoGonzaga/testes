def check_if_last_char_is_a_letter(txt):
    # Estratégia alternativa: separar o texto em "palavras" por espaço
    # e verificar se o último segmento (após o último espaço) tem exatamente
    # um caractere alfabético e nenhum outro caractere.
    if not txt:
        return False
    if txt[-1] == " ":
        return False
    last_segment = txt.split(" ")[-1]
    return len(last_segment) == 1 and last_segment.isalpha()
