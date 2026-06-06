import numpy as np
import matplotlib.pyplot as plt

# ==============================
# Definição da impedância complexa
# ==============================
R = np.random.uniform(10, 100)   # resistência (ohms)
X = np.random.uniform(5, 50)     # reatância (ohms)

Z = R + 1j*X
Z_mod = np.abs(Z)  # módulo da impedância

print(f"R = {R:.2f} ohms")
print(f"X = {X:.2f} ohms")
print(f"|Z| = {Z_mod:.2f} ohms")

# ==============================
# Vetor de tensão (RMS)
# ==============================
V = np.linspace(0, 220, 100)

# ==============================
# Corrente (módulo)
# ==============================
I_mod = V / Z_mod

# ==============================
# Potência aparente (módulo)
# ==============================
S_mod = V**2 / Z_mod

# ==============================
# Potência ativa e reativa
# ==============================
phi = np.angle(Z)  # ângulo da impedância

P = S_mod * np.cos(phi)
Q = S_mod * np.sin(phi)

# ==============================
# Gráfico 1: Corrente vs Tensão
# ==============================
plt.figure()
plt.plot(V, I_mod, label="|I|")
plt.xlabel("Tensão (V)")
plt.ylabel("Corrente (A)")
plt.title("Corrente vs Tensão (Impedância Complexa)")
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
plt.title("Potência vs Tensão (Impedância Complexa)")
plt.legend()
plt.grid()

plt.show()