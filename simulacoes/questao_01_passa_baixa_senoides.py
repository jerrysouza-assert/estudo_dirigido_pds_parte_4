"""
Questão 1 — Filtro Passa-Baixa aplicado a sinal com duas senoides
=================================================================
Gera um sinal composto por uma senoide de baixa frequência (5 Hz)
e outra de alta frequência (50 Hz). Projeta um filtro FIR passa-baixa
com frequência de corte de 20 Hz e verifica quais componentes
permanecem após a filtragem.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, lfilter, freqz

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Parâmetros ──────────────────────────────────────────────────────
fs = 500          # taxa de amostragem (Hz)
T = 1.0           # duração do sinal (s)
f1 = 5            # frequência da senoide 1 (Hz)
f2 = 50           # frequência da senoide 2 (Hz)
fc = 20           # frequência de corte do filtro (Hz)
ordem = 51        # ordem do filtro FIR

# ── Geração do sinal ───────────────────────────────────────────────
t = np.arange(0, T, 1/fs)
x1 = np.sin(2 * np.pi * f1 * t)       # componente de 5 Hz
x2 = 0.5 * np.sin(2 * np.pi * f2 * t) # componente de 50 Hz
x = x1 + x2                            # sinal composto

# ── Projeto do filtro FIR passa-baixa ──────────────────────────────
coefs = firwin(ordem, fc, fs=fs)

# ── Filtragem ──────────────────────────────────────────────────────
y = lfilter(coefs, 1.0, x)

# ── Espectros ──────────────────────────────────────────────────────
X_freq = np.fft.rfft(x)
Y_freq = np.fft.rfft(y)
freqs = np.fft.rfftfreq(len(x), 1/fs)

# ── Resposta em frequência do filtro ───────────────────────────────
w, H = freqz(coefs, worN=1024, fs=fs)

# ── Gráficos ──────────────────────────────────────────────────────
fig, axs = plt.subplots(3, 1, figsize=(10, 9))

# Sinal no tempo
axs[0].plot(t, x, label='Sinal original', alpha=0.7)
axs[0].plot(t, y, label='Sinal filtrado', linewidth=2)
axs[0].set_xlabel('Tempo (s)')
axs[0].set_ylabel('Amplitude')
axs[0].set_title('Questão 1 — Sinal no domínio do tempo')
axs[0].legend()
axs[0].grid(True, alpha=0.3)

# Espectro
axs[1].plot(freqs, np.abs(X_freq), label='Espectro original', alpha=0.7)
axs[1].plot(freqs, np.abs(Y_freq), label='Espectro filtrado', linewidth=2)
axs[1].set_xlabel('Frequência (Hz)')
axs[1].set_ylabel('Magnitude')
axs[1].set_title('Espectro de frequência')
axs[1].legend()
axs[1].grid(True, alpha=0.3)
axs[1].set_xlim([0, 100])

# Resposta do filtro
axs[2].plot(w, 20*np.log10(np.abs(H) + 1e-12))
axs[2].axvline(fc, color='r', linestyle='--', label=f'fc = {fc} Hz')
axs[2].set_xlabel('Frequência (Hz)')
axs[2].set_ylabel('Magnitude (dB)')
axs[2].set_title('Resposta em frequência do filtro FIR')
axs[2].legend()
axs[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_01.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print("""
DISCUSSÃO — Questão 1
=====================
O sinal original é composto por duas senoides: uma de 5 Hz e outra de
50 Hz. Após a aplicação do filtro FIR passa-baixa com frequência de
corte de 20 Hz, observa-se que:

• A componente de 5 Hz permanece praticamente inalterada, pois está
  dentro da banda de passagem do filtro.
• A componente de 50 Hz é fortemente atenuada, pois se encontra na
  banda de rejeição.

No espectro, o pico em 50 Hz desaparece após a filtragem, confirmando
que o filtro removeu seletivamente a componente de alta frequência.
A resposta em frequência do filtro mostra a transição entre passagem
e rejeição na região de 20 Hz.
""")
