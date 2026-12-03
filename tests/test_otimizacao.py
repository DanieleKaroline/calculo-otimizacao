import pytest
import sympy as sp

from caixa.modelo import derivada_volume, volume
from caixa.otimizacao import (
    buscar_maximo_direto,
    calcular_raizes_bhaskara,
    calcular_raizes_numpy,
    calcular_raizes_simbolicas,
    resolver_caixa,
)


@pytest.mark.parametrize(
    ("A", "B", "x_esperado", "volume_esperado", "d2_esperado", "x2_esperado"),
    [
        (12, 12, 2, 128, -48, 6),
        (
            30,
            20,
            3.923747814892,
            1056.305895461190,
            -105.830052442584,
            12.742918851774,
        ),
        (
            50,
            10,
            2.362373841740,
            564.225540521209,
            -183.303027798234,
            17.637626158260,
        ),
    ],
)
def test_resultados_e_raizes_no_dominio(
    A, B, x_esperado, volume_esperado, d2_esperado, x2_esperado
):
    resultado = resolver_caixa(A, B)
    limite = min(A, B) / 2
    raizes = calcular_raizes_bhaskara(A, B)

    assert resultado["x"] == pytest.approx(x_esperado, abs=1e-6)
    assert resultado["volume"] == pytest.approx(volume_esperado, abs=1e-6)
    assert resultado["d2"] == pytest.approx(d2_esperado, abs=1e-6)
    assert raizes[1] == pytest.approx(x2_esperado, abs=1e-6)
    assert 0 < raizes[0] < limite
    assert not 0 < raizes[1] < limite
    assert resultado["eh_maximo"]
    assert abs(derivada_volume(resultado["x"], A, B)) <= 1e-12


def test_raizes_numericas_concordam_e_sympy_reproduz_formula():
    A, B = 30, 20
    bhaskara = calcular_raizes_bhaskara(A, B)
    numpy_raizes = calcular_raizes_numpy(A, B)
    raizes_simbolicas, formulas = calcular_raizes_simbolicas()
    simbolos = {
        simbolo.name: simbolo for simbolo in raizes_simbolicas[0].free_symbols
    }
    simbolicas = tuple(
        float(raiz.subs({simbolos["A"]: A, simbolos["B"]: B}))
        for raiz in raizes_simbolicas
    )

    assert tuple(round(raiz, 6) for raiz in bhaskara) == tuple(
        round(raiz, 6) for raiz in numpy_raizes
    )
    assert tuple(round(raiz, 6) for raiz in bhaskara) == tuple(
        round(raiz, 6) for raiz in simbolicas
    )
    assert all(
        sp.simplify(raiz - formula) == 0
        for raiz, formula in zip(raizes_simbolicas, formulas)
    )


@pytest.mark.parametrize("A,B", [(12, 12), (30, 20), (50, 10)])
def test_busca_direta_em_um_milhao_de_pontos(A, B):
    resultado = resolver_caixa(A, B)
    x_busca, volume_busca = buscar_maximo_direto(A, B)

    assert abs(x_busca - resultado["x"]) <= 2.2e-6
    assert volume_busca <= resultado["volume"]
    assert volume_busca == pytest.approx(resultado["volume"], abs=1e-7)


@pytest.mark.parametrize(
    ("x", "volume_esperado", "reducao_esperada", "razao_esperada"),
    [
        (2, 832, 21.2, 0.721),
        (3, 1008, 4.6, 0.595),
        (5, 1000, 5.3, 0.600),
        (6, 864, 18.2, 0.694),
    ],
)
def test_cortes_arbitrarios_na_chapa_30x20(
    x, volume_esperado, reducao_esperada, razao_esperada
):
    volume_maximo = resolver_caixa(30, 20)["volume"]
    volume_corte = volume(x, 30, 20)
    reducao = (1 - volume_corte / volume_maximo) * 100

    assert volume_corte == pytest.approx(volume_esperado, abs=1e-9)
    assert reducao == pytest.approx(reducao_esperada, abs=0.1)
    assert 30 * 20 / volume_corte == pytest.approx(razao_esperada, abs=0.001)


def test_corte_otimo_na_chapa_30x20():
    x_otimo = resolver_caixa(30, 20)["x"]
    volume_maximo = volume(x_otimo, 30, 20)

    assert volume_maximo == pytest.approx(1056.305895, abs=1e-6)
    assert 30 * 20 / volume_maximo == pytest.approx(0.568, abs=0.001)


@pytest.mark.parametrize(("A", "B"), [(20, 30), (10, 50)])
def test_funciona_quando_A_menor_que_B(A, B):
    raizes = calcular_raizes_bhaskara(A, B)
    limite = min(A, B) / 2
    raizes_no_dominio = [raiz for raiz in raizes if 0 < raiz < limite]

    assert len(raizes_no_dominio) == 1
    assert resolver_caixa(A, B)["x"] == pytest.approx(raizes_no_dominio[0])
