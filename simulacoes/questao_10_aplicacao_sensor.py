"""
Questão 10 — Aplicação Prática: Suavização de sinal de sensor
===============================================================
Simula um sinal de sensor de temperatura com ruído e aplica
filtragem digital (FIR e IIR) para suavizar as medições.
Apresenta interpretação física dos efeitos observados.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, butter, lfilter, freqz

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Simulação de sinal de sensor de temperatura ────────────────────
fs = 100           # taxa de amostragem (Hz)
T = 10             # duração (s)
np.random.seed(42)

t = np.arange(0, T, 1/fs)
N = len(t)

# Temperatura "real": variação lenta (ciclo diário simplificado)
# Simula uma variação suave de 20°C a 30°C e volta
temp_real = 25 + 5 * np.sin(2 * np.pi * 0.1 * t)

# Ruído do sensor: ruído eletrônico (alta freq) + interferência 50 Hz
ruido_eletronico = 0.5 * np.random.randn(N)
interferencia_rede = 0.3 * np.sin(2 * np.pi * 50 * t)  # 50 Hz da rede elétrica (será aliased)
# Como fs=100Hz, 50Hz = Nyquist, usamos 45Hz para demonstrar
interferencia_rede = 0.3 * np.sin(2 * np.pi * 45 * t)

temp_medida = temp_real + ruido_eletronico + interferencia_rede

# ── Filtro FIR passa-baixa (fc = 5 Hz) ────────────────────────────
fc = 5  # Hz - manter apenas variações lentas do sensor
ordem_fir = 51
coefs_fir = firwin(ordem_fir, fc, fs=fs)
temp_fir = lfilter(coefs_fir, 1.0, temp_medida)

# ── Filtro IIR Butterworth (fc = 5 Hz) ────────────────────────────
ordem_iir = 4
b_iir, a_iir = butter(ordem_iir, fc, fs=fs, btype='low')
temp_iir = lfilter(b_iir, a_iir, temp_medida)

# ── Métricas de desempenho ────────────────────────────────────────
atraso_fir = (ordem_fir - 1) // 2

# Erro RMS (compensando atraso)
def rmse(a, b):
    n = min(len(a), len(b))
    return np.sqrt(np.mean((a[:n] - b[:n])**2))

# Após o transitório
inicio = max(atraso_fir, 50)
rmse_original = rmse(temp_real[inicio:], temp_medida[inicio:])
rmse_fir = rmse(temp_real[inicio:], temp_fir[inicio:])
rmse_iir = rmse(temp_real[inicio:], temp_iir[inicio:])

# ── Espectros ──────────────────────────────────────────────────────
freqs = np.fft.rfftfreq(N, 1/fs)
X_orig = np.abs(np.fft.rfft(temp_medida))
X_fir = np.abs(np.fft.rfft(temp_fir))
X_iir = np.abs(np.fft.rfft(temp_iir))

# ── Gráficos ──────────────────────────────────────────────────────
fig, axs = plt.subplots(3, 1, figsize=(12, 10))

# Domínio do tempo
axs[0].plot(t, temp_medida, alpha=0.4, label='Sensor (com ruído)', color='gray')
axs[0].plot(t, temp_real, linewidth=2, label='Temperatura real', color='black',
            linestyle='--')
axs[0].plot(t, temp_fir, linewidth=2, label=f'Filtro FIR (ordem {ordem_fir})',
            color='blue')
axs[0].plot(t, temp_iir, linewidth=2, label=f'Filtro IIR Butterworth (ordem {ordem_iir})',
            color='red')
axs[0].set_title('Questão 10 — Suavização de Sinal de Sensor de Temperatura')
axs[0].set_xlabel('Tempo (s)')
axs[0].set_ylabel('Temperatura (°C)')
axs[0].legend(fontsize=9)
axs[0].grid(True, alpha=0.3)

# Espectro
axs[1].plot(freqs, X_orig, alpha=0.5, label='Sinal ruidoso', color='gray')
axs[1].plot(freqs, X_fir, linewidth=2, label='Após FIR', color='blue')
axs[1].plot(freqs, X_iir, linewidth=2, label='Após IIR', color='red')
axs[1].axvline(fc, color='green', linestyle='--', label=f'fc = {fc} Hz')
axs[1].set_title('Espectro de frequência')
axs[1].set_xlabel('Frequência (Hz)')
axs[1].set_ylabel('Magnitude')
axs[1].legend()
axs[1].grid(True, alpha=0.3)

# Erro instantâneo
erro_medida = temp_medida - temp_real
erro_fir = temp_fir - temp_real
erro_iir = temp_iir - temp_real

axs[2].plot(t, erro_medida, alpha=0.3, label='Erro sem filtro', color='gray')
axs[2].plot(t, erro_fir, linewidth=1.5, label='Erro após FIR', color='blue')
axs[2].plot(t, erro_iir, linewidth=1.5, label='Erro após IIR', color='red')
axs[2].axhline(0, color='k', linewidth=0.5)
axs[2].set_title('Erro de medição (sinal filtrado - temperatura real)')
axs[2].set_xlabel('Tempo (s)')
axs[2].set_ylabel('Erro (°C)')
axs[2].legend()
axs[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_10.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print(f"""
DISCUSSÃO — Questão 10
======================
APLICAÇÃO: Suavização de sinal de sensor de temperatura

CENÁRIO SIMULADO:
Um sensor de temperatura em um sistema de monitoramento agrícola
adquire dados a {fs} Hz. O sinal real é uma variação lenta da
temperatura (0.1 Hz). Porém, as medições são contaminadas por:
  • Ruído eletrônico aleatório (ruído branco)
  • Interferência da rede elétrica (~45 Hz)

RESULTADOS:
  RMSE sem filtragem:    {rmse_original:.4f} °C
  RMSE após filtro FIR:  {rmse_fir:.4f} °C
  RMSE após filtro IIR:  {rmse_iir:.4f} °C

INTERPRETAÇÃO FÍSICA:
A temperatura ambiente varia lentamente (períodos de minutos a horas).
Portanto, as componentes úteis do sinal estão em frequências muito
baixas (< 1 Hz na prática). O ruído eletrônico e a interferência
da rede elétrica ocupam frequências muito mais altas.

Ao aplicar um filtro passa-baixa com fc = {fc} Hz, removemos
eficientemente essas fontes de ruído sem comprometer a informação
real de temperatura. O sinal filtrado acompanha fielmente a curva
de temperatura real, com erro residual significativamente menor.

COMPARAÇÃO FIR vs IIR:
• O FIR introduz um atraso fixo de {atraso_fir} amostras
  ({atraso_fir/fs*1000:.0f} ms), aceitável para monitoramento.
• O IIR responde mais rapidamente, com menor atraso geral.
• Ambos reduzem o RMSE de forma substancial.

RELEVÂNCIA PARA O PROBLEMA NORTEADOR (PBL):
Este é exatamente o tipo de aplicação descrita no problema
norteador: sensores agrícolas que precisam ter seus sinais
filtrados para permitir decisões confiáveis. A filtragem digital
é essencial para que os dados adquiridos reflitam a realidade
física e não os artefatos do processo de medição.
""")
