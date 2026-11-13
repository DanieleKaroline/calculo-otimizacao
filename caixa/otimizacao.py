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

def confirmar_maximo(A, B, x):
    """Devolve V''(x) e True se for máximo (V'' < 0)."""
    d2 = 24 * x - 4 * (A + B)
    return d2, d2 < 0


def resolver_caixa(A, B):
    """Resultado completo da otimização para uma chapa A x B."""
    x = escolher_x_otimo(A, B)
    d2, eh_maximo = confirmar_maximo(A, B, x)
    return {
        "x": x,
        "volume": x * (A - 2 * x) * (B - 2 * x),
        "d2": d2,
        "eh_maximo": eh_maximo,
        "base_A": A - 2 * x,
        "base_B": B - 2 * x,
        "altura": x,
    }