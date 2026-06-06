import numpy as np
import matplotlib.pyplot as plt
#Chute inicial:
V_load = 1 +0j
#Erro referencia:
Erro_Ref = 1e-5
#Equação nao linear
i=0
#Armazenadore de valores:
erros = []
iteracoes = []

while True:
    V_load_anterior = V_load
    V_load = 1 - ((0.08529823+1j*0.149036)/np.conj(V_load))
    Erro = np.abs(V_load-V_load_anterior)

    erros.append(Erro)
    iteracoes.append(i)


    if Erro <= Erro_Ref:
        break
    i+=1
print(f"Convergiu em {i} iterações")
print(f"V_load = {V_load}")
print(f"|V| = {np.abs(V_load)}, ângulo = {np.angle(V_load, deg=True)}°")

plt.figure()
plt.plot(iteracoes,erros,marker='o')
plt.xlabel("Iteração")
plt.ylabel("Erro")
plt.title("Convergência do Método Iterativo")
#plt.yscale('log')  # MUITO importante (escala logarítmica)
plt.grid(True)

plt.show()