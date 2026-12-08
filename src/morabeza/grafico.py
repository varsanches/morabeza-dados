from morabeza import segmentacao as seg
import pandas as pd

v = pd.read_csv("data/tabelas/vendas.csv", parse_dates=["data"])
c = pd.read_csv("data/tabelas/clientes.csv")
rfm = seg.calcular_rfm(v, c)
coords, var = seg.pca_2d(rfm)
seg.grafico_segmentos(coords, seg.segmentar(rfm, 3), "segmentos.png")
print("variância explicada:", var)