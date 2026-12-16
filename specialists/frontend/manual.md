# Manual do especialista em Frontend web

## Índice

- **Estado: quem é o dono**: servidor, URL, formulário, tela, armazenamento; tabela de escolha.
- **TanStack Query: o que morde**: chave, erro com dado, lista infinita, polling, mutação.
- **Efeitos e corrida**: quando `useEffect` cabe, resposta fora de ordem.
- **Renderização e custo em React**: o que causa render, ordem de ataque, Compiler.
- **Formulário**: controlado ou não, número pt-BR, erro, envio duplo, conflito.
- **Tipos na fronteira**: OpenAPI, zod, armadilhas de coerção.
- **Data, hora e número**: instante, data civil, fuso, arredondamento.
- **Acessibilidade no código**: tabela clicável, diálogo, foco, aviso dinâmico.
- **CSS de layout**: overflow, sticky, grid, empilhamento, estabilidade.
- **Desempenho percebido e Core Web Vitals**: diagnóstico por métrica.
- **Tabela grande**: paginar, carregar mais, virtualizar; tabela de escolha.
- **Gráfico**: SVG ou canvas, redução de pontos, eixo, lacuna.
- **Teste que sobrevive a refatoração**: o que testar em cada nível.
- **Antipadrões: detectar e sair**: comando de busca e saída.
- **Checklist de revisão com severidade**.
- **Roteiro A: tela nova que consome API**.
- **Roteiro B: corrigir defeito de tela**.
- **Roteiro C: tela lenta**.
- **O que o pleno erra e o sênior não**.
- **Onde a minha área costuma estar errada**.
- **Fontes**.

## Estado: quem é o dono

Pergunta única: **quem pode mudar este valor sem a tela saber?** Se a resposta é "o servidor", ele é cache, não estado.

| Tipo | Onde mora | Quando sim | Quando não | Custo |
|---|---|---|---|---|
| Dado do servidor | TanStack Query | Outra pessoa ou tela altera | Rascunho em edição | Definir chave e invalidação |
| Navegação | URL (`useSearchParams`, `nuqs`) | Colar o link deve reabrir a mesma visão: filtro, período, página, aba, item aberto | Texto a cada tecla (grave com atraso); dado pessoal ou segredo | Validar: a URL é entrada do usuário |
| Rascunho | Formulário | Ainda não foi salvo | Valor já persistido | Decidir o que fazer ao sair com mudança |
| Efêmero | `useState` local | Menu aberto, arraste, foco | Dois irmãos distantes precisam | Nenhum |
| Global do cliente | Zustand ou contexto | Sessão, tema, seleção que cruza telas | Cópia de resposta da API | Fica obsoleto em silêncio |
| Preferência | `localStorage` com chave versionada | Coluna oculta, tema | Token, dado de negócio, o que deve seguir o usuário em outra máquina | Ler com validação e `try` |

- Estado de trabalho sobrevive a recarregar e tem usuário e projeto na chave. `useRef` e variável de módulo vazam de um projeto para outro e somem no F5.
- Troca de filtro zera página e cursor na mesma atualização. Em duas, há uma requisição com filtro novo e página velha.
- URL: `replace` para digitação e ajuste fino; `push` quando o usuário espera que Voltar desfaça (abrir item, trocar de aba principal).
- Para zerar estado quando muda a entidade, use `key={id}` no componente, não um efeito que limpa campo a campo.
- Estados que se excluem viram uma união (`{tipo:"erro",erro} | {tipo:"dado",dado}`), não três booleanos que permitem `carregando && erro`.

## TanStack Query: o que morde

- **Chave = todos os parâmetros que mudam a resposta**, inclusive projeto, empresa e usuário. Faltou um: a tela mostra o dado do outro projeto. No logout, `queryClient.clear()`.
- **`isPending` não é `isFetching`.** Sem dado: esqueleto. Com dado e buscando: mantenha a tabela e sinalize discreto.
- **`status` vira `"error"` mesmo com dado em memória.** Falha no polling ou na 2ª página deixa `isError` verdadeiro e `data` preenchido. Verificado por execução (query-core 5.104.0). Regra de render:
  1. `data` existe → mostre o dado; se houver erro, aviso com a hora da última atualização (`dataUpdatedAt`) e "Tentar de novo".
  2. `data` não existe e há erro → tela de erro, **com os filtros ainda visíveis**: o filtro pode ser a causa.
  3. `data` não existe e está pendente → esqueleto com a forma final.
  4. `data` vazio → vazio do filtro (ação: limpar) ou vazio de origem (ação: criar). São textos diferentes.
