def decimal_to_binary(decimal):
    # Exemplos resolvidos à mão:
    # 15 -> binário 1111 -> "db1111db"
    # 32 -> binário 100000 -> "db100000db"
    # 0  -> binário 0 -> "db0db"
    # 5  -> binário 101 -> "db101db"
    return "db" + bin(decimal)[2:] + "db"
