# Otimização da caixa aberta

Código que acompanha o artigo **"Otimização de Volume e Aproveitamento de Material em Embalagens via Cálculo Diferencial"** (UFFS, Ciência da Computação, Seminários de Cálculo I).

## O problema

Uma chapa retangular de lados `A` e `B` (em cm) tem um quadrado de lado `x` recortado em cada canto. As abas são dobradas e formam uma caixa aberta. Qual `x` dá o maior volume?

- Volume: `V(x) = x(A − 2x)(B − 2x)`, com `0 < x < min(A, B)/2`
- Primeira derivada: `V'(x) = 12x² − 4(A + B)x + AB`
- Segunda derivada: `V''(x) = 24x − 4(A + B)`
- Corte ótimo: `x* = [(A + B) − √(A² − AB + B²)] / 6`

## Como o código confere o resultado

1. As raízes de `V'(x) = 0` são calculadas de três formas: pela fórmula de Bhaskara, com `numpy.roots` e com `sympy.solve` (simbólico, com `A` e `B` como letras).
2. O máximo também é procurado **sem derivadas**, calculando `V` em 1.000.000 de pontos igualmente espaçados dentro do intervalo aberto `(0, min(A, B)/2)`.
3. São verificados: `|V'(x*)|` perto de zero, `V''(x*) < 0` e a segunda raiz `x₂` fora do domínio.

As três formas de achar as raízes resolvem a mesma equação, então só conferem a álgebra. A busca direta confirma que `x*` é o máximo, mas usa a mesma fórmula de `V`, então não testa se o modelo da caixa está certo.

## Resultados esperados

| Chapa (cm) | x* (cm) | V* (cm³) | V''(x*) |
|---|---|---|---|
| 12 × 12 | 2,0000 | 128,00 | −48,00 |
| 30 × 20 | 3,9237 | 1056,31 | −105,83 |
| 50 × 10 | 2,3624 | 564,23 | −183,30 |

## Como usar

Foi usado **Python 3.13.7**. Dependências em `requirements.txt` (NumPy ≥ 1.26, SymPy ≥ 1.12, Matplotlib ≥ 3.8 e pytest ≥ 8.0).

```bash
python -m pip install -r requirements.txt   # instalar
python main.py                              # relatório com as três chapas
python figuras_derivadas.py                 # gera figura1.pdf e figura1.png
pytest                                      # roda os testes
```

## Arquivos

- `modelo.py`: `V(x)`, `V'(x)` e `V''(x)`.
- `otimizacao.py`: as três formas de achar as raízes, a busca direta e as verificações.
- `main.py`: imprime o relatório das chapas testadas.
- `figuras_derivadas.py`: gera a Figura 1 do artigo (`V`, `V'` e `V''` da chapa 30 × 20).
- `test_otimizacao.py`: testes com `pytest`.
- `requirements.txt`: dependências.

## Limitações

O modelo é simples: ignora a espessura da chapa, a colagem das abas e a tampa, e descarta os cantos recortados.

