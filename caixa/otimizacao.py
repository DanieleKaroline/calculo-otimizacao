import math

import numpy as np
import sympy as sp

from caixa.modelo import derivada_volume, volume


def _validar_dimensoes(A, B):
    if A <= 0 or B <= 0:
        raise ValueError("A e B devem ser positivos.")


def calcular_raizes_bhaskara(A, B):
    """Calcula as raízes de V'(x) = 0 pela fórmula de Bhaskara."""
    _validar_dimensoes(A, B)
    a = 12
    b = -4 * (A + B)
    c = A * B
    discriminante = b**2 - 4 * a * c
    raiz_discriminante = math.sqrt(discriminante)
    raizes = (
        (-b - raiz_discriminante) / (2 * a),
        (-b + raiz_discriminante) / (2 * a),
    )
    return raizes


def calcular_raizes(A, B):
    """Mantém a interface anterior para calcular as raízes."""
    return calcular_raizes_bhaskara(A, B)


def calcular_raizes_numpy(A, B):
    """Calcula as raízes de V'(x) = 0 com numpy.roots."""
    _validar_dimensoes(A, B)
    raizes = np.roots([12, -4 * (A + B), A * B])
    return tuple(sorted(float(raiz.real) for raiz in raizes))


def calcular_raizes_simbolicas():
    """Resolve V'(x) = 0 com SymPy para A e B simbólicos."""
    A, B, x = sp.symbols("A B x")
    raizes_solve = sp.solve(derivada_volume(x, A, B), x)
    expressao_raiz = sp.sqrt(A**2 - A * B + B**2)
    formulas = (
        (A + B - expressao_raiz) / 6,
        (A + B + expressao_raiz) / 6,
    )
    return tuple(raizes_solve), formulas


def escolher_x_otimo(A, B):
    """Retorna a única raiz de V'(x) dentro do domínio físico aberto."""
    _validar_dimensoes(A, B)
    limite = min(A, B) / 2
    raizes_validas = [
        raiz for raiz in calcular_raizes_bhaskara(A, B) if 0 < raiz < limite
    ]
    if len(raizes_validas) != 1:
        raise ArithmeticError(
            "Esperava exatamente uma raiz no domínio "
            "0 < x < min(A, B) / 2."
        )
    return raizes_validas[0]


def confirmar_maximo(A, B, x):
    """Devolve V''(x) e se a curvatura confirma um máximo local."""
    segunda_derivada = 24 * x - 4 * (A + B)
    return segunda_derivada, segunda_derivada < 0


def buscar_maximo_direto(A, B, numero_pontos=1_000_000):
    """Busca o maior volume em pontos igualmente espaçados no domínio aberto."""
    _validar_dimensoes(A, B)
    if not isinstance(numero_pontos, int) or numero_pontos <= 0:
        raise ValueError("numero_pontos deve ser um inteiro positivo.")

    limite = min(A, B) / 2
    pontos = np.linspace(0, limite, numero_pontos + 2)[1:-1]
    volumes = volume(pontos, A, B)
    indice_maximo = int(np.argmax(volumes))
    return float(pontos[indice_maximo]), float(volumes[indice_maximo])


def resolver_caixa(A, B):
    """Resultado completo da otimização para uma chapa A x B."""
    x = escolher_x_otimo(A, B)
    segunda_derivada, eh_maximo = confirmar_maximo(A, B, x)
    return {
        "x": x,
        "volume": volume(x, A, B),
        "d2": segunda_derivada,
        "eh_maximo": eh_maximo,
        "base_A": A - 2 * x,
        "base_B": B - 2 * x,
        "altura": x,
    }


def imprimir_relatorio():
    """Imprime as verificações numéricas e simbólicas do modelo."""
    raizes_simbolicas, formulas = calcular_raizes_simbolicas()
    diferencas = [
        sp.simplify(raiz - formula)
        for raiz, formula in zip(raizes_simbolicas, formulas)
    ]
    print("Simplify(SymPy - fórmula):", diferencas)

    for A, B in ((12, 12), (30, 20), (50, 10)):
        resultado = resolver_caixa(A, B)
        raizes_bhaskara = calcular_raizes_bhaskara(A, B)
        raizes_numpy = calcular_raizes_numpy(A, B)
        simbolos = {
            simbolo.name: simbolo
            for simbolo in raizes_simbolicas[0].free_symbols
        }
        raizes_sympy = tuple(
            float(raiz.subs({simbolos["A"]: A, simbolos["B"]: B}))
            for raiz in raizes_simbolicas
        )
        x_otimo, x_segundo = raizes_bhaskara
        limite = min(A, B) / 2
        x_busca, volume_busca = buscar_maximo_direto(A, B)
        base_a = resultado["base_A"]
        base_b = resultado["base_B"]
        area_recortada = 4 * resultado["x"] ** 2 / (A * B) * 100

        print(f"\nChapa {A} x {B}")
        print(f"  x* = {resultado['x']:.9f}; V* = {resultado['volume']:.9f}")
        print(
            f"  V''(x*) = {resultado['d2']:.9f}; "
            f"x2 = {x_segundo:.9f}; limite = {limite:.9f}"
        )
        print(
            f"  base = {base_a:.6f} x {base_b:.6f}; "
            f"área recortada = {area_recortada:.3f}%; "
            f"AB/V* = {A * B / resultado['volume']:.6f}"
        )
        print(
            "  Raízes Bhaskara / numpy / SymPy:",
            raizes_bhaskara,
            raizes_numpy,
            raizes_sympy,
        )
        print(
            "  Concordância até 6 casas:",
            all(
                round(raizes_bhaskara[i], 6)
                == round(raizes_metodo[i], 6)
                for raizes_metodo in (raizes_numpy, raizes_sympy)
                for i in range(2)
            ),
        )
        print(
            f"  |V'(x*)| = {abs(derivada_volume(resultado['x'], A, B)):.3e}; "
            f"V''(x*) < 0 = {resultado['d2'] < 0}; "
            f"x2 fora do domínio = {not 0 < x_segundo < limite}"
        )
        print(
            f"  Busca direta: x = {x_busca:.9f}, V = {volume_busca:.9f}; "
            f"|x_busca - x*| = {abs(x_busca - x_otimo):.3e}"
        )

    resultado = resolver_caixa(30, 20)
    print("\nCortes arbitrários na chapa 30 x 20")
    for x in (2, 3, resultado["x"], 5, 6):
        volume_corte = volume(x, 30, 20)
        reducao = (1 - volume_corte / resultado["volume"]) * 100
        reducao_texto = "---" if math.isclose(x, resultado["x"]) else f"{reducao:.1f}%"
        print(
            f"  x = {x:.6f}; V = {volume_corte:.2f}; "
            f"redução = {reducao_texto}; AB/V = {30 * 20 / volume_corte:.3f}"
        )


if __name__ == "__main__":
    imprimir_relatorio()
