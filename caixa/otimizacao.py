import math


def calcular_raizes(A, B):
    """Calcula as duas raízes de V'(x) = 0 para as dimensões A e B."""
    if A <= 0 or B <= 0:
        raise ValueError("A e B devem ser positivos.")

    a = 12
    b = -4 * (A + B)
    c = A * B

    discriminante = b**2 - 4 * a * c
    if discriminante < 0:
        raise ValueError("A equação não possui raízes reais.")

    raiz_discriminante = math.sqrt(discriminante)
    raiz_1 = (-b + raiz_discriminante) / (2 * a)
    raiz_2 = (-b - raiz_discriminante) / (2 * a)
    return raiz_1, raiz_2 


def escolher_x_otimo(A, B):
    """Retorna a raiz de V'(x) = 0 que pertence ao domínio físico da caixa."""
    limite = min(A, B) / 2
    raizes_validas = [
        raiz for raiz in calcular_raizes(A, B) if 0 < raiz < limite
    ]
    if raizes_validas:
        return min(raizes_validas)

    raise ValueError("Nenhuma raiz pertence ao domínio 0 < x < min(A, B) / 2.")


if __name__ == "__main__":
    print("Raízes para A = B = 12:", calcular_raizes(12, 12))
    print("x ótimo para A = B = 12:", escolher_x_otimo(12, 12))