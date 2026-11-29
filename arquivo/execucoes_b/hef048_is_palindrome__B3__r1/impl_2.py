def is_palindrome(text: str):
    # Estratégia alternativa: comparação por índices dos dois extremos,
    # avançando um para dentro a cada passo, em vez de inverter a string.
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True