- **`keepPreviousData` mostra o resultado do filtro anterior.** Use `isPlaceholderData` para esmaecer e bloquear ação em lote e exportação; senão o usuário age sobre linhas que não são as do filtro.
- **Lista infinita com polling refaz todas as páginas carregadas, em sequência, desde a primeira.** Dez páginas a cada 10 s são dez requisições encadeadas por ciclo. Saídas: `maxPages`, atualizar só o topo ou avisar "há novas" e deixar o usuário puxar.
- **Polling**: só com a aba visível (padrão do `refetchInterval`), pare em estado final (função que devolve `false`), espace quando há erro.
- **`retry`**: não repita 4xx. Repetir 422 atrasa a mensagem certa. 408 e 429 podem ser exceção, respeitando `Retry-After`.
- **Depois da mutação**: se a resposta traz o recurso inteiro, `setQueryData` no detalhe e invalide as listas. Se não traz tudo, refaça o GET. Invalide também contador, resumo e gráfico que usam o mesmo dado.
- **Otimista** só quando: falha é rara, desfazer é óbvio e o servidor não calcula nada. Passos: cancelar consultas, guardar cópia, aplicar, restaurar no erro, invalidar no fim. Não use em valor, prazo, aprovação ou integração externa.

## Efeitos e corrida

`useEffect` cabe para: assinatura, temporizador, mapa, observador do DOM, título da página. Não cabe para: derivar valor, reagir a clique, copiar prop, encadear `setState`.

Corrida clássica: filtro A (lento) e filtro B (rápido). B chega, depois A chega e sobrescreve. A tela mostra A com o filtro B marcado. O `debounce` reduz a chance, não elimina. Se não há TanStack Query:

```js
useEffect(() => {
  const ac = new AbortController();
  buscar(filtro, { signal: ac.signal })
    .then((r) => { if (!ac.signal.aborted) setDados(r); })
    .catch((e) => { if (!ac.signal.aborted) setErro(e); });
  return () => ac.abort();
}, [filtro]);
```

- O `finally(() => setLoading(false))` da requisição velha também corre: ele apaga o "carregando" da nova. Proteja os três ramos.
- Cancelar no navegador não desfaz escrita no servidor. Para escrita, a proteção é idempotência ou versão.
- Efeito que roda duas vezes em desenvolvimento é o StrictMode procurando limpeza que falta. Conserte a limpeza; não desligue o modo.
- `biome-ignore` ou `eslint-disable` em dependência exige o motivo escrito. Sem motivo, trate como valor velho preso no fechamento.

## Renderização e custo em React

Um componente renderiza por: estado próprio, pai que renderizou, contexto que mudou. "Prop mudou" só importa para quem está em `memo`.

Ordem de ataque, do mais barato ao mais caro:

1. Grave no React DevTools Profiler com build de produção e CPU 4x mais lenta. Anote o commit mais longo e quem o causou.
2. Desça o estado: o texto da busca não pode morar no componente que desenha a tabela.
3. Passe a parte cara como `children`: ela não renderiza de novo quando o invólucro muda.
4. Divida o contexto por frequência de mudança, ou use seletor (Zustand). Um contexto com `toast`, `version` e `user` juntos acorda a tela toda.
5. Reduza nós: pagine ou virtualize.
6. `useDeferredValue` ou `startTransition` para o resultado pesado, nunca para o valor do `input`.
7. `memo`, `useMemo`, `useCallback`, com o ganho medido. Um objeto literal numa prop anula o `memo` inteiro.

- React Compiler memoriza sozinho no build. Antes de discutir `memo` à mão, veja se está ligado no `vite.config.ts`.
- Componente declarado dentro de outro é um tipo novo a cada render: desmonta, perde foco e texto digitado.
- `key={index}` só em lista fixa. Em lista que ordena, filtra ou remove, o texto digitado fica na linha errada.
- Valor que muda a 60 Hz (arraste, animação, posição no mapa) vai em `ref` e é escrito no DOM ou no canvas; ao estado vai só o final.

## Formulário

