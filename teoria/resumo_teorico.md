# Resumo Teórico — Filtros Digitais

## 1. Conceito de Filtro Digital

Um filtro digital é um sistema que recebe um sinal discreto na entrada e produz, na saída, uma versão modificada desse sinal. A modificação consiste em atenuar, amplificar ou eliminar determinadas faixas de frequência presentes no sinal original. Na prática, isso permite, por exemplo, remover um ruído de alta frequência de uma medição de temperatura, ou isolar a faixa de voz humana em uma gravação de áudio.

Matematicamente, o filtro digital opera por meio de uma equação de diferenças que relaciona amostras passadas e presentes da entrada e da saída. Como o processamento ocorre inteiramente no domínio discreto, toda a operação pode ser realizada em software (em um microcontrolador, DSP ou computador), o que confere grande flexibilidade ao projetista: para alterar o comportamento do filtro, basta modificar seus coeficientes, sem necessidade de trocar componentes físicos.

## 2. Diferenças entre Filtros FIR e IIR

Existem duas grandes famílias de filtros digitais: **FIR** (*Finite Impulse Response*) e **IIR** (*Infinite Impulse Response*). A distinção fundamental reside na duração da resposta ao impulso de cada um.

O **filtro FIR** calcula a saída usando apenas amostras presentes e passadas da entrada (não há realimentação). Quando excitado por um impulso unitário, sua resposta dura um número finito de amostras — daí o nome. Suas principais vantagens são a estabilidade garantida (pois não possui polos fora da origem) e a possibilidade de se obter fase linear exata, propriedade essencial quando a forma temporal do sinal deve ser preservada. A desvantagem é que, para atingir uma seletividade espectral acentuada, o filtro FIR geralmente precisa de uma ordem elevada, o que implica maior custo computacional.

O **filtro IIR**, por sua vez, utiliza tanto amostras da entrada quanto amostras passadas da própria saída (realimentação). Essa recursão faz com que, teoricamente, a resposta ao impulso se estenda ao infinito, embora na prática ela decaia até tornar-se desprezível. A grande vantagem do IIR é que ele pode alcançar uma resposta em frequência bastante seletiva com ordens muito menores que um FIR equivalente, reduzindo o número de operações por amostra. A contrapartida é que a presença de realimentação traz risco de instabilidade e geralmente impede a obtenção de fase linear.

## 3. Resposta em Frequência

A resposta em frequência de um filtro, H(e^{jω}), descreve como o sistema modifica cada componente senoidal presente no sinal de entrada. Ela possui duas partes: a **resposta de magnitude** (ou ganho) e a **resposta de fase**.

A resposta de magnitude indica o fator de amplificação ou atenuação aplicado a cada frequência. É por meio dela que classificamos os filtros em passa-baixa, passa-alta, passa-faixa e rejeita-faixa. Fisicamente, quando passamos um sinal composto por várias senoides através de um filtro passa-baixa, as senoides de frequência abaixo da frequência de corte passam praticamente sem alteração, enquanto aquelas acima da frequência de corte são fortemente atenuadas.

## 4. Resposta de Fase e Fase Linear

A resposta de fase indica o deslocamento angular que cada componente senoidal sofre ao atravessar o filtro. Se a fase é proporcional à frequência (ou seja, a curva de fase é uma reta), dizemos que o filtro possui **fase linear**. Nessa condição, todas as componentes senoidais sofrem o mesmo atraso temporal, de modo que a forma de onda do sinal é preservada — apenas deslocada no tempo.

Quando a fase não é linear, componentes de frequências diferentes são atrasadas de forma desigual, o que causa distorção na forma do sinal. Essa distorção de fase pode ser tolerável em aplicações de áudio simples, mas é crítica em telecomunicações digitais, onde pulsos de dados devem manter sua forma para serem corretamente demodulados. Filtros FIR com coeficientes simétricos ou antissimétricos garantem fase linear exata; filtros IIR, em geral, não possuem essa propriedade.

## 5. Atraso de Grupo

O atraso de grupo é definido como a derivada negativa da fase em relação à frequência: τ(ω) = −dφ(ω)/dω. Fisicamente, ele representa o atraso temporal (em amostras) que a envoltória de um sinal de banda estreita sofre ao passar pelo filtro.

Em um filtro com fase linear, o atraso de grupo é constante para todas as frequências, significando que todas as componentes do sinal são atrasadas igualmente. Em filtros IIR, o atraso de grupo geralmente varia com a frequência, podendo ser muito grande nas proximidades da frequência de corte. Em sistemas de comunicação, um atraso de grupo não uniforme provoca dispersão temporal dos pulsos transmitidos, prejudicando a qualidade da recepção.

## 6. Estabilidade de Filtros Digitais

Um sistema discreto LTI é considerado estável no sentido BIBO (*Bounded Input, Bounded Output*) quando qualquer entrada limitada produz uma saída também limitada. Para filtros FIR, a estabilidade é sempre garantida, pois a resposta ao impulso tem duração finita e a soma dos seus valores absolutos é necessariamente finita.

Para filtros IIR, a estabilidade depende da posição dos polos da função de transferência no plano Z. O sistema é estável se, e somente se, todos os polos estiverem localizados estritamente dentro do círculo unitário (|z| < 1). Um polo sobre o círculo unitário corresponde a uma oscilação permanente, e um polo fora do círculo unitário produz uma saída que cresce sem limite. A análise do diagrama de polos e zeros é, portanto, uma ferramenta essencial no projeto de filtros IIR.

## 7. Aplicações Práticas de Filtros Digitais

Filtros digitais estão presentes em praticamente todos os sistemas eletrônicos modernos. Algumas aplicações relevantes incluem:

- **Redução de ruído em sensores**: em sistemas de monitoramento (agrícola, industrial, biomédico), os sinais adquiridos frequentemente contêm ruídos provenientes de interferência eletromagnética ou do próprio circuito eletrônico. Filtros passa-baixa permitem suavizar essas medições sem eliminar a dinâmica real da grandeza medida.
- **Processamento de áudio**: equalizadores, cancelamento de eco e supressão de ruído utilizam filtros digitais para manipular o espectro do sinal de áudio em tempo real.
- **Telecomunicações**: filtros de conformação de pulso, filtros casados e filtros de canal são fundamentais para garantir a integridade dos dados transmitidos.
- **Pré-processamento para TinyML**: em dispositivos embarcados com recursos limitados, filtros digitais simples condicionam sinais de sensores antes da inferência por modelos de aprendizado de máquina, melhorando a precisão com baixo custo computacional.

---

**Referências:**
- OPPENHEIM, A. V.; SCHAFER, R. W. *Discrete-Time Signal Processing*. 3ª ed. Pearson, 2010.
- PROAKIS, J. G.; MANOLAKIS, D. G. *Digital Signal Processing: Principles, Algorithms and Applications*. 4ª ed. Pearson, 2006.
- HAYKIN, S.; VAN VEEN, B. *Sinais e Sistemas*. Bookman, 2001.
