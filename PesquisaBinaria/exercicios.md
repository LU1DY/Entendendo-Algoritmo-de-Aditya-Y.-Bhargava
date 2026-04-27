## Exercícios — Pesquisa Binária

### 1.1
O número máximo de etapas em uma busca binária é dado por:

log₂(n)

Para uma lista com 128 elementos:

log₂(128) = 7

Isso acontece pois, como o próprio autor cita no livro, logaritmos são o inverso da exponenciação:

- log₂(8) = 3 → 2³ = 8  
- log₂(128) = 7 → 2⁷ = 128  

Portanto, o número máximo de etapas necessárias é **7**.

---

### 1.2
Ao dobrar o tamanho da lista, teremos 256 elementos:

log₂(256) = 8

Pois: 2⁸ = 256

Assim, o número máximo de etapas passa a ser **8**.

---

### Conclusão

A busca binária cresce de forma logarítmica.  
Mesmo dobrando o número de elementos, o número de etapas aumenta apenas em **1**, resumidamente, **sempre que dobramos o número de elementos na lista, o resultado do logaritmo de base dois aumenta em 1**.