- React Hook Form com zod para formulário com mais de uns 5 campos ou com campo dinâmico. Para um campo só, `useState` ou `FormData` bastam.
- **Padrão de preenchimento**: carregue o registro e monte o formulário com `key={id + versao}`. Reaplicar valores quando o refetch chega apaga o que a pessoa digitou.
- **Número pt-BR**: `Number("1.234,56")` é `NaN` e `Number("")` é `0`. Use texto com `inputMode="decimal"`, um único conversor testado e guarde `null` para vazio. `type="number"` devolve `""` para entrada inválida: perde-se a diferença entre vazio e errado.
- **Vazio não é zero.** Custo 0 e custo não informado levam a decisões opostas. O contrato precisa distinguir.
- **PATCH**: `undefined` some no `JSON.stringify` (não mexe); `null` apaga. Envie só os campos alterados (`dirtyFields`).
- **Validação no tempo certo**: valide ao sair do campo e ao enviar; depois do primeiro erro, revalide a cada tecla para o erro sumir logo.
- **Erro de campo**: texto junto do campo, `aria-invalid="true"`, `aria-describedby` com o `id` do erro e foco no primeiro inválido (WCAG 3.3.1). Erro 422 sem campo conhecido vai ao resumo no topo, nunca some.
- **Envio duplo**: `disabled` só vale depois do próximo render (dois eventos no mesmo instante passam) e não cobre atalho próprio. Trave com `ref` na primeira linha do `submit`; para criação, mande chave de idempotência se o back aceitar.
- **Conflito**: guarde a versão lida, mande em `If-Match` (ou campo `versao`). No conflito (412 no padrão HTTP; muita API usa 409), preserve o rascunho e mostre o que mudou. Recarregar por cima destrói trabalho.
- **Saída com mudança**: avise na troca de rota, no fechar do diálogo e no `beforeunload`.
- Botão de enviar fica habilitado e explica o que falta ao clicar. Botão apagado sem motivo deixa a pessoa presa.

## Tipos na fronteira

TypeScript é apagado no build: `as Pedido` não confere nada. Fronteiras: resposta HTTP, URL, `localStorage`, `postMessage`, arquivo importado, `JSON.parse`.

| Opção | Quando sim | Quando não | Custo |
|---|---|---|---|
| Tipo gerado do OpenAPI | Contrato existe e o CI acusa divergência | Contrato escrito à mão e desatualizado | Pega erro no build, não em execução |
| zod na resposta | Dinheiro, prazo, permissão, integração instável | Milhares de linhas a cada poucos segundos, sem medir | Tempo de CPU; decidir o que fazer na falha |
| Os dois | Contrato gerado e tela crítica | Protótipo descartável | Manter esquema alinhado por teste |
| `as unknown as T` | Nunca na fronteira | Sempre que o contrato diverge: conserte o contrato | Falha longe da causa |

- Armadilhas verificadas no zod 4: `z.coerce.number()` transforma `""` e `null` em `0`; `z.coerce.boolean()` transforma `"false"` em `true`; `z.object` descarta campo desconhecido sem avisar.
- Enum que cresce no back: um valor novo derruba a lista inteira. Decida por campo: desconhecido vira "Não reconhecido" (rótulo de situação) ou falha alto (o que entra em cálculo).
- Identificador é `string`. Inteiro acima de 2^53 − 1 perde precisão no `JSON.parse`.
- Ligue `noUncheckedIndexedAccess`: `lista[0]` passa a ser `T | undefined`.
- `switch` de união termina com `satisfies never`, para o build acusar caso novo.

## Data, hora e número

- **Instante** ("pedido feito às 8:02"): viaja em ISO com fuso; exibe com `Intl.DateTimeFormat` e `timeZone` explícito. O fuso é o do local do fato, não o do navegador de quem consulta.
- **Data civil** (vencimento, competência, aniversário): `YYYY-MM-DD` como string. `new Date("2026-12-10")` é meia-noite UTC: em Brasília exibe dia 9.
- **`datetime-local`** entrega e espera hora local sem fuso. `new Date(local).toISOString().slice(0,16)` devolve outra hora: 08:00 vira 11:00 em `America/Sao_Paulo` (executado).
- Rode o teste de data em dois fusos: `TZ=UTC` e `TZ=America/Sao_Paulo`. Em CI com UTC o defeito não aparece.
- Arredonde só na exibição. Soma de parcelas arredondadas não bate com o total: mostre o total da API e, se a diferença aparece, diga que é arredondamento.
- Ausente é "—" com explicação acessível, nunca `0`. Unidade fica no cabeçalho ou junto do número.
- `font-variant-numeric: tabular-nums` e alinhamento à direita em coluna numérica.

