# Discussão Técnica — Filtros Digitais (Estudo Dirigido Parte 4)

## Relação entre Teoria e Prática

As simulações realizadas neste estudo dirigido permitiram verificar experimentalmente os conceitos teóricos fundamentais sobre filtros digitais. A seguir, apresenta-se uma síntese das principais observações.

---

## Filtros FIR vs IIR — Visão Geral

| Característica       | FIR                                  | IIR                                    |
|----------------------|--------------------------------------|----------------------------------------|
| Resposta ao impulso  | Finita (N amostras)                  | Infinita (decai exponencialmente)      |
| Estabilidade         | Sempre estável                       | Depende da posição dos polos           |
| Fase linear          | Sim (com coeficientes simétricos)    | Geralmente não                         |
| Ordem necessária     | Alta para boa seletividade           | Baixa para boa seletividade            |
| Custo computacional  | Alto (muitas multiplicações)         | Baixo (poucas multiplicações)          |
| Atraso de grupo      | Constante                            | Variável com a frequência              |

---

## Principais Conclusões por Questão

### Q1 – Filtragem seletiva de frequências
Demonstrou-se que um filtro passa-baixa é capaz de remover seletivamente componentes de alta frequência, mantendo intactas as de baixa frequência. Este é o princípio fundamental de toda filtragem digital.

### Q2 e Q3 – Redução de ruído (FIR vs IIR)
Ambos os filtros conseguem reduzir ruído branco de forma eficiente. O filtro IIR atinge desempenho similar com ordem muito menor, validando a teoria sobre eficiência computacional dos filtros recursivos.

### Q4 – Respostas em frequência
A comparação direta confirmou que filtros IIR de baixa ordem possuem transições tão abruptas quanto FIR de ordem elevada. O Butterworth apresenta banda de passagem maximamente plana.

### Q5 – Polos e zeros
A visualização no plano Z confirmou que todos os polos dos filtros Butterworth ficam dentro do círculo unitário, garantindo estabilidade BIBO. Filtros de ordem mais alta têm polos mais próximos do círculo, tornando-os mais sensíveis a erros de quantização.

### Q6 – Resposta ao impulso
A diferença fundamental entre FIR e IIR foi demonstrada visualmente: a resposta do FIR se encerra após N amostras, enquanto a do IIR decai exponencialmente sem nunca atingir zero exato. A realimentação é a causa dessa diferença.

### Q7 – Filtro passa-faixa
O filtro passa-faixa demonstrou a capacidade de isolar uma frequência específica de um sinal composto, conceito fundamental em aplicações como receptores de rádio e análise espectral.

### Q8 – Resposta de fase
Confirmou-se que filtros FIR com coeficientes simétricos possuem fase linear exata (curva de fase é uma reta), enquanto filtros IIR apresentam fase não linear, especialmente na região de transição.

### Q9 – Atraso de grupo
O atraso de grupo constante dos filtros FIR foi verificado numericamente. Nos filtros IIR, o atraso varia significativamente com a frequência, sendo máximo na região de corte — fator crítico em telecomunicações.

### Q10 – Aplicação prática (sensor de temperatura)
A simulação de um cenário real de monitoramento agrícola demonstrou a eficácia da filtragem digital na remoção de ruído e interferências, permitindo medições confiáveis para tomada de decisão.

---

## Resposta ao Problema Norteador (PBL)

**Pergunta:** *Como projetar e validar filtros digitais capazes de reduzir os ruídos presentes nos sinais sem comprometer as informações relevantes necessárias para a tomada de decisão?*

### Estratégia de Projeto

1. **Análise espectral do sinal**: Antes de projetar o filtro, é fundamental analisar o espectro do sinal adquirido para identificar as faixas de frequência que contêm informação útil e as faixas dominadas por ruído. Na Questão 10, identificamos que a informação de temperatura está em frequências muito baixas (< 1 Hz), enquanto o ruído ocupa frequências mais altas.

2. **Escolha do tipo de filtro**:
   - Se a preservação da forma temporal do sinal é crítica → **FIR** (fase linear).
   - Se o recurso computacional é limitado e a distorção de fase é tolerável → **IIR**.
   - Para sensores agrícolas com variações lentas, ambos são adequados.

3. **Definição da frequência de corte**: A frequência de corte deve ser escolhida de forma a:
   - Estar acima da máxima frequência de interesse do sinal.
   - Estar abaixo das frequências de ruído e interferência.
   - Na prática, é necessário conhecer a dinâmica da grandeza medida.

4. **Validação**: A validação do filtro deve incluir:
   - Análise da resposta em frequência (o filtro atende às especificações?).
   - Teste com sinal conhecido (RMSE, SNR antes e depois).
   - Verificação do atraso introduzido (aceitável para a aplicação?).
   - Análise de estabilidade (para filtros IIR: todos os polos dentro do círculo unitário?).

### Exemplo Concreto

Na Questão 10, demonstramos que um filtro passa-baixa com fc = 5 Hz aplicado a um sensor de temperatura amostrado a 100 Hz:
- Removeu eficientemente o ruído eletrônico e a interferência da rede.
- Reduziu o RMSE da medição significativamente.
- Preservou a dinâmica real da temperatura.
- Introduziu um atraso aceitável para aplicações de monitoramento.

### Considerações para Implementação em Sistemas Embarcados

Em um sistema de monitoramento agrícola real, os filtros digitais seriam implementados em um microcontrolador. Nesse contexto:
- Filtros IIR de ordem 2 a 4 são frequentemente preferidos pelo baixo custo computacional.
- A aritmética de ponto fixo exige cuidado com a precisão dos coeficientes.
- Filtros em cascata de seções de segunda ordem (SOS) melhoram a estabilidade numérica.
- O pré-processamento por filtragem digital pode melhorar significativamente a precisão de modelos TinyML embarcados.

---

## Referências

- OPPENHEIM, A. V.; SCHAFER, R. W. *Discrete-Time Signal Processing*. 3ª ed. Pearson, 2010.
- PROAKIS, J. G.; MANOLAKIS, D. G. *Digital Signal Processing: Principles, Algorithms and Applications*. 4ª ed. Pearson, 2006.
- HAYKIN, S.; VAN VEEN, B. *Sinais e Sistemas*. Bookman, 2001.
- Documentação SciPy — scipy.signal: https://docs.scipy.org/doc/scipy/reference/signal.html
