def decimal_to_binary(decimal):
    # Estratégia alternativa: construção recursiva dos bits, em vez de format()/bin().
    def _bits(n):
        if n < 2:
            return str(n)
        return _bits(n // 2) + str(n % 2)

    return "db" + _bits(decimal) + "db"
