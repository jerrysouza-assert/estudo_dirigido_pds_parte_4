"""
Questão 6 — Resposta ao Impulso: FIR vs IIR
=============================================
Analisa a resposta ao impulso de um filtro FIR e de um filtro IIR,
explicando por que um apresenta resposta finita e o outro infinita.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, butter, lfilter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Parâmetros ──────────────────────────────────────────────────────
fs = 1000
fc = 100
ordem_fir = 31
ordem_iir = 4
N = 200  # número de amostras para visualizar

# ── Impulso unitário ───────────────────────────────────────────────
impulso = np.zeros(N)
impulso[0] = 1.0

# ── Filtro FIR ─────────────────────────────────────────────────────
coefs_fir = firwin(ordem_fir, fc, fs=fs)
h_fir = lfilter(coefs_fir, 1.0, impulso)

# ── Filtro IIR ─────────────────────────────────────────────────────
b_iir, a_iir = butter(ordem_iir, fc, fs=fs, btype='low')
h_iir = lfilter(b_iir, a_iir, impulso)

# ── Gráficos ──────────────────────────────────────────────────────
n = np.arange(N)

fig, axs = plt.subplots(2, 1, figsize=(10, 7))

# FIR
axs[0].stem(n, h_fir, linefmt='b-', markerfmt='bo', basefmt='k-')
axs[0].axvline(ordem_fir - 1, color='r', linestyle='--', alpha=0.7,
               label=f'Fim da resposta (n={ordem_fir-1})')
axs[0].set_title(f'Questão 6 — Resposta ao Impulso: FIR (ordem {ordem_fir})')
axs[0].set_ylabel('Amplitude')
axs[0].set_xlabel('Amostras (n)')
axs[0].legend()
axs[0].grid(True, alpha=0.3)

# IIR
axs[1].stem(n, h_iir, linefmt='r-', markerfmt='ro', basefmt='k-')
axs[1].set_title(f'Resposta ao Impulso: IIR Butterworth (ordem {ordem_iir})')
axs[1].set_ylabel('Amplitude')
axs[1].set_xlabel('Amostras (n)')
axs[1].grid(True, alpha=0.3)

# Mostrar que o IIR nunca chega exatamente a zero
ultimo_significativo = np.where(np.abs(h_iir) > 1e-6)[0][-1]
axs[1].annotate(f'Último valor > 1e-6\nem n={ultimo_significativo}',
                xy=(ultimo_significativo, h_iir[ultimo_significativo]),
                xytext=(ultimo_significativo + 20, 0.05),
                arrowprops=dict(arrowstyle='->', color='green'),
                fontsize=9, color='green')

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_06.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print(f"""
DISCUSSÃO — Questão 6
=====================
A diferença fundamental entre as respostas ao impulso dos dois
tipos de filtro é:

FILTRO FIR (Finite Impulse Response):
• A resposta ao impulso dura exatamente {ordem_fir} amostras
  (de n=0 a n={ordem_fir - 1}), após o que é identicamente zero.
• Isso ocorre porque o filtro FIR não possui realimentação: a saída
  depende apenas das últimas N amostras da entrada. Quando o impulso
  "passa" por todos os coeficientes, a saída se anula.
• A resposta finita garante estabilidade inerente.

FILTRO IIR (Infinite Impulse Response):
• A resposta ao impulso teoricamente nunca se anula completamente.
  Ela decai exponencialmente (quando o filtro é estável), mas
  matematicamente se estende ao infinito.
• Isso ocorre porque o IIR utiliza realimentação: amostras passadas
  da saída influenciam a saída atual. Mesmo que a entrada se anule
  (após o impulso), a saída continua sendo gerada pela recursão.
• Na prática, a resposta se torna desprezível após um certo número
  de amostras (na simulação, o último valor acima de 1e-6 ocorre
  em n={ultimo_significativo}).

A natureza recursiva do IIR é o que lhe permite atingir seletividade
elevada com poucos coeficientes, mas é também o que introduz o risco
de instabilidade caso os polos saiam do círculo unitário.
""")
