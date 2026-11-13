import matplotlib.pyplot as plt
import numpy as np

from otimizacao import resolver_caixa


def desenhar_volume(A, B):
    """Desenha o volume da caixa e destaca seu máximo."""
    limite = min(A, B) / 2
    x_valores = np.linspace(0, limite, 300)
    volumes = x_valores * (A - 2 * x_valores) * (B - 2 * x_valores)

    resultado = resolver_caixa(A, B)
    x_otimo = resultado["x"]
    volume_maximo = resultado["volume"]

    fig, ax = plt.subplots()
    ax.plot(x_valores, volumes, label="V(x)")
    ax.plot(x_otimo, volume_maximo, "o", label="máximo")
    ax.axhline(volume_maximo, label="tangente em x*")
    ax.set_title("Volume da caixa")
    ax.set_xlabel("corte x (cm)")
    ax.set_ylabel("volume V (cm³)")
    ax.legend()
    return fig


if __name__ == "__main__":
    desenhar_volume(30, 20)
    plt.show()
