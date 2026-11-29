import re


def fix_spaces(text):
    # Estratégia alternativa: usar expressão regular para localizar runs de espaços
    # e decidir a substituição por run, em vez de iterar caractere a caractere.
    def _replace_run(match):
        run = match.group(0)
        return "-" if len(run) > 2 else "_" * len(run)

    return re.sub(r" +", _replace_run, text)
