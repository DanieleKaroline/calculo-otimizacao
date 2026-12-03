def volume(x, A, B):
    """Calcula o volume da caixa aberta em função de x, A e B."""
    return x * (A - 2 * x) * (B - 2 * x)


def derivada_volume(x, A, B):
    """Calcula a derivada do volume da caixa aberta em função de x, A e B."""
    return 12 * x**2 - 4 * (A + B) * x + A * B


def derivada2(x, A, B):
    """Calcula a segunda derivada do volume da caixa aberta em função de x, A e B."""
    return 24 * x - 4 * (A + B)