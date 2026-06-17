"""
Questão 8 — Resposta de Fase: FIR vs IIR
==========================================
Analisa e compara a resposta de fase de um filtro FIR com fase
linear e de um filtro IIR, discutindo o conceito de fase linear.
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
fc = 100
ordem_fir = 51
ordem_iir = 4

# ── Projeto dos filtros ───────────────────────────────────────────
coefs_fir = firwin(ordem_fir, fc, fs=fs)
b_iir, a_iir = butter(ordem_iir, fc, fs=fs, btype='low')

# ── Respostas em frequência ────────────────────────────────────────
w_fir, H_fir = freqz(coefs_fir, worN=2048, fs=fs)
w_iir, H_iir = freqz(b_iir, a_iir, worN=2048, fs=fs)

# Fase (desembrulhada para evitar descontinuidades)
fase_fir = np.unwrap(np.angle(H_fir))
fase_iir = np.unwrap(np.angle(H_iir))

# ── Gráficos ──────────────────────────────────────────────────────
fig, axs = plt.subplots(2, 2, figsize=(12, 8))

# Magnitude FIR
axs[0, 0].plot(w_fir, 20*np.log10(np.abs(H_fir) + 1e-12), color='blue')
axs[0, 0].set_title(f'Magnitude — FIR (ordem {ordem_fir})')
axs[0, 0].set_ylabel('Magnitude (dB)')
axs[0, 0].set_xlabel('Frequência (Hz)')
axs[0, 0].axvline(fc, color='r', linestyle='--', alpha=0.5)
axs[0, 0].set_xlim([0, fs/2])
axs[0, 0].grid(True, alpha=0.3)

# Fase FIR
axs[0, 1].plot(w_fir, fase_fir, color='blue')
axs[0, 1].set_title('Fase — FIR (fase linear)')
axs[0, 1].set_ylabel('Fase (rad)')
axs[0, 1].set_xlabel('Frequência (Hz)')
axs[0, 1].axvline(fc, color='r', linestyle='--', alpha=0.5)
axs[0, 1].set_xlim([0, fs/2])
axs[0, 1].grid(True, alpha=0.3)

# Magnitude IIR
axs[1, 0].plot(w_iir, 20*np.log10(np.abs(H_iir) + 1e-12), color='red')
axs[1, 0].set_title(f'Magnitude — IIR Butterworth (ordem {ordem_iir})')
axs[1, 0].set_ylabel('Magnitude (dB)')
axs[1, 0].set_xlabel('Frequência (Hz)')
axs[1, 0].axvline(fc, color='r', linestyle='--', alpha=0.5)
axs[1, 0].set_xlim([0, fs/2])
axs[1, 0].grid(True, alpha=0.3)

# Fase IIR
axs[1, 1].plot(w_iir, fase_iir, color='red')
axs[1, 1].set_title('Fase — IIR (fase NÃO linear)')
axs[1, 1].set_ylabel('Fase (rad)')
axs[1, 1].set_xlabel('Frequência (Hz)')
axs[1, 1].axvline(fc, color='r', linestyle='--', alpha=0.5)
axs[1, 1].set_xlim([0, fs/2])
axs[1, 1].grid(True, alpha=0.3)

plt.suptitle('Questão 8 — Comparação de Resposta de Fase: FIR vs IIR', fontsize=13)
plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_08.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print(f"""
DISCUSSÃO — Questão 8
=====================
A análise das respostas de fase revela uma diferença fundamental
entre filtros FIR e IIR:

FILTRO FIR — FASE LINEAR:
• A curva de fase do FIR é uma reta (dentro da banda de passagem).
  Isso significa que a fase é uma função linear da frequência:
  phi(w) = -w * tau, onde tau é um atraso constante.
• Consequência: todas as componentes senoidais do sinal sofrem o
  mesmo atraso temporal. A forma de onda do sinal é preservada.
• Isso é possível porque o filtro FIR possui coeficientes simétricos
  (h[n] = h[N-1-n]), condição suficiente para fase linear.
• Atraso constante = {(ordem_fir - 1) / 2} amostras = {(ordem_fir - 1) / (2*fs)*1000:.1f} ms.

FILTRO IIR — FASE NÃO LINEAR:
• A curva de fase do IIR é uma função não linear da frequência.
  A fase varia de forma mais acentuada nas proximidades da
  frequência de corte.
• Consequência: componentes de diferentes frequências são atrasadas
  de forma desigual, causando distorção de fase (dispersão).
• Em aplicações de áudio, essa distorção pode ser imperceptível ao
  ouvido humano. Porém, em telecomunicações digitais, a distorção
  de fase pode causar interferência inter-simbólica (ISI), degradando
  a taxa de erro de bit.

CONCLUSÃO:
Quando a preservação da forma temporal do sinal é crítica (ex.:
transmissão de dados, processamento de ECG), filtros FIR com fase
linear são preferíveis. Quando o custo computacional é mais
importante e a distorção de fase é tolerável, filtros IIR podem
ser a melhor escolha.
""")
