"""
Questão 5 — Polos e Zeros de um filtro IIR
============================================
Projeta um filtro IIR Butterworth e representa seus polos e zeros
no plano Z. Discute a relação entre a localização dos polos e a
estabilidade do sistema.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, tf2zpk

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_DIR = os.path.join(SCRIPT_DIR, '..', 'resultados')
os.makedirs(RESULT_DIR, exist_ok=True)

# ── Projeto de filtros IIR ──────────────────────────────────────────
fs = 1000
fc = 100

filtros = {
    'Butterworth ordem 2': butter(2, fc, fs=fs, btype='low'),
    'Butterworth ordem 4': butter(4, fc, fs=fs, btype='low'),
    'Butterworth ordem 8': butter(8, fc, fs=fs, btype='low'),
}

# ── Gráfico de polos e zeros ──────────────────────────────────────
fig, axs = plt.subplots(1, 3, figsize=(15, 5))

for idx, (nome, (b, a)) in enumerate(filtros.items()):
    z, p, k = tf2zpk(b, a)

    # Círculo unitário
    theta = np.linspace(0, 2*np.pi, 200)
    axs[idx].plot(np.cos(theta), np.sin(theta), 'k--', alpha=0.3, linewidth=1)

    # Zeros
    axs[idx].scatter(np.real(z), np.imag(z), marker='o', s=80,
                     facecolors='none', edgecolors='blue', linewidths=2,
                     label=f'Zeros ({len(z)})', zorder=5)
    # Polos
    axs[idx].scatter(np.real(p), np.imag(p), marker='x', s=80,
                     color='red', linewidths=2,
                     label=f'Polos ({len(p)})', zorder=5)

    axs[idx].set_title(nome)
    axs[idx].set_xlabel('Real')
    axs[idx].set_ylabel('Imaginário')
    axs[idx].legend(fontsize=8)
    axs[idx].set_aspect('equal')
    axs[idx].grid(True, alpha=0.3)
    axs[idx].set_xlim([-1.5, 1.5])
    axs[idx].set_ylim([-1.5, 1.5])

    # Verificar estabilidade
    max_polo = np.max(np.abs(p))
    estavel = "ESTÁVEL" if max_polo < 1.0 else "INSTÁVEL"
    axs[idx].text(0.05, 0.95, f'|p|_max = {max_polo:.4f}\n{estavel}',
                  transform=axs[idx].transAxes, fontsize=9,
                  verticalalignment='top',
                  bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.suptitle('Questão 5 — Diagrama de Polos e Zeros no Plano Z', fontsize=13)
plt.tight_layout()
plt.savefig(os.path.join(RESULT_DIR, 'questao_05.png'), dpi=150)
plt.show()

# ── Informações detalhadas ─────────────────────────────────────────
for nome, (b, a) in filtros.items():
    z, p, k = tf2zpk(b, a)
    print(f"\n{nome}:")
    print(f"  Zeros: {z}")
    print(f"  Polos: {p}")
    print(f"  |Polos|: {np.abs(p)}")
    print(f"  Ganho: {k:.6f}")

# ── Discussão ──────────────────────────────────────────────────────
print("""
DISCUSSÃO — Questão 5
=====================
O diagrama de polos e zeros é uma ferramenta fundamental para
análise de filtros digitais, especialmente IIR. A partir dele:

1. ESTABILIDADE: Um filtro IIR é estável se e somente se todos os
   seus polos estiverem estritamente dentro do círculo unitário
   (|p| < 1). Nos três filtros Butterworth analisados, todos os
   polos ficam dentro do círculo, confirmando a estabilidade.

2. PROXIMIDADE AO CÍRCULO: À medida que a ordem do filtro aumenta,
   os polos se aproximam mais do círculo unitário. Isso torna o
   filtro mais seletivo (transição mais abrupta), mas também mais
   próximo do limite de estabilidade. Em implementações com
   aritmética de ponto fixo, erros de quantização podem empurrar
   polos para fora do círculo, causando instabilidade.

3. ZEROS: Os zeros do filtro Butterworth passa-baixa ficam em z = -1
   (frequência de Nyquist), o que garante atenuação máxima nessa
   frequência.

4. INTERPRETAÇÃO FÍSICA: Os polos próximos ao círculo unitário
   correspondem a ressonâncias do sistema — frequências onde o
   ganho é amplificado. Os zeros correspondem a anti-ressonâncias,
   onde o ganho é anulado.

5. PROJETO SEGURO: Na prática, recomenda-se manter os polos com
   módulo suficientemente menor que 1 para garantir robustez
   numérica, especialmente em sistemas embarcados.
""")
