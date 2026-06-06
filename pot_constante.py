import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Definição da potência complexa (constante)
# ==============================
P = 10000  # potência ativa (W)
Q = 6200   # potência reativa (var)

S = P + 1j*Q

print(f"P = {P} W")
print(f"Q = {Q} var")

# ==============================
# Vetor de tensão (RMS)
# ==============================
V = np.linspace(1, 220, 100)  # começa em 1 para evitar divisão por zero

# ==============================
# Corrente complexa
# ==============================
I = np.conj(S) / V  # I = S*/V

I_mod = np.abs(I)

# ==============================
# Potência (constante)
# ==============================
P_vec = np.full_like(V, P)
Q_vec = np.full_like(V, Q)

# ==============================
# Gráfico 1: Corrente vs Tensão
# ==============================
plt.figure()
plt.plot(V, I_mod, label="|I|")
plt.xlabel("Tensão (V)")
plt.ylabel("Corrente (A)")
plt.title("Corrente vs Tensão (Potência Constante)")
plt.legend()
plt.grid()

# ==============================
# Gráfico 2: Potência vs Tensão
# ==============================
plt.figure()
plt.plot(V, P_vec, label="Potência Ativa (P)")
plt.plot(V, Q_vec, label="Potência Reativa (Q)")
plt.xlabel("Tensão (V)")
plt.ylabel("Potência (W / var)")
plt.title("Potência vs Tensão (Potência Constante)")
plt.legend()
plt.grid()

plt.show()