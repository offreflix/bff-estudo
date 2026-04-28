## 1. As APIs de Base (Downstream)

Como você usará **SQLite**, terá a persistência necessária sem a complexidade de configurar um servidor de banco de dados.

- **API de Usuário:** Foque em retornar dados básicos (ID, nome, avatar, preferências).
- **API de Produtos:** Retorne lista de itens, preços e estoque.
- **Dica:** No FastAPI, use o `Uvicorn` em portas diferentes para cada uma (ex: `8001` e `8002`) para simular o ambiente de microserviços.

---

## 2. O BFF Mobile (Kotlin + GraphQL)

Esta é a parte mais interessante do projeto. O uso de GraphQL para mobile é uma escolha clássica para evitar o _over-fetching_ (baixar dados demais) e economizar bateria/dados do dispositivo.

- **FastAPI + Strawberry:** Para implementar GraphQL no FastAPI, a biblioteca **Strawberry** é atualmente a mais moderna e fácil de usar.
- **A "Mágica":** No BFF, você criará um `Query` que, por baixo dos panos, faz requisições HTTP para as APIs de Usuário e Produtos, consolida tudo e entrega apenas o que o Kotlin pediu.
- **Kotlin (Apollo Client):** Use o Apollo no Android para consumir esse endpoint GraphQL de forma tipada.

---

## 3. O BFF Web (Astro + REST)

O Astro brilha ao lidar com APIs REST, especialmente se você utilizar SSR (Server-Side Rendering).

- **REST Puro:** Aqui você pode focar na simplicidade. Crie endpoints como `GET /dashboard` que já trazem os dados do usuário e os produtos recomendados prontos para o Astro renderizar.
- **Astro:** Aproveite os "Astro Actions" ou o `fetch` diretamente no frontmatter dos componentes para buscar os dados do seu BFF REST antes da página carregar no navegador.

---

## 4. Onde o estudo fica "Pro"

Para elevar o nível do projeto, tente implementar esses três conceitos transversais:

1.  **Tratamento de Erros:** O que o BFF Mobile deve responder se a API de Produtos estiver fora do ar, mas a de Usuários estiver ok? (No GraphQL, você pode retornar erros parciais).
2.  **Transformação de Dados:** O preço na API de base pode ser um `float` (ex: `29.90`), mas o seu BFF Web pode formatar isso para uma string `R$ 29,90` antes de enviar ao Astro.
3.  **Latência:** Tente usar `httpx.AsyncClient` no FastAPI para disparar as chamadas para as duas APIs de base ao mesmo tempo, em vez de esperar uma terminar para começar a outra.

### Resumo da Stack Sugerida:

- **Backends:** FastAPI + SQLite.
- **BFF Mobile:** FastAPI + Strawberry (GraphQL).
- **BFF Web:** FastAPI + REST.
- **Frontends:** Astro (Web) e Kotlin (Mobile).

Essa separação clara entre "quem fornece o dado" (APIs de base) e "quem prepara o dado para a tela" (BFFs) é exatamente o que define um arquiteto de sistemas eficiente.