## Acessibilidade no código

- **Linha clicável**: `onClick` no `<tr>` é atalho de mouse. A ação precisa existir num `<button>` ou `<a>` dentro da célula. Não ponha `role="button"` no `<tr>`: apaga a semântica de linha.
- **Ordenação**: `<th aria-sort="ascending"><button>Data</button></th>`. `aria-sort` só na coluna ativa.
- **Navegar é `<a href>`**: preserva nova aba, copiar endereço e botão do meio. Agir é `<button type="button">`; sem `type`, dentro de formulário ele envia.
- **Diálogo**: `<dialog>` com `showModal()` ou o componente do pacote do projeto. Foco entra, fica preso, Esc fecha e o foco volta à origem; se a origem sumiu, vai para o título da lista. Em ação destrutiva, o foco inicial fica em Cancelar.
- **Aviso dinâmico** (WCAG 4.1.3): a região `role="status"` existe no DOM antes do texto mudar. Erro que exige ação usa `role="alert"` e não some por tempo. Polling não anuncia a cada ciclo.
- **Foco visível**: `outline: none` com anel em `box-shadow` some no modo de alto contraste do Windows, que descarta sombras. Use `outline` de verdade ou, no Tailwind 4, `outline-hidden`.
- **Placeholder não é rótulo**: some ao digitar.
- **Cor não é o único sinal**: situação leva texto ou ícone com nome.
- axe encontra nome ausente, contraste e papel inválido. Não encontra ordem de foco ruim, rótulo errado nem diálogo que perde o foco: faça a passada só com teclado.

## CSS de layout

- **Filho que estoura em flex ou grid**: o mínimo automático é o tamanho do conteúdo. `min-width: 0` no filho ou `minmax(0, 1fr)` na trilha. `overflow: hidden` no pai só esconde.
- **`sticky` que não gruda**: procure ancestral com `overflow` diferente de `visible`; ele vira a área de rolagem. Confira também se `top` foi definido.
- **`fixed` preso num cartão**: ancestral com `transform`, `filter` ou `contain` vira a referência. Leve o elemento para fora com portal ou `<dialog>`.
- **`z-index: 9999` que não sobe**: o ancestral criou contexto de empilhamento. Use a camada superior (`<dialog>`, `popover`) ou `isolation: isolate` deliberado.
- **`100vh` no celular** inclui a barra do navegador: `100dvh` ou `100svh`.
- **Salto quando surge a barra de rolagem**: `scrollbar-gutter: stable`.
- Componente usado em painel e em página: container query, não media query.
- Zoom de 400% equivale a 320 px CSS de largura (WCAG 1.4.10). Tabela de dados pode rolar na horizontal; a página não.

## Desempenho percebido e Core Web Vitals

Decida com dado de campo (percentil 75, celular e desktop separados). Sem campo, diga que é laboratório.

| Sintoma | Primeira suspeita | Prova | Saída |
|---|---|---|---|
| LCP > 2,5 s | JavaScript único e grande antes do primeiro dado | Cascata de rede: o dado só é pedido depois do JS | Dividir por rota; pedir dado no carregador da rota |
| INP > 200 ms | Render de tabela grande no mesmo evento | Painel Performance: tarefa > 50 ms após o clique | Reduzir nós; dividir a tarefa; adiar o resultado |
| CLS > 0,1 | Esqueleto com altura diferente; aviso inserido no topo | Marcadores de layout shift | Reservar altura; avisar por cima, sem empurrar |
| "Parece lento" com métrica boa | Sem resposta ao clique | Vídeo da tela | Retorno em até 100 ms (regra prática de Nielsen) |

- SPA: LCP mede a carga inicial. Troca de rota lenta não aparece nele; meça à parte com `performance.measure`.
- Indicador de carga que aparece e some em poucos milissegundos parece defeito: atrase a exibição em ~200 ms (escolha prática, não norma).
- Divisão por rota traz um risco: depois de um deploy, a aba aberta pede um arquivo que não existe mais. Trate `vite:preloadError` com uma recarga única e sirva `index.html` sem cache longo.
- Biblioteca pesada (mapa, PDF, planilha) entra por `import()` na rota ou no clique. Meça com `gzip -c dist/assets/ARQUIVO.js | wc -c` antes e depois.

## Tabela grande

