def is_odd(n: int) -> bool:
    def is_odd(n: int) -> bool:
        """
        Retorna True se n for ímpar, False se for par.

        Args:
            n (int): número inteiro a ser verificado.

        Raises:
            TypeError: se n não for um número inteiro.

        Returns:
            bool: True para ímpar, False para par.
        """
        if not isinstance(n, int):
            raise TypeError("n deve ser um número inteiro")
        return n % 2 != 0


    def is_number_odd(number):
        if type(number) != int:
            raise ValueError("Não é um número inteiro")
        if number % 2 ==0:
            return False
        else:
            return True

    if __name__ == "__main__":
        try:
            numero = int(input("Digite um número inteiro: "))
            resultado = is_odd(numero)
            print(f"O número {numero} é {'ímpar' if resultado else 'par'}")
        except ValueError:
            print("Erro: Por favor digite um número inteiro válido")
        except TypeError as e:
            print(f"Erro: {e}")
    if not isinstance(n, int):
        raise TypeError("n deve ser um número inteiro")
    return n % 2 != 0


def is_number_odd(number):
    if type(number) != int:
        raise ValueError("Não é um número inteiro")
    if number % 2 ==0:
        return False
    else:
        return True
