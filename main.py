import sympy as sp

from caixa.modelo import derivada2, derivada_volume, volume


def main():
    x = sp.symbols("x")
    comprimento = 12
    largura = 12
    altura = 2

    volume_funcao = volume(x, comprimento, largura)
    derivada_funcao = derivada_volume(x, comprimento, largura)
    derivada2_funcao = derivada2(x, comprimento, largura)

    print("Volume em x=2:", volume_funcao.subs(x, altura))
    print("Primeira derivada:", derivada_funcao)
    print("Primeira derivada expandida:", sp.expand(derivada_funcao))
    print("Primeira derivada em x=2:", derivada_funcao.subs(x, altura))
    print("Segunda derivada:", derivada2_funcao)
    print("Segunda derivada em x=2:", derivada2_funcao.subs(x, altura))


if __name__ == "__main__":
    main()