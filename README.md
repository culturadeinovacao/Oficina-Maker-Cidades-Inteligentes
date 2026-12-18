# Oficina Maker: Cidades Inteligentes

**Protótipo de monitoramento de distância e sinalização inteligente com Raspberry Pi Pico 2 e MicroPython.**

Uma cidade inteligente utiliza informações do ambiente para apoiar decisões. Nesta oficina, os participantes constroem um sistema embarcado capaz de medir a distância até um objeto por meio de um sensor ultrassônico HC-SR04, interpretar as medições e acionar uma sinalização visual com três LEDs. O protótipo representa a lógica fundamental de muitos sistemas urbanos: **sensoriamento → processamento → decisão → atuação**.

A atividade é um modelo didático de automação local, não um sistema de IoT completo nem um equipamento de segurança para uso em vias públicas.

![Montagem original da oficina no simulador Wokwi (referência visual; consultar as orientações de alimentação e proteção do ECHO para o circuito físico)](docs/montagem-original.webp)

> **Atenção:** a imagem apresenta a versão original da simulação. Para hardware real, consulte obrigatoriamente a seção [Montagem física](#montagem-física); não conecte diretamente a saída ECHO de 5 V ao GPIO da Pico.

## Informações da oficina

| Item | Descrição |
| :--- | :--- |
| Área | Cultura maker, sistemas embarcados e automação |
| Público sugerido | Anos finais do ensino fundamental, ensino médio e iniciantes |
| Nível | Introdutório |
| Duração sugerida | 90–120 minutos |
| Hardware | Raspberry Pi Pico 2 (adaptável à Pico 2 W) |
| Linguagem | MicroPython |
| Ambiente | Wokwi ou Thonny |
| Autoria da proposta e do código original | Matheus Teixeira |

## Objetivos de aprendizagem

- Compreender a relação entre tempo de propagação de uma onda sonora e distância.
- Identificar entradas e saídas digitais de um microcontrolador.
- Estruturar um algoritmo com repetição, funções e condições encadeadas.
- Converter dados de um sensor em estados de sinalização.
- Avaliar a influência da calibração e de falhas de medição.
- Propor aplicações urbanas e reconhecer as limitações do protótipo.

## Materiais

| Quantidade | Componente |
| --: | :--- |
| 1 | Raspberry Pi Pico 2 ou Pico 2 W com MicroPython |
| 1 | Sensor ultrassônico HC-SR04 convencional (5 V) |
| 1 de cada | LED verde, amarelo e vermelho |
| 3 | Resistores de 220 Ω para LEDs |
| 1 | Resistor de 2,2 kΩ (divisor de tensão do ECHO, hardware real) |
| 1 | Resistor de 3,3 kΩ (divisor de tensão do ECHO, hardware real) |
| 1 | Protoboard |
| Conforme montagem | Jumpers e cabo USB de dados |

No Wokwi, todos os componentes são virtuais. O divisor é obrigatório neste roteiro ao usar um módulo HC-SR04 com ECHO de 5 V no hardware real.

## Como funciona

O microcontrolador envia ao pino TRIG um pulso de 10 µs. O HC-SR04 emite ondas ultrassônicas e mantém o pino ECHO em nível alto durante um intervalo relacionado ao tempo de ida e volta do som. O programa converte esse intervalo em distância.

A aproximação da velocidade do som no ar utilizada nesta oficina é:

$$v = 331{,}3 + 0{,}606T$$

Em que $v$ é a velocidade em m/s e $T$ é a temperatura em °C. Para $T=20$ °C, temos $v=343{,}42$ m/s, ou $0{,}034342$ cm/µs.

$$d = \frac{\Delta t \cdot v}{2}$$

O fator 2 considera a trajetória de ida e volta. A conversão no código utiliza cm e µs. Uma medição de 10.000 µs corresponde, antes da calibração, a aproximadamente 171,71 cm.

Na proposta original da oficina, a correção experimental é feita dividindo a distância por 1,01:

$$d_{calibrada} = \frac{d_{medida}}{1{,}01}$$

Esse fator exemplifica um ajuste de ganho, correspondente à hipótese de que a distância medida é 1% maior que a referência. Ele não é uma constante universal do sensor: deve ser obtido ou reavaliado mediante medições. Na simulação, as leituras após a correção podem diferir do valor indicado no controle do Wokwi.

## Lógica de sinalização

O programa utiliza a distância **calibrada** como entrada.

| Distância | Estado | Saída |
| :--- | :--- | :--- |
| d < 250 cm | Normal | LED verde aceso |
| 250 cm ≤ d < 380 cm | Atenção | LED amarelo pisca |
| d ≥ 380 cm | Alerta | LED vermelho pisca mais rapidamente |
| Sem eco válido | Erro de medição | Os três LEDs piscam juntos |

Os limites são escolhas didáticas e podem ser alterados no código. Neste protótipo, distâncias maiores representam níveis maiores de atenção. A interpretação depende do problema urbano e da posição do sensor. Por exemplo, em um modelo de monitoramento de nível mínimo de um reservatório, a distância entre o sensor superior e a superfície aumenta à medida que o nível diminui. Em um estacionamento, o significado seria diferente e exigiria modificar a lógica.

## Conexões

| Componente | Pino ou conexão |
| :--- | :--- |
| HC-SR04 TRIG | GP15 |
| HC-SR04 ECHO | GP14 **via divisor no circuito físico** |
| HC-SR04 VCC | VBUS (5 V, quando a Pico é alimentada por USB) |
| HC-SR04 GND | GND comum |
| LED verde (ânodo) | GP13 |
| LED amarelo (ânodo) | GP12 |
| LED vermelho (ânodo) | GP11 |
| Cátodo de cada LED | GND, através de seu resistor de 220 Ω |

Os valores GP são a numeração dos GPIOs, não a numeração física dos pinos da placa.

### Simulação no Wokwi

1. Abra o [Wokwi](https://wokwi.com/projects/new/micropython-pi-pico) e selecione um projeto MicroPython com Pico 2 (se necessário, ajuste o projeto para essa placa).
2. Copie o conteúdo de `diagram.json` e `main.py` para os arquivos correspondentes.
3. Crie `sensor.py` no projeto e copie seu conteúdo.
4. Inicie a simulação e observe os LEDs e o terminal.
5. Clique no HC-SR04 e altere a distância pelo controle do simulador, de 2 a 400 cm.

Teste posições afastadas dos limites para identificar facilmente os estados, como 100, 300 e 400 cm. Para testar os limites exatos, observe a distância **calibrada** no terminal.

> O arquivo `diagram.json` é destinado à simulação e usa ligação direta do ECHO ao GPIO virtual. Não reproduza essa conexão no hardware físico com um HC-SR04 de 5 V.

### Montagem física

Desligue a alimentação USB antes de montar ou modificar o circuito. Alimente o HC-SR04 convencional pelo VBUS (5 V quando há alimentação USB) e compartilhe o GND com a Pico. A GPIO da Pico 2 opera em 3,3 V; proteja a entrada GP14 com um divisor resistivo.

```text
HC-SR04 ECHO (5 V) ─── [2,2 kΩ] ───┬── GP14 (Pico 2)
                                    │
                                 [3,3 kΩ]
                                    │
                                   GND
```

Para uma saída nominal de 5 V, o divisor produz aproximadamente 3,0 V no GPIO. Confira a especificação do seu módulo, a tensão e a continuidade das conexões antes de energizar. O TRIG é comandado pelo GPIO de 3,3 V: confirme que o nível alto é reconhecido pelo módulo utilizado. Não use um módulo comum de 5 V alimentado pelo pino 3V3 como substituto de uma adaptação de nível.

Com a Pico conectada por USB, selecione o interpretador MicroPython correto no Thonny, salve `sensor.py` e `main.py` no dispositivo (não somente no computador) e execute o programa. Posicione um objeto plano diante do sensor e acompanhe os dados pelo terminal.

## Roteiro experimental

1. Observe a montagem e identifique o sensor como entrada e os LEDs como saídas.
2. Execute o projeto e anote as leituras em três posições diferentes.
3. Relacione cada distância com o estado de sinalização correspondente.
4. Modifique os valores de `LIMITE_ATENCAO` e `LIMITE_ALERTA` e preveja as mudanças.
5. Compare as leituras com distâncias de referência, investigando o fator de calibração.
6. Proponha uma aplicação urbana que utilize esse sistema e explique quais adaptações seriam necessárias.

Para registro experimental e mediação, veja o [guia do educador](docs/guia-do-educador.md).

## Organização do projeto

```text
oficina-maker-cidades-inteligentes/
├── README.md
├── main.py
├── sensor.py
├── diagram.json
├── docs/
│   ├── montagem-original.webp
│   └── guia-do-educador.md
└── tests/
    └── test_logic.py
```

- `main.py`: controle dos LEDs, classificação e ciclo de execução.
- `sensor.py`: geração do pulso, medição, cálculo e calibração de distância.
- `diagram.json`: componentes e conexões da simulação.
- `tests/test_logic.py`: verificações em Python de mesa com hardware simulado; não substituem teste no Wokwi ou ensaio elétrico.

## Desafios de extensão

- **Estacionamento inteligente:** inverter a lógica para sinalizar aproximação e adaptar as faixas à escala da maquete.
- **Monitoramento de nível:** medir a diferença entre a altura de referência e a distância medida.
- **Calibração experimental:** coletar pares distância de referência × distância medida, estimar erro e propor uma correção.
- **Estabilidade:** implementar média móvel ou histerese para reduzir oscilações nas proximidades dos limites.
- **IoT:** utilizar uma Pico 2 W e transmitir medições a um painel de monitoramento, sem alterar a função do sensor.

## Referências técnicas

- [Wokwi — referência do HC-SR04](https://docs.wokwi.com/parts/wokwi-hc-sr04)
- [Documentação da Raspberry Pi — placas Pico](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html)
- [MicroPython — funções de hardware e time_pulse_us](https://docs.micropython.org/en/latest/library/machine.html)

**Créditos:** proposta pedagógica, autoria do projeto original e montagem original: Matheus Teixeira. Esta versão acrescenta documentação, proteção elétrica recomendada e tratamento de falhas. A duração, o público sugerido e os exemplos de aplicação são propostas de mediação para revisão institucional. Licença e identidade institucional a definir antes da publicação.
