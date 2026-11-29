# Exemplos resolvidos à mão:
# "Hi, my name is John" -> separadores: ", " e " " -> ["Hi", "my", "name", "is", "John"]
# "One, two, three, four, five, six" -> ["One", "two", "three", "four", "five", "six"]
# "a,b c" -> separadores: "," e " " -> ["a", "b", "c"]
# "" -> nenhuma palavra -> []

import re


def words_string(s):
    """
    You will be given a string of words separated by commas or spaces. Your task is
    to split the string into words and return an array of the words.

    For example:
    words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]
    """
    # Divide por vírgulas e/ou espaços, descartando fragmentos vazios
    return [w for w in re.split(r"[,\s]+", s) if w]


# Conferência dos exemplos resolvidos à mão:
assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
assert words_string("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]
assert words_string("a,b c") == ["a", "b", "c"]
assert words_string("") == []
