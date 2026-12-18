# Guia do educador — Oficina Maker: Cidades Inteligentes

## Intencionalidade pedagógica

A atividade apresenta um sistema ciberfísico elementar: uma grandeza do mundo físico é medida, transformada em dado e interpretada por uma regra de decisão que produz uma ação no ambiente. O propósito não é reproduzir um semáforo de trânsito, mas explicar como sensores e algoritmos podem sustentar monitoramento e automação urbana.

Como problema disparador, apresente a situação de uma infraestrutura que tem uma faixa operacional conhecida e precisa indicar quando uma medida se aproxima de um limite. Um modelo de reservatório com alerta de nível baixo é um exemplo compatível com a lógica original. Pergunte como determinar o que deve ser considerado normal e por que o sistema não deve reportar normalidade quando perde a capacidade de medir.

Público sugerido: iniciantes dos anos finais do ensino fundamental, ensino médio e demais participantes com noções básicas de lógica. A profundidade matemática e a autonomia de montagem podem ser adaptadas.

## Preparação

Disponibilize um projeto Wokwi por grupo, os arquivos Python e uma tela para demonstração. Se houver bancada física, confira a alimentação, a adaptação do ECHO e os resistores dos LEDs antes de qualquer conexão à energia. Para calibração, providencie régua ou trena, superfície plana e espaço livre de obstáculos. A montagem e o software são didáticos, não homologados para aplicações urbanas críticas.

## Sequência sugerida (100 minutos)

| Etapa | Tempo | Intervenção e ação esperada |
| :--- | --: | :--- |
| Problematização | 10 min | Situar aplicações de sensores nas cidades e discutir o significado de um alerta. |
| Modelo físico | 15 min | Explicar emissão, reflexão, tempo de ida e volta e conversão de unidades. |
| Montagem e teste | 25 min | Reconhecer GP15/GP14, resistores, GND, funções dos LEDs e obter a primeira leitura. |
| Programação | 25 min | Explorar a função de medição, condição if/elif/else e os três limites de comportamento. |
| Experimentação | 15 min | Coletar dados, testar hipóteses e alterar um limiar. |
| Socialização | 10 min | Explicar uma nova aplicação, suas adaptações e uma limitação. |

## Ficha de investigação

Preencham a tabela com valores reais do teste. No Wokwi, a referência é o valor do controle de distância; no circuito físico, é a distância medida com a trena.

| Distância de referência (cm) | Distância medida (cm) | Erro assinado (cm) | Estado / LED observado |
| :---: | :---: | :---: | :---: |
| 100 | | | |
| 200 | | | |
| 300 | | | |
| 380 | | | |
| 400 | | | |

Realizem, quando possível, três ou mais medições por referência. Se a medição falhar, registrem a falha separadamente; não substituam por zero.

Erro assinado: medida − referência. Erro relativo percentual: (medida − referência) / referência × 100. Para estimar um fator de ganho, utilizem a distância **sem calibração** (configurem temporariamente o fator como 1.0) e analisem a razão medida/referência em diferentes pontos. Discutam se um único fator de correção explica todos os desvios. O modelo não corrige um eventual deslocamento constante nem variações aleatórias.

## Questões para discussão

1. Por que o tempo medido é dividido por dois?
2. Como a temperatura pode alterar a distância calculada?
3. Por que a ordem das condições no algoritmo é importante?
4. Qual é o comportamento para 249,9 cm, 250 cm, 379,9 cm e 380 cm de distância calibrada?
5. Um LED verde é informação suficiente quando o sensor para de responder? Por quê?
6. O que precisaria mudar para a lógica representar uma vaga de estacionamento?
7. Quais limites e medidas de proteção um protótipo real exigiria antes de se tornar parte de infraestrutura urbana?

## Evidências de aprendizagem

| Critério | Evidência esperada |
| :--- | :--- |
| Compreensão conceitual | Explica a relação entre tempo, velocidade e distância. |
| Montagem | Identifica entradas, saídas, polaridades e adaptações de tensão. |
| Lógica | Prevê o estado para diferentes leituras e modifica limites coerentemente. |
| Investigação | Registra referências, medidas, erro e interpreta possíveis causas. |
| Aplicação | Propõe um problema urbano concreto e reconhece limitações técnicas. |

## Adaptações e cuidados

Para iniciantes, concentre o trabalho em ligar LEDs, observar o terminal e modificar limiares. Para grupos avançados, explore a calibragem linear, propagação de erro, estabilidade do estado, temporização não bloqueante e comunicação sem fio. A atividade utiliza pausas com sleep para tornar a lógica dos LEDs visível; isso também limita a frequência de atualização. Em uma aplicação que exija amostragem frequente, o próximo passo é substituir essas pausas por uma máquina de estados temporal.

O sistema acusa ausência de eco por meio de três LEDs piscando juntos. Isso introduz a distinção entre um alerta decorrente de uma medida e um diagnóstico de falha. Medições ultrassônicas também dependem de geometria, material, temperatura e interferências; o tratamento do timeout não resolve todos os erros possíveis.