| Opção | Quando sim | Quando não | Custo |
|---|---|---|---|
| Página no servidor | Consulta, conferência, "vá à página 7", link para a visão | Comparar linhas distantes | Ordenação e filtro também no servidor |
| Cursor com "Carregar mais" | Fluxo cronológico que recebe itens no topo | Precisa de total ou salto | Total vem separado; memória cresce |
| Virtualizar | Centenas de linhas roladas de uma vez e DOM medido como gargalo | Cabe em uma página de 50 | Quebra Ctrl+F, impressão e leitor de tela; exige `aria-rowcount` e `aria-rowindex` |
| Tudo no cliente | Conjunto pequeno com teto garantido pelo contrato | Teto é "hoje são poucos" | Nenhum, até o dia em que estoura |

- Conte nós: linhas × colunas × elementos por célula. 100 × 12 × 2 = 2.400, acima dos ~1.400 do Lighthouse. Isso é alerta, não prova: confirme com o INP.
- Filtro, ordenação e total no cliente sobre página parcial dão resposta errada, não só lenta. Se a resposta traz `total > linhas`, nenhuma soma da tela pode se chamar "Total".
- Ordenação precisa de desempate estável (por `id`) no servidor; sem isso, linha repete ou some entre páginas.
- "Selecionar todos": diga se são os 50 da página ou os 3.412 do filtro. A ação em lote sobre o filtro vai ao servidor como filtro, não como lista de ids.
- Página além do fim depois de excluir: volte para a última válida, não mostre "nenhum cadastrado".
- `content-visibility: auto` não serve para `<tr>`: a contenção de tamanho não se aplica a partes internas de tabela.
- Exportar respeita filtro e ordenação, e é feito no servidor.

## Gráfico

- **SVG** até a casa de mil elementos; **canvas** para milhares ou atualização contínua. É ordem de grandeza: meça. Canvas não tem semântica: ofereça tabela ou resumo em texto.
- **Reduza pontos pela largura**: um gráfico de 1.000 px não mostra 50 mil pontos. Guarde mínimo e máximo por coluna de pixel (o método M4 guarda também primeiro e último). Média esconde pico, e pico é o que se procura em telemetria. Reduza no servidor quando a rede for o custo.
- **Lacuna é lacuna**: sem leitura, a linha interrompe. Ligar os pontos ou plotar 0 inventa dado.
- Barra começa no zero. Linha pode não começar, com o eixo visível.
- Eixo com marcas redondas (1, 2, 5 × 10ⁿ) e unidade. Eixo de tempo proporcional ao tempo, não ao índice.
- Dois eixos Y sugerem correlação que a escala fabricou: prefira dois gráficos empilhados com o mesmo eixo X.

## Teste que sobrevive a refatoração

| Nível | Prova | Ferramenta |
|---|---|---|
| Função pura | Conversor, data, redução de pontos | Vitest ou `node --test` |
| Tela com HTTP falso | Estados, filtro, envio, erro | Testing Library + MSW |
| Navegador real | Foco, layout, sticky, CSP, rota | Playwright + axe |

- Busque por `getByRole` com nome, depois rótulo, depois texto. `getByTestId` é o último recurso. Se não acha por papel, o usuário de leitor de tela também não acha.
- Falsifique o HTTP, não o hook: falsificar `usePedidos` pula chave, cache e validação, onde os defeitos moram.
- A resposta falsa vem do esquema ou do contrato atual. Mock velho deixa teste verde e tela quebrada.
- `userEvent`, não `fireEvent`: digita com foco, teclas e clique completos.
- `jsdom` não calcula layout: largura, sticky e rolagem exigem navegador.
- Teste de corrida: segure a 1ª resposta, libere a 2ª, depois a 1ª; a tela fica com a 2ª.
- Captura de HTML inteiro (`toMatchSnapshot`) é aprovada sem leitura. Compare o que importa.
- Prove que o teste pega o defeito: desfaça a correção e veja vermelho.

## Antipadrões: detectar e sair

Rode na raiz do front, no Git Bash. Cada linha encontrada é suspeita, não culpa: leia antes de afirmar.

