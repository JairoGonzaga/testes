import re


def fix_spaces(text):
    # Estratégia alternativa: uma única passada com expressão regular.
    # Sequências de 3 ou mais espaços viram "-"; espaços isolados ou pares viram "_".
    def _replace_run(match):
        run = match.group(0)
        return "-" if len(run) > 2 else "_" * len(run)

    return re.sub(r" +", _replace_run, text)
