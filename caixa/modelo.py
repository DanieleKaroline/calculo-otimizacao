import numpy as np
import sympy as sp

def volume(x, A, B):
    """Calcula o volume da caixa aberta em função de x, A e B."""
    return (A - 2*x) * (B - 2*x) * x

def derivada_volume(x, A, B):
    """Calcula a derivada do volume da caixa aberta em função de x, A e B."""
    return sp.diff(volume(x, A, B), x)

def derivada2(x, A, B):
    """Calcula a segunda derivada do volume da caixa aberta em função de x, A e B."""
    return sp.diff(derivada_volume(x, A, B), x)