- **Clique em elemento não interativo**: `grep -rnE "<(th|tr|td|div|li|span)[^>]*onClick" src --include=*.tsx --include=*.jsx`. Saída: `<button>` interno; manter o atalho de mouse se quiser.
- **Erro engolido**: `grep -rnE "catch\(\(\) => (\{\}|undefined)\)" src`. Saída: estado de erro visível, ou comentário do motivo.
- **Contrato calado**: `grep -rnE "as unknown as|as never|as any" src`. Saída: corrigir o OpenAPI e regenerar o tipo.
- **Hora local cortada de UTC**: `grep -rnE "slice\(0, ?16\)" src`. Saída: função única de conversão, testada em dois fusos.
- **`isError` antes de `data`**: `grep -rnE "if \(\w+\.isError\)" src`. Saída: olhar `data` primeiro.
- **Teto disfarçado de "todos"**: `grep -rnE "(pageSize|limite|limit): ?[0-9]{3,}" src`. Saída: total do servidor; aviso se `total > linhas`.
- **Foco apagado**: `grep -rnE "outline-none|outline: ?(none|0)" src`. Saída: `outline` visível.
- **Estado espelhado**: `grep -rnE "useEffect\(\(\) => \{? ?set[A-Z]" src`. Saída: derivar no render ou `key`.
- **Pacote único**: `grep -rnE "lazy\(|import\(" src` sem resultado. Saída: dividir por rota.

## Checklist de revisão com severidade

### Bloqueia

- Número errado, inventado, ou de outro projeto, filtro ou fuso.
- Erro exibido como vazio ou como zero.
- Perda do que foi digitado; envio duplicado; sobrescrita sem conflito.
- Regra do back recalculada na tela. Permissão só na tela.
- Ação principal impossível pelo teclado.
- Segredo no pacote público; HTML não confiável injetado.

### Corrige antes de mesclar

- Filtro ou aba que some ao recarregar.
- Falta um dos cinco estados. `catch` vazio sem motivo. Promessa sem tratamento.
- Campo sem rótulo visível ou erro não ligado ao campo.
- Mock fora do contrato atual. Defeito corrigido sem teste.
- Cor ou espaçamento fixo onde há token. Componente duplicado.
- Ordem dos blocos diferente do mockup aprovado.

### Comenta, não bloqueia

- `memo` sem medição. Nome. Divisão de arquivo. Preferência de biblioteca.

## Roteiro A: tela nova que consome API

1. Traga a branch base e confira se `node_modules` existe antes de começar.
2. Leia o contrato do endpoint: campos, nulos, paginação, erros, versão. Campo que falta: registre e avise.
3. Procure componente, hook, token e formatador já existentes. Só crie o que não achou.
4. Escreva a lista de estados e o dono de cada um (tabela "Estado"). Filtro começa na URL.
5. Monte com HTTP falso no contrato atual os cinco estados, nesta ordem: erro, vazio, carregando, dado, dado velho com erro.
6. Faça o caminho de escrita: trava, erro por campo, conflito, invalidação.
7. Teste: um por estado e um do caminho principal, por papel e nome.
8. Passada só com teclado; depois axe.
9. Capture a tela real (não o mockup) em 1440 e 1920 px, claro e escuro, com dado e vazia. Abra no máximo 2 capturas; cite as outras por caminho.
10. Typecheck, testes, build. No relatório final: a linha final de cada um e o `git diff --stat`.

## Roteiro B: corrigir defeito de tela

1. Reproduza com entrada exata: URL, perfil, fuso, largura, sequência de cliques.
2. Localize a camada, nesta ordem: resposta HTTP certa? cache certo? valor derivado certo? DOM certo? CSS certo?
3. Resposta errada: pare e passe ao backend. Compensar na tela cria dois defeitos.
4. Escreva o teste vermelho na camada do defeito.
5. Corrija a causa. Procure o mesmo padrão com a tabela de antipadrões e **liste** as outras ocorrências; corrija só as do escopo.
6. Verde, depois desfaça a correção para ver vermelho, depois refaça.

## Roteiro C: tela lenta

1. Defina a queixa: carga, clique, rolagem ou espera do servidor. Cada uma tem causa diferente.
2. Veja a rede primeiro. Se a API leva 3 s, nenhum `memo` resolve: passe ao backend com o tempo medido.
3. Meça em build de produção, CPU 4x mais lenta, três vezes; anote a mediana.
4. Conte nós (`document.querySelectorAll("*").length`) e o tamanho comprimido do JavaScript.
5. Ataque **uma** causa, na ordem de "Renderização e custo em React". Meça de novo.
6. Sem ganho fora da variação entre medidas, desfaça. Entregue antes, depois e condição de medida.

