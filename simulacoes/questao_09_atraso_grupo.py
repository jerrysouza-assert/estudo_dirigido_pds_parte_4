"""
Questão 9 — Atraso de Grupo
==============================
Calcula e compara o atraso de grupo de filtros FIR e IIR digitais.
Explica a importância desse parâmetro em sistemas de comunicação.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, butter, group_delay, freqz

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Parâmetros ──────────────────────────────────────────────────────
fs = 1000
fc = 100

# ── Filtros ─────────────────────────────────────────────────────────
filtros = {
    'FIR ordem 31': (firwin(31, fc, fs=fs), [1.0]),
    'FIR ordem 61': (firwin(61, fc, fs=fs), [1.0]),
    'FIR ordem 101': (firwin(101, fc, fs=fs), [1.0]),
    'IIR Butterworth ordem 2': butter(2, fc, fs=fs, btype='low'),
    'IIR Butterworth ordem 4': butter(4, fc, fs=fs, btype='low'),
    'IIR Butterworth ordem 8': butter(8, fc, fs=fs, btype='low'),
}

# ── Gráficos ──────────────────────────────────────────────────────
fig, axs = plt.subplots(2, 1, figsize=(10, 8))

cores_fir = ['#1f77b4', '#2ca02c', '#9467bd']
cores_iir = ['#d62728', '#ff7f0e', '#e377c2']

# Atraso de grupo — FIR
for idx, nome in enumerate(['FIR ordem 31', 'FIR ordem 61', 'FIR ordem 101']):
    b, a = filtros[nome]
    w, gd = group_delay((b, a), w=2048, fs=fs)
    axs[0].plot(w, gd, label=nome, color=cores_fir[idx], linewidth=2)

axs[0].set_title('Questão 9 — Atraso de Grupo: Filtros FIR')
axs[0].set_ylabel('Atraso de grupo (amostras)')
axs[0].set_xlabel('Frequência (Hz)')
axs[0].axvline(fc, color='k', linestyle='--', alpha=0.3, label=f'fc = {fc} Hz')
axs[0].set_xlim([0, fs/2])
axs[0].legend()
axs[0].grid(True, alpha=0.3)

# Atraso de grupo — IIR
for idx, nome in enumerate(['IIR Butterworth ordem 2', 'IIR Butterworth ordem 4',
                             'IIR Butterworth ordem 8']):
    b, a = filtros[nome]
    w, gd = group_delay((b, a), w=2048, fs=fs)
    axs[1].plot(w, gd, label=nome, color=cores_iir[idx], linewidth=2)

axs[1].set_title('Atraso de Grupo: Filtros IIR Butterworth')
axs[1].set_ylabel('Atraso de grupo (amostras)')
axs[1].set_xlabel('Frequência (Hz)')
axs[1].axvline(fc, color='k', linestyle='--', alpha=0.3, label=f'fc = {fc} Hz')
axs[1].set_xlim([0, fs/2])
axs[1].legend()
axs[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_09.png'), dpi=150)
plt.show()

# ── Valores numéricos ─────────────────────────────────────────────
print("Atraso de grupo na frequência de corte:")
for nome, (b, a) in filtros.items():
    w, gd = group_delay((b, a), w=2048, fs=fs)
    idx_fc = np.argmin(np.abs(w - fc))
    print(f"  {nome}: {gd[idx_fc]:.2f} amostras ({gd[idx_fc]/fs*1000:.3f} ms)")

# ── Discussão ──────────────────────────────────────────────────────
print("""
DISCUSSAO -- Questao 9
=====================
O atraso de grupo e definido como tau(w) = -d_phi(w)/dw e representa
o atraso temporal sofrido pela envoltoria do sinal em cada frequencia.

FILTROS FIR:
- O atraso de grupo e CONSTANTE para todas as frequencias,
  igual a (N-1)/2 amostras, onde N e a ordem do filtro.
- FIR ordem 31  -> atraso = 15 amostras (15 ms a 1 kHz)
- FIR ordem 61  -> atraso = 30 amostras (30 ms)
- FIR ordem 101 -> atraso = 50 amostras (50 ms)
- O atraso constante significa que todas as componentes do sinal
  chegam a saida com o mesmo atraso: nao ha distorcao de fase.
- Desvantagem: filtros FIR de ordem alta introduzem atrasos grandes.

FILTROS IIR:
- O atraso de grupo VARIA com a frequencia, sendo especialmente
  grande nas proximidades da frequencia de corte.
- Filtros IIR de ordem mais alta apresentam picos de atraso de
  grupo mais pronunciados na regiao de transicao.
- Isso significa que componentes proximas a frequencia de corte
  sao atrasadas mais do que as demais, causando dispersao temporal.

IMPORTANCIA EM TELECOMUNICACOES:
Em sistemas de comunicacao digital, um atraso de grupo nao uniforme
provoca dispersao dos pulsos transmitidos. Pulsos que representam
bits de dados se "espalham" no tempo, podendo se sobrepor a pulsos
adjacentes -- fenomeno conhecido como Interferencia Inter-Simbolica
(ISI). Isso degrada a taxa de erro de bit (BER) do sistema.

Por essa razao, filtros com fase linear (como os FIR) sao preferidos
em canais de comunicacao, ou entao utilizam-se equalizadores de
atraso de grupo para compensar a dispersao introduzida por filtros IIR.
""")
