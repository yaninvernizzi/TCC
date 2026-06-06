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

dss.loads.first()

def alterar_loadshape(dss,tipo_dia):
    dss.loads.first()
    for _ in range(dss.loads.count):
        #Obterndo loadshape atual
        nome_atual = dss.loads.daily
        if "Dia_Util" in nome_atual:
            novo_nome = nome_atual.replace("Dia_Util",tipo_dia)
        else:
            novo_nome = nome_atual
        dss.loads.daily = novo_nome
        dss.loads.next()
def rodar_fluxo(dss,med_ref):
    i=0
    erros = []
    iteracoes = []

    while True:
        dss.loads.first()
        dss.solution.solve()
        med_now = dss.meters.register_values[0]
        losses = dss.meters.register_values[12]
        delta_med = (med_ref-med_now)/med_ref
        erro_percentual = abs(delta_med)*100
        erros.append(erro_percentual)
        iteracoes.append(i)
        dss.meters.reset()
        #print("med_now:", med_now)
        #print("delta:", delta_med)
        i += 1
        if erro_percentual <= 0.001:
            break
        else:
            for j in range(dss.loads.count):
                dss.loads.kw = (dss.loads.kw * (1 + delta_med))
                dss.loads.next()
    return losses, med_now, i, delta_med, erros, iteracoes
start_time = time.time()
resultados = {}
tipos_dia = {
    "Dia_Util":5,
    "Sabado":1,
    "Domingo":1
}
for tipo,peso in tipos_dia.items():
    #Recompilar a tipologia de dia analisada:
    dss.text(f"compile [{dss_file_path.name}]")
    alterar_loadshape(dss,tipo)
    dss.solution.solve()
    print("Convergiu?", dss.solution.converged)
    gauge_ref = dss.meters.register_values[0]
    dss.meters.reset()
    #Estimando diferença de 5%:
    #med_ref = gauge_ref * 1.05
    if tipo == "Dia_Util":
        med_ref = 261.120
    elif tipo == "Sabado":
        med_ref = 344.4282
    elif tipo == "Domingo":
        med_ref = 344.0002
    perdas, med_now, n_iter, delta_med, erros, iteracoes = rodar_fluxo(dss,med_ref)
    resultados[tipo] = perdas * peso

    print(
        f"Valor de referencia: {med_ref:.4f} kWh\n"
        f"Valor medido (final): {med_now:.4f} kWh\n"
        f"Perdas: {perdas:.4f} kWh\n"
        f"Qtd iterações: {n_iter}\n"
        f"Percentual de erro: {delta_med * 100:.6f}%"
    )
    # 📊 Gráfico de convergência
    #plt.figure()
    #plt.plot(iteracoes, erros, marker='o')
    #plt.xlabel("Iterações")
    #plt.ylabel("Erro percentual (%)")
    #plt.title(f"Convergência - {tipo}")
    #plt.grid()
    #plt.show()

end_time = time.time()
total_time =  end_time - start_time
perdas_semana = sum(resultados.values())
print("\n===== RESULTADO FINAL =====")
print("Tempo Simulação", total_time)
print("Perdas semanais:", perdas_semana)