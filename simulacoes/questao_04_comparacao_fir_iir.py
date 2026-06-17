"""
Questão 4 — Comparação das respostas em frequência FIR vs IIR
==============================================================
Projeta filtros passa-baixa FIR e IIR com frequências de corte
semelhantes e compara suas respostas em frequência (magnitude).
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, butter, freqz

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Parâmetros ──────────────────────────────────────────────────────
fs = 1000
fc = 100  # Hz

# ── Filtros ─────────────────────────────────────────────────────────
# FIR — diferentes ordens
ordens_fir = [21, 51, 101]
# IIR Butterworth — diferentes ordens
ordens_iir = [2, 4, 8]

fig, axs = plt.subplots(2, 1, figsize=(10, 8))

# ── Respostas em frequência FIR ────────────────────────────────────
for N in ordens_fir:
    coefs = firwin(N, fc, fs=fs)
    w, H = freqz(coefs, worN=2048, fs=fs)
    axs[0].plot(w, 20*np.log10(np.abs(H) + 1e-12), label=f'FIR ordem {N}')

axs[0].axvline(fc, color='k', linestyle='--', alpha=0.5, label=f'fc = {fc} Hz')
axs[0].set_title('Questão 4 — Resposta em frequência: Filtros FIR')
axs[0].set_ylabel('Magnitude (dB)')
axs[0].set_xlabel('Frequência (Hz)')
axs[0].set_xlim([0, fs/2])
axs[0].set_ylim([-80, 5])
axs[0].legend()
axs[0].grid(True, alpha=0.3)

# ── Respostas em frequência IIR ────────────────────────────────────
for N in ordens_iir:
    b, a = butter(N, fc, fs=fs, btype='low')
    w, H = freqz(b, a, worN=2048, fs=fs)
    axs[1].plot(w, 20*np.log10(np.abs(H) + 1e-12), label=f'IIR Butterworth ordem {N}')

axs[1].axvline(fc, color='k', linestyle='--', alpha=0.5, label=f'fc = {fc} Hz')
axs[1].set_title('Resposta em frequência: Filtros IIR Butterworth')
axs[1].set_ylabel('Magnitude (dB)')
axs[1].set_xlabel('Frequência (Hz)')
axs[1].set_xlim([0, fs/2])
axs[1].set_ylim([-80, 5])
axs[1].legend()
axs[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_04.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print("""
DISCUSSÃO — Questão 4
=====================
A comparação das respostas em frequência revela diferenças
significativas entre as duas famílias de filtros:

1. TRANSIÇÃO: O filtro IIR Butterworth de baixa ordem (ex.: 4)
   apresenta uma transição tão acentuada quanto um FIR de ordem
   muito mais alta (ex.: 51 ou 101). Isso significa que o IIR
   necessita de menos coeficientes para atingir a mesma seletividade.

2. BANDA DE PASSAGEM: O Butterworth é projetado para ter uma banda
   de passagem maximamente plana, enquanto o FIR (janela padrão)
   pode apresentar ondulações (ripple) dependendo da janela usada.

3. BANDA DE REJEIÇÃO: O FIR de ordem mais alta apresenta atenuação
   maior na banda de rejeição. O IIR apresenta atenuação que
   decresce monotonicamente (característica Butterworth), podendo
   ser insuficiente em algumas aplicações.

4. CUSTO COMPUTACIONAL: Um filtro FIR de ordem 101 requer 101
   multiplicações por amostra, enquanto um IIR de ordem 4 requer
   apenas 9 (4 coeficientes b + 5 coeficientes a). Em sistemas
   embarcados, essa diferença é muito relevante.

A escolha entre FIR e IIR deve considerar os requisitos de fase,
estabilidade, custo computacional e seletividade da aplicação.
""")
