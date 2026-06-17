"""
Questão 2 — Filtro FIR passa-baixa para redução de ruído branco
================================================================
Gera um sinal senoidal de 10 Hz contaminado por ruído branco aditivo
e aplica um filtro FIR passa-baixa para avaliar a redução do ruído.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, lfilter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Parâmetros ──────────────────────────────────────────────────────
fs = 500
T = 1.0
f_sinal = 10   # Hz
fc = 30        # frequência de corte (Hz)
ordem = 61     # ordem do filtro FIR

np.random.seed(42)

# ── Geração do sinal ───────────────────────────────────────────────
t = np.arange(0, T, 1/fs)
sinal_limpo = np.sin(2 * np.pi * f_sinal * t)
ruido = 0.8 * np.random.randn(len(t))
sinal_ruidoso = sinal_limpo + ruido

# ── Projeto e aplicação do filtro FIR ──────────────────────────────
coefs_fir = firwin(ordem, fc, fs=fs)
sinal_filtrado = lfilter(coefs_fir, 1.0, sinal_ruidoso)

# ── Cálculo do SNR ────────────────────────────────────────────────
def snr_db(sinal, ruido):
    pot_sinal = np.mean(sinal**2)
    pot_ruido = np.mean(ruido**2)
    return 10 * np.log10(pot_sinal / (pot_ruido + 1e-12))

# Compensar atraso do filtro FIR para cálculo justo
atraso = (ordem - 1) // 2
sinal_filtrado_alinhado = sinal_filtrado[atraso:]
sinal_limpo_alinhado = sinal_limpo[:len(sinal_filtrado_alinhado)]
ruido_residual = sinal_filtrado_alinhado - sinal_limpo_alinhado

snr_antes = snr_db(sinal_limpo, ruido)
snr_depois = snr_db(sinal_limpo_alinhado, ruido_residual)

# ── Gráficos ──────────────────────────────────────────────────────
fig, axs = plt.subplots(3, 1, figsize=(10, 9))

axs[0].plot(t, sinal_limpo, label='Sinal limpo', linewidth=2)
axs[0].set_title('Questão 2 — Sinal original (sem ruído)')
axs[0].set_ylabel('Amplitude')
axs[0].legend()
axs[0].grid(True, alpha=0.3)

axs[1].plot(t, sinal_ruidoso, label='Sinal + ruído', alpha=0.7, color='orange')
axs[1].set_title('Sinal contaminado por ruído branco')
axs[1].set_ylabel('Amplitude')
axs[1].legend()
axs[1].grid(True, alpha=0.3)

axs[2].plot(t, sinal_limpo, label='Sinal limpo', alpha=0.5)
axs[2].plot(t, sinal_filtrado, label='Sinal filtrado (FIR)', linewidth=2, color='green')
axs[2].set_title('Sinal após filtragem FIR passa-baixa')
axs[2].set_xlabel('Tempo (s)')
axs[2].set_ylabel('Amplitude')
axs[2].legend()
axs[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_02.png'), dpi=150)
plt.show()

# ── Discussão ──────────────────────────────────────────────────────
print(f"""
DISCUSSÃO — Questão 2
=====================
SNR antes da filtragem:  {snr_antes:.2f} dB
SNR depois da filtragem: {snr_depois:.2f} dB

O filtro FIR passa-baixa de ordem {ordem} com frequência de corte de
{fc} Hz conseguiu reduzir significativamente o ruído branco presente
no sinal. O ruído branco possui energia distribuída em todas as
frequências; ao eliminar as componentes de alta frequência, o filtro
remove grande parte da potência do ruído enquanto preserva a senoide
de {f_sinal} Hz.

Observa-se um aumento considerável do SNR após a filtragem, indicando
que a relação sinal-ruído melhorou. O sinal filtrado acompanha bem a
forma da senoide original, demonstrando a eficácia do filtro FIR
na redução de ruído.
""")
