# Contexto do repositório

## Embalagens e etiquetas (`fornecedores/`)

Base de fornecedores e preços usada para cotar embalagens, etiquetas e materiais
relacionados. Ver [`fornecedores/README.md`](fornecedores/README.md) para a estrutura.

### Regra padrão para etiquetas

Quando o assunto for **etiqueta**, assumir sempre:

> **Rótulo de BOPP, impressão digital, pela base de revenda da M2 (M2 Flex).**

Exceção única: **delivery**, e só quando a Juliana especificar. Nesse caso a etiqueta é
de **papel**, porque precisa rasgar. Sem essa especificação explícita, vale o BOPP.

Não perguntar qual material a cada pedido — partir do BOPP e seguir. Se o pedido for de
delivery mas ela não disser o material, aí sim vale uma pergunta curta.

### Atenção a "M2" — o termo tem dois significados

- **M2 Flex** — a revenda, fornecedor de rótulos e base padrão para etiquetas.
- **SOS M2** — um tamanho de saco da Gráfica Olimac (16,5 × 32,5 × 25,5 cm).

Nunca confundir os dois ao ler ou escrever na base de preços.

### Regras de produção de rótulo já confirmadas

- A faca é montada por nós: montagem livre, desde que respeite **5 mm entre peças**
  (2 mm de sangria de cada peça + 1 mm de distância).
- **Imposto já incluso** nos preços de revenda da M2. Sem taxa de arte, faca ou setup.
- **Mínimo de 1 m²** na modalidade por m². Abaixo da virada, cotar por folha A3.
- A loja pede **largura e altura da peça em metros** e cobra
  `máx(1 m²; quantidade × largura × altura) × preço do m²`. O mínimo de 1 m² vale para a
  área total do item, não por peça. Linear, sem desconto por volume em nenhuma modalidade.
  Ela não pede tamanho de etiqueta nem quantidade: **a montagem é nossa**, e o ganho de
  encaixar melhor fica conosco. Rótulo redondo em fileiras alternadas rende 15,5% a mais.
- Preços conferidos na loja de produção em 01/12/2026: BOPP R$ 5,00 a folha A3 e R$ 42,00
  o m²; Couchê Brilho R$ 4,20 e R$ 37,00. Laminação R$ 4,00/m², +1 dia. Prazo 3 dias úteis.

Tabelas de aproveitamento, viradas e custo por etiqueta em
[`fornecedores/rotulos_aproveitamento.md`](fornecedores/rotulos_aproveitamento.md).

### Sacolas — dois bloqueios de prazo na Olimac

- A proposta 12716 da Olimac **venceu em 25/11/2026**. Revalidar antes de usar em orçamento.
- A janela de aprovação para entrega em dezembro fechou em 24/11: **aprovação feita agora
  entra na grade de produção de janeiro.** Se o cliente precisa em dezembro, é Embaré.
- Da Embaré falta o preço da versão **sacola com alça**, que é o número comparável, além de
  gramatura, impressão, imposto e prazo. Sem ele, não afirmar que a Embaré é mais barata.

Comparativo completo em
[`fornecedores/comparativo_sacolas.md`](fornecedores/comparativo_sacolas.md).

### Pedido de orçamento de etiqueta — rodar sempre o script

Quando a Juliana pedir orçamento, custo ou preço de etiqueta/rótulo em qualquer formulação
("preciso de um orçamento de 10.000 etiquetas 5x5, 4x4 e 3x3", "quanto custa 500 rótulos
redondos de 7 cm", "quanto sai 2.000 em couchê laminado"), **rodar
`fornecedores/orcamento.py` e responder com o resultado dele.** Nunca calcular de cabeça,
nunca responder só com a tabela estática — o script lê os preços vigentes da base, escolhe
a modalidade mais barata item a item e aplica o mínimo de 1 m².

```bash
python3 fornecedores/orcamento.py 5x5:10000 4x4:10000 3x3:10000
```

Sintaxe: um argumento por item, no formato `LARGURAxALTURA:QUANTIDADE` em cm.
Opções: `--redondo` (encaixe alternado, +15,5%), `--material couche` (padrão é bopp),
`--laminacao`, `--margem PCT` (acrescenta o preço de venda).

Aplicar os padrões sem perguntar: **BOPP, quadrado, sem laminação**. Só perguntar se ela
disser "redondo" sem a medida, ou se o pedido for de delivery sem dizer o material.

### Faca de corte

Para facas de corte existe a skill `faca-de-corte-m2`, no padrão de produção da M2 Flex.
Usar essa skill, e não improvisar, quando o pedido envolver faca.
