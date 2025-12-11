from atividade_testes.identifier import identifier_is_valid


def test_identifier_must_return_valid():
    string_to_test = "Ab123"

    result = identifier_is_valid(string_to_test)
    assert result == "identificador valido"


def test_identifier_invalid_len_lower_then_1():
    string_to_test = ""

    result = identifier_is_valid(string_to_test)
    assert result == "identificador invalido, Tamanho errado do identificador"


def test_identifier_invalid_len_bigger_then_6():
    string_to_test = "A123456"

    result = identifier_is_valid(string_to_test)
    assert result == "identificador invalido, Tamanho errado do identificador"


def test_identifier_invalid_does_not_start_with_alpha():
    string_to_test = "123456"

    result = identifier_is_valid(string_to_test)
    assert result == "identificador invalido, identificador não começa com letra"


def test_identifier_invalid_not_alpha_or_num():
    string_to_test = "A+-*"

    result = identifier_is_valid(string_to_test)
    assert (
        result
        == "identificador invalido, O identificador não contem apenas numeros ou letras"
    )
