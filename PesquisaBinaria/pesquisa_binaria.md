# Pesquisa Binária

A pesquisa binária é um algoritmo de busca que retorna a posição de um item em uma lista ordenada.  
Esse algoritmo divide a lista ao meio a cada tentativa, descartando metade dos elementos que não podem conter o valor buscado.

Ela funciona com uma espécie de "chute padronizado": o algoritmo sempre verifica o elemento do meio da lista.

---

## Por que a pesquisa binária é mais eficiente do que a pesquisa sequencial?

A pesquisa sequencial percorre a lista item por item, verificando se o valor atual é igual ao item buscado.

Já a pesquisa binária:
- verifica apenas o elemento do meio
- descarta metade da lista a cada tentativa

Isso torna a busca muito mais eficiente.

### Comparação de complexidade:

- **Pesquisa sequencial:**  
  Pior caso → `O(n)` (precisa verificar todos os elementos)

- **Pesquisa binária:**  
  Pior caso → `O(log₂ n)`

### Exemplo:

Em uma lista com 256 elementos:

- Pesquisa sequencial:  
  Pode levar até **256 tentativas**

- Pesquisa binária:  
  Leva no máximo **8 tentativas**, pois:

  log₂(256) = 8

---

## Por que a lista deve estar ordenada?

Enquanto a pesquisa sequencial funciona com qualquer lista, a pesquisa binária exige que os elementos estejam ordenados.

Isso acontece porque o algoritmo assume que:

- Se o valor do meio for maior que o item buscado → o item está à esquerda  
- Se for menor → o item está à direita  

Se a lista não estiver ordenada, essa lógica deixa de ser válida.

### Problema em listas não ordenadas:

Ao descartar metade da lista, o algoritmo pode eliminar justamente a parte onde o item está.

Isso torna o resultado **incorreto e não confiável**.

---

## Quando usar pesquisa binária vs pesquisa sequencial?

A escolha entre pesquisa binária e pesquisa sequencial depende do contexto de uso e das características dos dados.

### Use pesquisa binária quando:
- A lista estiver **ordenada**
- Houver **muitas buscas** no mesmo conjunto de dados
- Os dados forem **grandes**
- A estrutura permitir acesso rápido por índice (como arrays ou listas)

> Exemplo: sistemas de busca, catálogos grandes, índices de banco de dados

---

### Use pesquisa sequencial quando:
- A lista **não estiver ordenada**
- O conjunto de dados for **pequeno**
- Houver **poucas buscas**
- A estrutura não permitir acesso direto por índice (como listas encadeadas)

> Exemplo: validações simples, listas pequenas, dados em tempo real

---

## Comparação de estratégias

| Situação | Melhor escolha |
|--------|--------|
| Lista grande e ordenada | Pesquisa binária |
| Lista desordenada (uma busca) | Pesquisa sequencial |

---

## Conclusão

A pesquisa binária é extremamente eficiente, mas depende de uma condição fundamental:

> A lista precisa estar ordenada.

Sem isso, o algoritmo não funciona corretamente.