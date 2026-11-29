import re


def fix_spaces(text):
    # Estratégia alternativa: uso de expressão regular com substituição por callback.
    # Sequências de espaços são localizadas de uma vez; cada uma é trocada
    # por "-" se tiver mais de 2 espaços, ou por "_" (um por espaço) caso contrário.
    def _replace_run(match):
        run = match.group(0)
        if len(run) > 2:
            return "-"
        return "_" * len(run)

    return re.sub(r" +", _replace_run, text)
