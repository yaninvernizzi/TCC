import pathlib
import pandas as pd
import py_dss_interface
import numpy as np
from py_dss_toolkit import dss_tools
import os
import time
import matplotlib.pyplot as plt
import path
## Algotimo de Perdas Tecnicas/Não tecnicas
#settings:
script_path = os.path.dirname(os.path.abspath(__file__))
dss_file_path = pathlib.Path(script_path).joinpath("TCCProject","../circuito_tcc_ts","Master.dss")
dss = py_dss_interface.DSS()
dss_tools.update_dss(dss)
#Solucion:
dss.text(f"compile [{dss_file_path.name}]")
a = True
med_ref = 261.1198
i=0
#Armazenador
erros = []
iteracoes = []
#Quantidade de iterações estipulada inicialmente
#Tempo de inicio do algoritmo de perdas:
start_time = time.time()
while a == True:
    i+=1
    dss.loads.first()
    dss.solution.solve()
    med_now = dss.meters.register_values[0]
    losses = dss.meters.register_values[12]
    delta_med = (med_ref-med_now)/med_ref
    erro_percentual = abs(delta_med)*100
    erros.append(erro_percentual)
    iteracoes.append(i)
    dss.meters.reset()
    if erro_percentual <= 0.001:
        break
    else:
        for j in range(dss.loads.count):
            dss.loads._kw_write(dss.loads.kw * (1 + delta_med))
            dss.loads.next()
end_time = time.time()
total_time =  end_time - start_time
print(f"Valor de referencia:{med_ref:.4f} kwh\nValor medido(ultima iteração):{med_now:.4f} kwh\nPerdas:{losses:.4f} kwh\nQtd iterações:{i}\nPercentual de erro:{delta_med*100:.4f}%\nTempo de simulação:{total_time:.4f}s")
# gráfico
plt.figure()
plt.plot(iteracoes, erros, marker='o')
plt.xlabel("Iterações")
plt.ylabel("Erro percentual (%)")
plt.title("Convergência do Algoritmo")
plt.grid()
plt.show()