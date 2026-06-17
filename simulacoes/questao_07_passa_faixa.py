"""
Questão 7 — Filtro Passa-Faixa
================================
Projeta um filtro passa-faixa capaz de selecionar uma frequência
específica (50 Hz) presente em um sinal composto por três senoides
(10 Hz, 50 Hz e 120 Hz). Verifica o resultado no domínio da freq.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, lfilter, freqz

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Parâmetros ──────────────────────────────────────────────────────
fs = 1000
T = 0.5
f1, f2, f3 = 10, 50, 120  # Hz

# Banda de passagem do filtro
f_low = 30    # Hz
f_high = 70   # Hz
ordem = 101

# ── Geração do sinal ───────────────────────────────────────────────
t = np.arange(0, T, 1/fs)
x = np.sin(2*np.pi*f1*t) + np.sin(2*np.pi*f2*t) + 0.7*np.sin(2*np.pi*f3*t)

# ── Projeto do filtro FIR passa-faixa ──────────────────────────────
coefs = firwin(ordem, [f_low, f_high], pass_zero=False, fs=fs)
y = lfilter(coefs, 1.0, x)

# ── Espectros ──────────────────────────────────────────────────────
freqs = np.fft.rfftfreq(len(x), 1/fs)
X_mag = np.abs(np.fft.rfft(x))
Y_mag = np.abs(np.fft.rfft(y))

# ── Resposta em frequência do filtro ───────────────────────────────
w, H = freqz(coefs, worN=2048, fs=fs)

# ── Gráficos ──────────────────────────────────────────────────────
fig, axs = plt.subplots(3, 1, figsize=(10, 9))

# Tempo
axs[0].plot(t, x, alpha=0.6, label='Sinal original (10+50+120 Hz)')
axs[0].plot(t, y, linewidth=2, label='Sinal filtrado (passa-faixa)')
axs[0].set_title('Questão 7 — Sinal no domínio do tempo')
axs[0].set_xlabel('Tempo (s)')
axs[0].set_ylabel('Amplitude')
axs[0].legend()
axs[0].grid(True, alpha=0.3)

# Espectro
axs[1].plot(freqs, X_mag, alpha=0.6, label='Espectro original')
axs[1].plot(freqs, Y_mag, linewidth=2, label='Espectro filtrado')
axs[1].axvspan(f_low, f_high, alpha=0.15, color='green', label='Banda de passagem')
axs[1].set_title('Espectro de frequência')
axs[1].set_xlabel('Frequência (Hz)')
axs[1].set_ylabel('Magnitude')
axs[1].set_xlim([0, 200])
axs[1].legend()
axs[1].grid(True, alpha=0.3)

# Resposta do filtro
axs[2].plot(w, 20*np.log10(np.abs(H) + 1e-12))
axs[2].axvspan(f_low, f_high, alpha=0.15, color='green', label='Banda de passagem')
axs[2].set_title('Resposta em frequência do filtro passa-faixa')
axs[2].set_xlabel('Frequência (Hz)')
axs[2].set_ylabel('Magnitude (dB)')
axs[2].set_xlim([0, 200])
axs[2].legend()
axs[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_07.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print(f"""
DISCUSSÃO — Questão 7
=====================
O sinal original contém três componentes senoidais: {f1} Hz,
{f2} Hz e {f3} Hz. O filtro passa-faixa FIR foi projetado com
banda de passagem entre {f_low} Hz e {f_high} Hz.

Após a filtragem:
• A componente de {f1} Hz (abaixo da banda) foi atenuada.
• A componente de {f2} Hz (dentro da banda) foi preservada.
• A componente de {f3} Hz (acima da banda) foi atenuada.

No espectro, observa-se que apenas o pico de {f2} Hz permanece
com magnitude significativa, confirmando que o filtro selecionou
com sucesso a frequência desejada.

No domínio do tempo, o sinal filtrado se assemelha a uma senoide
pura de {f2} Hz, demonstrando a eficácia do filtro passa-faixa
em isolar uma componente espectral específica.

Aplicação prática: este tipo de filtro é utilizado em receptores
de rádio para selecionar a frequência da estação desejada,
rejeitando as demais.
""")
