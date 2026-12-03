# Solicitação de cotação — sacos e sacolas kraft

Modelo para abordar **novo** fornecedor de kraft. A grade de medidas e as faixas de
quantidade saíram da base atual (Embaré e Olimac), de propósito: resposta nesse formato
entra direto no comparativo, sem conversão.

Criado em 03/12/2026.

## Por que a grade é essa

| Vem de | O que define |
|---|---|
| Embaré Kraft | Os cinco tamanhos GG, G2, G1, M e P, nas versões saco e sacola |
| Gráfica Olimac | O formato de delivery 16,5 × 32,5 × 25,5 e as faixas 500 / 1.000 / 5.000 / 10.000 |
| Lacunas das duas | As 11 perguntas obrigatórias — cada uma é um dado que hoje falta em pelo menos um dos dois |

As três perguntas que mais importam são **imposto incluso**, **impressão inclusa** e
**gramatura**. Sem elas o preço unitário não é comparável: a Olimac cota com imposto
embutido e gramatura declarada (110 g), a Embaré não declarou nenhum dos dois.

E pedir as **duas versões na mesma medida** resolve o furo que travou o comparativo atual:
da Embaré só temos preço de saco sem alça, da Olimac só de sacola com alça no GG.

## Regra ao enviar

Não informar os preços que já temos. Quem recebe um preço de referência cota em cima dele,
e aí a cotação não serve para comparar — serve para confirmar o que já se paga.

---

## Texto

**Assunto:** Cotação — sacos e sacolas kraft personalizados, compra recorrente

> Olá, bom dia.
>
> Trabalho com comunicação visual e compro embalagem personalizada de forma recorrente.
> Estou ampliando minha base de fornecedores de **saco e sacola kraft** e gostaria de
> incluir vocês.
>
> **O que preciso cotar** — a mesma medida em duas versões:
>
> - **SACO**, sem alça
> - **SACOLA**, com alça. Me digam qual tipo vocês fazem: torcida, fita ou outra
>
> Medidas em cm, largura × altura × fundo:
>
> | Tamanho | Medida |
> |---|---|
> | GG | 31 × 32 × 19 |
> | G2 | 28 × 38 × 15 |
> | G1 | 22 × 34 × 14 |
> | M | 22 × 32 × 12 |
> | P | 18 × 24 × 12 |
> | Delivery | 16,5 × 32,5 × 25,5 |
>
> Se alguma medida não for padrão de vocês, manda a mais próxima com a medida real que
> vocês produzem — eu comparo em cima dela.
>
> **Quantidades:** 500, 1.000, 5.000 e 10.000, por tamanho.
>
> **Impressão:** duas opções — 1 cor sobre o kraft, e 4 cores. Se as 4 cores exigirem outro
> papel, me digam qual e cotem nele.
>
> **O que a resposta precisa trazer.** São os dados que eu uso para comparar fornecedores:
>
> 1. Preço unitário em cada faixa de quantidade
> 2. Se o **imposto está incluso** no preço
> 3. Se a **impressão está inclusa** ou é cobrada à parte, e quanto
> 4. **Gramatura** do papel, e quais gramaturas vocês trabalham
> 5. Prazo de produção a partir da arte aprovada, em dias úteis
> 6. Frete para o Rio de Janeiro
> 7. Pedido mínimo
> 8. Condição de pagamento
> 9. Taxa de faca, clichê, setup ou arte, se houver
> 10. Formato de arquivo que vocês precisam para a arte
> 11. CNPJ e razão social, para eu cadastrar vocês
>
> Também queria **uma amostra física**, personalizada ou não, para avaliar papel e
> acabamento. Me digam como funciona e se tem custo.
>
> Se a grade inteira for muito trabalho de uma vez, comece pelo **GG** e pelo **M** nas
> quatro quantidades. Com isso eu já consigo comparar e a gente segue daí.
>
> Fico no aguardo. Obrigada!
>
> Juliana Becker
> julianadetommaso10@gmail.com
> (21) 99080-8756

---

## Ao receber a resposta

Lançar em `precos_embalagens.csv`, uma linha por tamanho × versão × faixa. Campos que
costumam vir em branco e precisam ser perseguidos: `gramatura`, `impostos_inclusos`,
`cores_impressao` e `alca`. Sem `unidade_venda` preenchido o preço não compara com nada.

Cadastrar o fornecedor em `fornecedores.csv` com o próximo F0xx livre.

## Controle

| Fornecedor | Canal | Enviado | Respondeu | No CSV |
|---|---|---|---|---|
|  |  | ☐ | ☐ | ☐ |
|  |  | ☐ | ☐ | ☐ |
|  |  | ☐ | ☐ | ☐ |
