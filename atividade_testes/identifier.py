class Validation:
    @staticmethod
    def invalid(motivo: str):
        return f"identificador invalido, {motivo}"

    @staticmethod
    def valid():
        return "identificador valido"


def identifier_is_valid(identificador: str):
    if len(identificador) < 1 or len(identificador) > 6:
        return Validation.invalid("Tamanho errado do identificador")

    if not identificador[0].isalpha():
        return Validation.invalid("identificador não começa com letra")

    if not identificador.isalnum():
        return Validation.invalid("O identificador não contem apenas numeros ou letras")

    return Validation.valid()
