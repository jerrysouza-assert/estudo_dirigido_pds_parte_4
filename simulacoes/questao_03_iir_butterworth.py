"""
Questão 3 — Filtro IIR Butterworth para redução de ruído
=========================================================
Repete o experimento da Questão 2 (sinal + ruído branco), mas agora
utiliza um filtro IIR Butterworth. Compara os resultados com o FIR.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, lfilter, butter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Parâmetros ──────────────────────────────────────────────────────
fs = 500
T = 1.0
f_sinal = 10
fc = 30
ordem_fir = 61
ordem_iir = 4  # ordem do Butterworth

np.random.seed(42)

# ── Geração do sinal ───────────────────────────────────────────────
t = np.arange(0, T, 1/fs)
sinal_limpo = np.sin(2 * np.pi * f_sinal * t)
ruido = 0.8 * np.random.randn(len(t))
sinal_ruidoso = sinal_limpo + ruido

# ── Filtro FIR ─────────────────────────────────────────────────────
coefs_fir = firwin(ordem_fir, fc, fs=fs)
y_fir = lfilter(coefs_fir, 1.0, sinal_ruidoso)

# ── Filtro IIR Butterworth ─────────────────────────────────────────
b_iir, a_iir = butter(ordem_iir, fc, fs=fs, btype='low')
y_iir = lfilter(b_iir, a_iir, sinal_ruidoso)

# ── SNR ────────────────────────────────────────────────────────────
def snr_db(sinal, ruido):
    return 10 * np.log10(np.mean(sinal**2) / (np.mean(ruido**2) + 1e-12))

# FIR alinhado
atraso_fir = (ordem_fir - 1) // 2
y_fir_al = y_fir[atraso_fir:]
limpo_fir = sinal_limpo[:len(y_fir_al)]
snr_fir = snr_db(limpo_fir, y_fir_al - limpo_fir)

# IIR (atraso menor, usamos estimativa de 5 amostras)
atraso_iir = 5
y_iir_al = y_iir[atraso_iir:]
limpo_iir = sinal_limpo[:len(y_iir_al)]
snr_iir = snr_db(limpo_iir, y_iir_al - limpo_iir)

snr_original = snr_db(sinal_limpo, ruido)

# ── Gráficos ──────────────────────────────────────────────────────
fig, axs = plt.subplots(3, 1, figsize=(10, 9))

axs[0].plot(t, sinal_ruidoso, alpha=0.5, label='Sinal + ruído')
axs[0].plot(t, sinal_limpo, linewidth=2, label='Sinal original')
axs[0].set_title('Questão 3 — Sinal original e ruidoso')
axs[0].legend()
axs[0].grid(True, alpha=0.3)

axs[1].plot(t, sinal_limpo, alpha=0.4, label='Sinal original')
axs[1].plot(t, y_fir, linewidth=2, label=f'FIR (ordem {ordem_fir})')
axs[1].set_title('Filtragem com FIR passa-baixa')
axs[1].legend()
axs[1].grid(True, alpha=0.3)

axs[2].plot(t, sinal_limpo, alpha=0.4, label='Sinal original')
axs[2].plot(t, y_iir, linewidth=2, label=f'IIR Butterworth (ordem {ordem_iir})', color='red')
axs[2].set_title('Filtragem com IIR Butterworth')
axs[2].set_xlabel('Tempo (s)')
axs[2].legend()
axs[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_03.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print(f"""
DISCUSSÃO — Questão 3
=====================
SNR original:               {snr_original:.2f} dB
SNR após filtro FIR:        {snr_fir:.2f} dB
SNR após filtro IIR (Butt): {snr_iir:.2f} dB

Ambos os filtros conseguem reduzir o ruído de forma significativa.
Porém, observam-se diferenças importantes:

• O filtro IIR Butterworth de ordem {ordem_iir} atinge desempenho
  similar ao FIR de ordem {ordem_fir}, utilizando muito menos
  coeficientes — isso significa menor custo computacional.

• O filtro FIR introduz um atraso fixo e previsível de {atraso_fir}
  amostras, enquanto o IIR tem atraso variável com a frequência
  (atraso de grupo não constante).

• O filtro IIR responde mais rapidamente ao sinal (menor
  transitório), enquanto o FIR precisa "preencher" todo o seu
  buffer de coeficientes antes de produzir a saída estável.

Para aplicações em tempo real com recursos limitados, o IIR pode ser
preferível pelo menor custo. Para aplicações que exigem preservação
exata da forma do sinal, o FIR é mais adequado.
""")
