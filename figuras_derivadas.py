from pathlib import Path

import matplotlib


matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from caixa.modelo import derivada2, derivada_volume, volume
from caixa.otimizacao import resolver_caixa


def gerar_figura():
    A, B = 30, 20
    limite_dominio = min(A, B) / 2
    resultado = resolver_caixa(A, B)
    x_otimo = resultado["x"]
    x = np.linspace(0, 14, 600)

    funcoes = (
        (volume(x, A, B), "Volume V(x)", "V(x) (cm³)"),
        (derivada_volume(x, A, B), "Primeira derivada V'(x)", "V'(x)"),
        (derivada2(x, A, B), "Segunda derivada V''(x)", "V''(x)"),
    )
    figura, eixos = plt.subplots(1, 3, figsize=(15, 4.5))

    for eixo, (valores, titulo, rotulo_y) in zip(eixos, funcoes):
        eixo.axvspan(
            limite_dominio,
            14,
            color="gray",
            alpha=0.25,
            label="fora do domínio",
        )
        eixo.plot(x, valores)
        eixo.axvline(x_otimo, color="tab:red", linestyle="--", label="x*")
        eixo.set_title(titulo)
        eixo.set_xlabel("x (cm)")
        eixo.set_ylabel(rotulo_y)
        eixo.set_xlim(0, 14)
        eixo.grid(True, alpha=0.3)
        eixo.legend()

    figura.tight_layout()
    pasta = Path(__file__).resolve().parent
    figura.savefig(pasta / "figura1.pdf")
    figura.savefig(pasta / "figura1.png", dpi=300)
    plt.close(figura)


if __name__ == "__main__":
    gerar_figura()