## O que o pleno erra e o sênior não

1. Testa `isError` antes de `data`: uma falha de 1 s no polling apaga 200 linhas e os filtros da pessoa.
2. Confia no `debounce` para evitar resposta fora de ordem. Ele só deixa a corrida mais rara e mais difícil de reproduzir.
3. Desabilita o botão e declara resolvido o envio duplo, com Ctrl+Enter ainda chamando o mesmo `submit`.
4. Passa `undefined` para "limpar" um componente controlado. Ele vira não controlado e volta a exibir o valor interno antigo. Valor vazio é `null` ou `""`, conforme o contrato do componente.
5. Soma a página carregada e chama de "Total".
6. Põe o estado de carga no lugar da tabela a cada refetch: perde rolagem, foco e seleção.
7. Reaplica valores no formulário quando o refetch chega e apaga o que estava sendo digitado.
8. Faz `z.coerce.number()` em campo opcional: vazio vira 0 e o 0 entra no cálculo.
9. Envolve tudo em `useMemo` e passa `style={{}}` na mesma prop memorizada: paga o custo e não leva o ganho.
10. Corrige a data somando 3 horas. Funciona até o primeiro usuário ou servidor em outro fuso.
11. Coloca `role` e `aria-*` numa `div` e esquece Enter, Espaço e foco. ARIA muda o anúncio, não o comportamento.
12. Virtualiza a tabela e descobre depois que Ctrl+F e impressão pararam.
13. Divide o pacote por rota e não trata o arquivo que some depois do deploy.
14. Põe o foco inicial no botão Excluir: um Enter a mais apaga.

## Onde a minha área costuma estar errada

- **Trocar a biblioteca em vez de corrigir o defeito.** Projeto sem TanStack Query precisa descartar resposta velha hoje; a migração é outra decisão. Ceda a quem pede a menor mudança.
- **Core Web Vitals em sistema interno.** Com dezenas de usuários diários em rede boa, a espera pela API e o número de cliques pesam mais que 300 ms de LCP. Ceda ao ux e ao backend, salvo tela de campo com rede ruim.
- **SPA por hábito.** Página de leitura e relatório impresso podem ser HTML do servidor. Pergunte quanta interação existe antes de propor React.
- **Abstração cedo.** Tabela genérica com 25 props custa mais que três tabelas parecidas. Extraia quando a mudança precisar ocorrer junto, não quando o código for parecido.
- **Estado na URL em excesso.** Menu aberto e rascunho na URL sujam o histórico e vazam dado em link copiado.
- **zod em tudo.** Validar cada ponto de telemetria a cada poucos segundos custa CPU sem decisão associada. Valide o envelope e uma amostra.
- **axe verde como prova de acessibilidade.** É piso. Quem decide é a tarefa concluída pelo teclado e pelo leitor de tela.
- **Regra copiada para "responder mais rápido".** Validar formato na tela é bom; repetir faixa e cálculo do back cria duas verdades. Ceda ao backend.
- **Pixel perfeito contra o mockup.** Se o mockup não prevê erro, texto longo ou vazio, a lacuna é do projeto: leve ao ui, não improvise em silêncio.
- **Cobertura em porcentagem.** 90% sem o caso de erro vale menos que cinco testes dos estados.

## Fontes

Abertas em 16/12/2026:

- Core Web Vitals e percentil 75: <https://web.dev/articles/vitals>
- WCAG 2.2 (1.4.3, 1.4.10, 1.4.11, 2.5.8, 3.3.1, 4.1.2, 4.1.3): <https://www.w3.org/TR/WCAG22/>
- Lista infinita, refetch em sequência e `maxPages`: <https://tanstack.com/query/v5/docs/framework/react/guides/infinite-queries>
- Tamanho do DOM: <https://developer.chrome.com/docs/lighthouse/performance/dom-size>

De referência, não reabertas nesta data (confira antes de citar número):

- Efeitos: <https://react.dev/learn/you-might-not-need-an-effect>
- React Compiler: <https://react.dev/learn/react-compiler>
- Tarefa longa de 50 ms: <https://web.dev/articles/long-tasks>
- Prioridade de busca nos testes: <https://testing-library.com/docs/queries/about>
- Padrões de diálogo e tabela ordenável: <https://www.w3.org/WAI/ARIA/apg/patterns/>
- Redução de pontos M4: Jugel e outros, PVLDB, 2014.
