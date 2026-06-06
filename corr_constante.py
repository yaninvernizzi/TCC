import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Definição da corrente constante
# ==============================
I_mod = 50  # corrente (A)

fp = 0.85  # fator de potência (indutivo)
phi = np.arccos(fp)

# Corrente complexa (ângulo constante)
I = I_mod * (np.cos(phi) - 1j*np.sin(phi))  # conjugado já embutido

print(f"I = {I_mod} A")
print(f"Fator de potência = {fp}")

# ==============================
# Vetor de tensão (RMS)
# ==============================
V = np.linspace(0, 220, 100)

# ==============================
# Corrente (constante)
# ==============================
I_vec = np.full_like(V, I_mod)

# ==============================
# Potência complexa
# ==============================
S = V * np.conj(I)

P = np.real(S)
Q = np.imag(S)

# ==============================
# Gráfico 1: Corrente vs Tensão
# ==============================
plt.figure()
plt.plot(V, I_vec, label="|I|")
plt.xlabel("Tensão (V)")
plt.ylabel("Corrente (A)")
plt.title("Corrente vs Tensão (Corrente Constante)")
plt.legend()
plt.grid()

# ==============================
# Gráfico 2: Potência vs Tensão
# ==============================
plt.figure()
plt.plot(V, P, label="Potência Ativa (P)")
plt.plot(V, Q, label="Potência Reativa (Q)")
plt.xlabel("Tensão (V)")
plt.ylabel("Potência (W / var)")
plt.title("Potência vs Tensão (Corrente Constante)")
plt.legend()
plt.grid()

plt.show()