# Estudo Dirigido — Parte 4: Filtros Digitais

## Descrição

Este repositório contém a resolução completa do Estudo Dirigido — Parte 4 da disciplina de Processamento Digital de Sinais, abordando os fundamentos de **Filtros Digitais** (FIR e IIR).

## Estrutura do Repositório

```
estudo_dirigido_pds_parte_4/
│
├── README.md                          # Este arquivo
│
├── teoria/
│   └── resumo_teorico.md              # Resumo teórico individual
│
├── simulacoes/
│   ├── questao_01_passa_baixa_senoides.py   # Q1: Filtro passa-baixa em sinal com 2 senoides
│   ├── questao_02_fir_ruido.py              # Q2: FIR para redução de ruído branco
│   ├── questao_03_iir_butterworth.py        # Q3: IIR Butterworth vs FIR
│   ├── questao_04_comparacao_fir_iir.py     # Q4: Comparação de respostas em frequência
│   ├── questao_05_polos_zeros.py            # Q5: Diagrama de polos e zeros
│   ├── questao_06_resposta_impulso.py       # Q6: Resposta ao impulso FIR vs IIR
│   ├── questao_07_passa_faixa.py            # Q7: Filtro passa-faixa
│   ├── questao_08_fase.py                   # Q8: Resposta de fase e fase linear
│   ├── questao_09_atraso_grupo.py           # Q9: Atraso de grupo
│   └── questao_10_aplicacao_sensor.py       # Q10: Aplicação prática (sensor)
│
└── resultados/
    ├── discussao_tecnica.md             # Discussão técnica + resposta ao PBL
    ├── questao_01.png                   # (gerado ao executar os scripts)
    ├── questao_02.png
    ├── ...
    └── questao_10.png
```

## Conteúdos Abordados

- Filtros FIR e IIR
- Resposta ao impulso
- Resposta em frequência (magnitude e fase)
- Polos e zeros no plano Z
- Fase linear
- Atraso de grupo
- Estabilidade BIBO
- Custo computacional
- Aplicações práticas (monitoramento agrícola, sensores, telecomunicações)

## Como Executar as Simulações

### Pré-requisitos

```bash
pip install numpy scipy matplotlib
```

### Executando

Cada questão é um script Python independente. Para executar, navegue até a pasta `simulacoes/` e rode:

```bash
cd simulacoes
python questao_01_passa_baixa_senoides.py
python questao_02_fir_ruido.py
# ... e assim por diante
```

Os gráficos serão salvos automaticamente na pasta `resultados/` e também exibidos na tela.



## Tecnologias Utilizadas

- **Python 3.x**
- **NumPy** — operações numéricas e FFT
- **SciPy** — projeto de filtros (firwin, butter), análise (freqz, group_delay, tf2zpk)
- **Matplotlib** — visualização de resultados

## Referências

- OPPENHEIM, A. V.; SCHAFER, R. W. *Discrete-Time Signal Processing*. 3ª ed. Pearson, 2010.
- PROAKIS, J. G.; MANOLAKIS, D. G. *Digital Signal Processing*. 4ª ed. Pearson, 2006.
- HAYKIN, S.; VAN VEEN, B. *Sinais e Sistemas*. Bookman, 2001.
