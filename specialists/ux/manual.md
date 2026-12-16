# Manual do especialista em UX

Índice (Grep pelo título):

- `## Fundamentos e fontes`: o porquê de cada princípio e onde ele falha
- `## Números com fonte`: limiar, origem, limite de uso e o que não foi reaberto
- `## Severidade`: escala, régua prática, como pontuar
- `## Fluxo crítico e recuperação de erro`: estados, mensagens, confirmar × desfazer
- `## Uso em campo`: luva, sol, pressa, vibração, pouca leitura
- `## Formulário e entrada de dados`: ordem, validação, perda de digitação, simulador
- `## Arquitetura da informação`: nomes, menu, busca, teste de árvore
- `## Acessibilidade na prática`: o que testar, em que ordem
- `## Pesquisa com usuário e vieses`: método, amostra, perguntas
- `## Métricas de tarefa`: o que medir, como não se enganar
- `## Padrões enganosos`: lista, detecção, substituto
- `## Tabela de escolhas`: opção, quando sim, quando não, custo
- `## Antipadrões`: como detectar e como sair
- `## Verificação por stack`: comandos e testes
- `## Checklist de revisão`: com severidade
- `## Roteiro 1: revisar tela que já existe`
- `## Roteiro 2: desenhar fluxo crítico de campo`
- `## Roteiro 3: formulário longo ou simulador`
- `## O que o pleno erra e o sênior não`
- `## Onde a minha área costuma estar errada`

## Fundamentos e fontes

- **Modelo mental e os dois golfos** (Norman, *The Design of Everyday Things*). Golfo da execução: "como faço?". Golfo da avaliação: "funcionou?". Em sistema com fila offline o segundo é o que machuca: a pessoa repete a ação porque não sabe se valeu. Trate primeiro o retorno, depois o botão.
- **Deslize, lapso, engano** (Reason, *Human Error*). Deslize: intenção certa, dedo errado. Lapso: esqueceu o passo. Engano: plano errado. O remédio muda: deslize pede alvo, separação e desfazer; lapso pede o sistema lembrar (pendência visível); engano pede informação antes da escolha. Descubra o tipo antes de propor: confirmação não corrige engano, porque a pessoa confirma com convicção.
- **Carga cognitiva**. A memória de trabalho segura cerca de 4 blocos (Cowan, 2001). Isso limita o que a pessoa precisa **carregar de uma tela para outra**, não quantos itens cabem num menu visível. "7±2 itens no menu" é uso errado de Miller (1956).
- **Heurísticas de Nielsen (10)**. Servem para achar e nomear, não para provar. Heurística citada sem tarefa quebrada é opinião. As que mais pegam aqui: 1 (estado visível), 3 (controle e saída), 5 (prevenção), 6 (reconhecer), 9 (recuperar do erro).
- **Fitts**: tempo cresce com a distância e cai com o tamanho do alvo. Consequência pouco usada: ação destrutiva deve ficar longe e menor **de propósito**; e ação frequente fica onde o polegar já está.
- **Hick**: decisão cresce com o log do número de opções **conhecidas e equiprováveis**. Não use para justificar esconder opção: esconder troca decisão por procura, que é pior para quem usa pouco.
- **Hábito vence leitura**. Confirmação que aparece toda vez vira reflexo: depois de poucos dias ninguém lê. Só funciona se for rara e mostrar algo específico (nome, quantidade, consequência).
- **Regra do pico e fim** (Kahneman): a lembrança vem do pior momento e do final. Pesquisa de satisfação no fim do dia mede o último erro. Não use nota de lembrança para decidir qual passo corrigir.

## Números com fonte

Conferidos na web em 16/12/2026 (o da WCAG pelo trecho da página do W3C na busca; os outros dois com a página aberta):

| Número | Uso | Fonte |
|---|---|---|
| 24×24 px CSS (AA, critério 2.5.8); 44×44 é AAA (2.5.5) | Piso, com exceções (espaçamento, link em texto, controle equivalente). Passar não significa servir para dedo em movimento | <https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum> |
| 48×48 dp, cerca de 9 mm, 8 dp entre alvos | Toque em Android e Flutter | <https://support.google.com/accessibility/android/answer/7101858> |
| Severidade 0 a 4; nota de um avaliador só não é confiável, média de 3 serve na prática | Parecer e backlog | <https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/> |

De referência conhecida, **não conferidos** nesta data. Reabra antes de usar em contrato, laudo ou parecer jurídico:

- Contraste 4,5:1 (texto) e 3:1 (texto grande, ≥ 24 px ou ≥ 18,66 px em negrito): WCAG 1.4.3. Componente e gráfico 3:1: WCAG 1.4.11. 7:1: WCAG 1.4.6 (AAA). Usar 7:1 no sol é escolha nossa: o reflexo soma luz às duas cores e derruba o contraste medido no escritório.
- Texto a 200% sem perder conteúdo ou função: WCAG 1.4.4. Reorganizar em 320 px CSS sem rolagem em duas direções: WCAG 1.4.10 (tabela de dados é exceção).
- 0,1 s / 1 s / 10 s: Nielsen, *Usability Engineering* (1993), a partir de Miller (1968).
- Olhar de até 2 s e 12 s no total para quem está dirigindo: diretriz da NHTSA (EUA, 2013) para equipamento de bordo original. É voluntária, estrangeira e feita para veículo leve. Aqui serve como teto de projeto, não como autorização para interagir.
- Altura de letra: 16 minutos de arco como mínimo e 20 a 22 como confortável (ISO 9241-303). Conta: altura = distância × tan(16/60°) = 0,00465 × distância.
- 31% de chance média de uma pessoa revelar um problema: Nielsen e Landauer (1993). A média varia muito entre sistemas.

Contas que você refaz, em vez de citar:

- Chance de ver um problema ao menos uma vez com n pessoas = 1 − (1 − p)^n. Com n = 5: p de 31% → 84%; p de 10% → 41%. Com n = 8 e p de 10% → 57%.
- Zero falhas em n pessoas: limite superior de 95% da taxa de falha = 1 − 0,05^(1/n). n = 5 → 45%; n = 8 → 31%.
- Letra em Android sem escala extra: `sp ≈ 0,42 × distância em cm` (16 minutos, maiúscula com 70% do corpo). Celular a 40 cm → 17 sp. Tablet de balcão a 70 cm → 29 sp. É régua para o dado que se lê de relance; texto secundário lido parado, com a mão no aparelho, usa a distância menor.

Regra prática, sem norma por trás: 64 dp como ponto de partida para luva. Luva de vaqueta e de nitrila se comportam diferente, e parte das luvas não aciona tela capacitiva em nenhum tamanho. Teste a luva antes do layout.

## Severidade

Nielsen, 0 a 4, com a tradução que usamos:

| Nota | Significa | Exemplo típico aqui | Ação |
|---|---|---|---|
| 4 | Não libera: perda ou falsidade de dado, risco físico, direito barrado, sem contorno | Tela diz "guardado" e não gravou; diálogo exigido andando | Para a entrega |
| 3 | Tarefa crítica falha ou sai errada com frequência; contorno só com ajuda | Erro apaga o formulário; falha de rede aparece como "nenhum" | Corrige antes de expandir o uso |
| 2 | Atraso, retrabalho ou dúvida, com contorno que a pessoa acha sozinha | Sigla sem explicação; filtro que some ao voltar | Próximo ciclo |
| 1 | Cosmético | Alinhamento, capitalização | Só se já estiver na tela |
| 0 | Não é problema de uso | Preferência | Não entra no parecer |

- Pontue três coisas em separado: **frequência** (quantos tropeçam), **impacto** (o que perde), **persistência** (tropeça uma vez ou sempre). Quem dá uma nota direta puxa tudo para 3.
- Impacto manda quando o dano é irreversível. Raro e irreversível é 4; frequente e trivial é 2.
- Antes da nota, escreva a frase: "quem, fazendo o quê, acontece o quê, e perde o quê". Não conseguiu: é 0 ou falta evidência.
- Sozinho, dê a nota e a confiança (vi no código, vi na tela, vi alguém errar).

## Fluxo crítico e recuperação de erro

Fluxo crítico = errar custa dinheiro, saúde, segurança ou confiança. Para cada passo, preencha os estados **antes** do desenho:

1. Vazio de verdade (não há dado) ≠ vazio por filtro ≠ falhou ao carregar ≠ sem permissão. São quatro telas.
2. Carregando: em até 1 s, nada ou indicador discreto; acima, diga o quê; acima de 10 s, deixe sair sem perder.
3. Sem rede: o que ainda funciona, o que ficou na fila, desde quando.
4. Enviado e sem resposta: estado próprio. Não é erro nem sucesso. "Não sei se gravou" exige consulta ou reenvio idempotente (Backend), nunca "tente de novo" às cegas em ação que cobra, marca ou cria.
5. Recusado pelo servidor depois do aceite local: quem é avisado, onde, e como corrige. É o estado que todo desenho offline esquece.
6. Conflito (outra pessoa alterou): mostre as duas versões; o digitado não some.
7. Toque duplo, voltar, app morto no meio, sessão vencida no salvar.

**Mensagem de erro**, nesta ordem: o que aconteceu → o que está a salvo → o que fazer agora. Código técnico só em linha secundária para o suporte. Só prometa "está guardado" no ramo do código em que a gravação retornou sucesso: abra o código e confira **cada motivo** que cai naquela mensagem.

**Confirmar × desfazer × registrar**:

- Reversível e frequente: execute e ofereça desfazer. O desfazer dura o tempo de a pessoa **perceber**, não 3 s; se o item some da tela, deixe um lugar para reverter depois.
- Irreversível e raro: confirme dizendo objeto, quantidade e consequência. O botão leva o verbo ("Excluir 12 registros"), não "Sim" nem "Confirmar".
- Irreversível e frequente: está errado o modelo. Crie rascunho, lixeira ou estorno.
- Fato com valor legal (assinatura, aceite, horário de entrega): registre no primeiro toque com a hora do toque; classificação e correção vêm depois, com rastro.

## Uso em campo

Pergunte antes de desenhar: a que distância, com que mão, com que luva, em que luz, parado ou andando, quantos segundos, quem interrompe, o que acontece se largar no meio. Sem resposta, declare a hipótese no parecer.

- **Em movimento**: só dado de relance e aviso por som. Botão cinza não explica: escreva "Pare para registrar". O sistema detecta a parada e oferece a ação; a pessoa não procura.
- **Sem velocidade confiável** (sensor mudo, GPS perdido): decida de propósito. Travar por falta de dado barra quem está parado; liberar expõe quem anda. Escolha com Segurança do trabalho e Jurídico, e mostre o motivo na tela.
- **Sol**: fundo claro com texto escuro costuma vencer o tema escuro com reflexo, porque o reflexo levanta o preto. À noite inverte: fundo claro ofusca. Precisa de dois modos e troca automática, testados no vidro do aparelho, não no monitor.
- **Vibração**: proíba arrastar, deslizar fino, toque longo e duplo como único caminho (WCAG 2.5.7 cobra alternativa a arrastar). Aumente o espaço entre alvos antes de aumentar o alvo. Aja ao soltar, para permitir escorregar para fora e cancelar (WCAG 2.5.2).
- **Luva e mão suja**: poucos botões grandes, nada na borda (a mão que segura encosta). Digitação vira escolha: item da lista do dia, último valor, leitura de código.
- **Pouca leitura**: verbo + objeto, uma ideia por frase, palavra do pátio e não do sistema. Ícone sempre com palavra: ícone sozinho só funciona depois de aprendido. Número e hora são lidos bem; sigla não. Teste pedindo que a pessoa **diga com as palavras dela** o que vai acontecer, nunca "entendeu?".
- **Pressa e turno**: aparelho compartilhado exige saber **quem** está registrando, visível na confirmação. A saída da pessoa anterior não pode apagar a fila dela.
- **Alarme demais**: se a maioria dos avisos não pede ação, o crítico também é ignorado. Todo aviso tem dono, ação e prazo; sem os três, é registro, não alerta.
- **Som**: lugar ruidoso pede som + imagem + vibração, com sons diferentes para "registrado" e "não registrado". Som igual para os dois é pior que silêncio.

## Formulário e entrada de dados

- Corte antes de arrumar. Para cada campo: quem usa, em que decisão, o que acontece vazio. Sem resposta, sai. Campo "opcional" que ninguém consome é custo sem retorno.
- Ordem da cabeça de quem preenche (o documento que está na mão dele), não a ordem da tabela no banco.
- Rótulo visível e fixo acima do campo. Placeholder some ao digitar e vira valor falso na leitura rápida.
- Valide ao **sair** do campo, não a cada tecla. Campo já marcado com erro é exceção: reavalie a cada tecla, para o erro sumir na hora em que foi resolvido.
- Ao salvar com erro: resumo no topo com link para cada campo, foco no primeiro, texto ao lado do campo. Em formulário com rolagem, "verifique os campos destacados" sem levar até lá é caça ao tesouro.
- Aceite o formato que a pessoa usa (vírgula, ponto, espaço, com e sem máscara) e normalize. Recusar por formato é transferir trabalho de máquina.
- Unidade dentro do campo ou no rótulo (R$/h, kg/m², h/mês). Em simulador, a troca de unidade é o erro mais caro porque o resultado sai plausível.
- Não desabilite "Salvar" sem dizer o motivo. Habilitado com erro explicado é melhor; desabilite só durante o envio.
- Digitou mais de um campo: fechar, Esc, clicar fora, trocar de aba ou sessão vencida não apagam em silêncio. Preferência: rascunho automático; mínimo: aviso ao sair só quando houver mudança.
- Não peça de novo no mesmo processo o que já foi informado (WCAG 3.3.7). Não bloqueie colar senha nem gerenciador (WCAG 3.3.8).
- **Passo a passo × página única**: passos servem para uso raro, com ramificação ou dependência real. Uso diário por especialista pede página única, teclado e colar de planilha.
- **Simulador**: o resultado carrega as premissas junto. Mudou a entrada e não recalculou: marque o resultado como desatualizado, não o deixe com cara de atual. Faltou regra: diga "sem preço" com a pendência, nunca zero.

## Arquitetura da informação

- Agrupe por tarefa ou objeto que a pessoa nomeia, nunca por equipe nem por tabela. Sinal de erro: a pessoa precisa saber a estrutura da empresa para achar.
- Um conceito, um nome, em todas as telas, no e-mail e na fala do suporte. Faça a lista de sinônimos antes do menu.
- **Classificação de cartões** aberta gera nomes e grupos; não valida menu. **Teste de árvore** valida: só a hierarquia em texto, com tarefas ("onde você vê as horas do mês passado?"). Olhe o **primeiro clique**: errou nele, raramente se recupera.
- Busca não conserta menu ruim: exige lembrar o nome certo. E busca que falha em silêncio faz criar duplicado.
- Filtro e página ficam na URL: voltar restaura, link compartilha. Filtro ativo fica visível perto do número que ele altera.
- Menu escondido custa descoberta. Em tela larga, mostre. Em celular, até 5 destinos fixos embaixo.
- Painel: cada número responde "e agora faço o quê?", com período, fonte e hora da atualização. Sem ação associada, sai.

## Acessibilidade na prática

Ordem que pega mais por minuto gasto:

1. **Só teclado**: Tab chega a tudo, na ordem da leitura, foco visível, Esc fecha, foco volta para quem abriu. Modal prende o foco: `aria-modal="true"` **não prende sozinho**.
2. **200% de letra e 320 px de largura**: nada cortado, botão principal alcançável. Altura fixa e linha única sem quebra são os culpados de sempre.
3. **Leitor de tela no fluxo crítico**: nome do botão, erro anunciado, resultado anunciado em região viva. `status` (educado) para sucesso, `alert` (interrompe) para erro que bloqueia.
4. **Cor nunca sozinha**: estado com palavra ou ícone diferente. Teste em cinza.
5. Automático por último. Passar no automático não prova que dá para usar: ele não sabe se o nome do botão faz sentido.

- Foco encoberto por rodapé fixo é falha AA na WCAG 2.2 (2.4.11, *Focus Not Obscured*). Cuidado: muito resumo na web chama o 2.4.11 de *Focus Appearance*, que na versão final é o 2.4.13 (AAA).
- Brasil: a Lei 13.146/2015, art. 63, exige acessibilidade em site de empresa com sede ou representação no país. Alcance sobre sistema interno e app: pergunte ao Jurídico, não afirme.
- Acessibilidade e campo são o mesmo problema: contraste no sol é baixa visão, luva é limitação motora, barulho é surdez. Use isso para priorizar sem discutir "quantos usuários cegos temos".

## Pesquisa com usuário e vieses

Escolha o método pela pergunta:

| Pergunta | Método | Pessoas | Não responde |
|---|---|---|---|
| O que fazem hoje, e onde dói? | Observação no local + entrevista sobre a última vez | 5 a 8 por perfil | Quantos no total |
| Conseguem usar isto? | Teste de tarefa moderado | 5 por perfil e por rodada; corrija e repita | Se vão querer usar |
| Acham as coisas? | Teste de árvore | 30 ou mais para comparar taxas | Por que erraram |
| Quantos? Melhorou? | Registro de uso, antes e depois | Cálculo de amostra | Por quê |
| Qual versão converte mais? | Teste A/B | Muito mais do que um sistema interno tem | Quase nunca serve aqui |

- Perfil diferente não se soma. 3 entregadores + 2 atendentes não são "5 usuários".
- **Vieses que mais distorcem aqui**: *hierarquia* (o gestor responde pelo operador; teste sem ele na sala); *cortesia* (quem foi ajudado elogia); *confirmação* (você anota o que esperava; escreva antes o que derrubaria a ideia); *sobrevivência* (só ouve quem ficou; procure quem parou de usar); *indução* ("foi fácil?" → "como foi?").
- Troque a pergunta: "você usaria?" → "me mostra a última vez que isso aconteceu". "O que acha da tela?" → "o que você faria agora?". "Quer exportar?" → "o que fez com a última planilha?".
- No teste: dê o objetivo, não o caminho, nem a palavra que está no botão. Cale por 10 s quando a pessoa travar. Ajudou: conta como falha.
- Modelo de linguagem fingindo usuário não é pesquisa. Serve para gerar hipótese e roteiro; nunca citação, taxa ou persona.
- Gravação, rosto e voz são dado pessoal: peça consentimento, diga o prazo de guarda, e operador pode recusar sem o chefe saber. Pergunte ao Jurídico.

## Métricas de tarefa

- Por tarefa crítica: **sucesso sem ajuda** (%), **erro crítico** (terminou achando que deu certo, e não deu), **tempo** de quem conseguiu (mediana), **retorno** (repetiu, corrigiu, ligou para o suporte).
- O erro crítico silencioso vale mais que o tempo. Uma tela 20% mais rápida que dobra registro errado piorou.
- Amostra pequena: escreva "4 de 5", nunca "80%", e mostre o limite do que os dados permitem.
- Tempo menor nem sempre é bom: em revisão de preço ou contrato, rapidez pode ser falta de leitura. Meça o erro que escapou.
- SUS (questionário de 10 itens, 0 a 100) não é porcentagem e não diz o que corrigir. Serve para comparar a mesma tela antes e depois, com o mesmo perfil.
- Clique contado não é esforço. Três cliques óbvios custam menos que um ambíguo.
- Métrica antes do lançamento, com valor de partida. Sem partida, só dá para dizer "está assim", nunca "melhorou".

## Padrões enganosos

Teste: se a pessoa entendesse tudo, ainda faria isso? Se o ganho depende de não entender, é enganoso.

| Padrão | Como detectar aqui | Substituto |
|---|---|---|
| Recusa escondida ou com culpa | Aceitar é botão cheio, recusar é texto cinza ou frase constrangedora | Mesmo tamanho, texto neutro |
| Caixa já marcada | Procure valor inicial verdadeiro em consentimento, aviso, adicional | Desmarcada; a pessoa age |
| Custo no fim | Total muda na última tela sem aviso | Total e premissas desde o início |
| Entrar fácil, sair difícil | Conte os passos para assinar e para cancelar | Mesmo canal, mesmo número de passos |
| Urgência falsa | Contador que reinicia, "últimas vagas" sem dado | Prazo real com a regra |
| Insistência | Mesmo pedido volta após a recusa | Lembre a recusa; ofereça nas configurações |
| Vigilância disfarçada | Coleta posição ou foto sem dizer para quê | Diga o que coleta, quando, quem vê |

- Dentro da empresa também existe: o operador não escolhe o sistema, então a barra é mais alta, não mais baixa. Exemplo: "Aceito" obrigatório sem caminho para quem recusa a biometria.
- Enquadramento legal (CDC, LGPD) é do Jurídico. Você aponta o padrão e o efeito.

## Tabela de escolhas

| Opção | Quando sim | Quando não | Custo |
|---|---|---|---|
| Desfazer | Ação frequente e reversível por pelo menos alguns segundos | Efeito externo imediato (e-mail, pagamento, aceite) | Estado intermediário no servidor |
| Confirmação | Rara, irreversível, com objeto nomeado | Passo de rotina | Vira reflexo |
| Digitar o nome para excluir | Destrói dado de muita gente | Um registro comum | Atrito alto; barra no celular |
| Toast | Sucesso que a tela já mostra por outro meio | Erro, instrução, única prova do registro | Some antes da leitura |
| Aviso fixo na tela | Estado que dura (offline, pendência) | Evento pontual | Ocupa espaço; vira paisagem se não sai |
| Modal | Decisão que bloqueia de fato | Consulta, formulário longo, aviso | Esconde o contexto; foco a gerir |
| Gaveta ou página | Edição longa, comparação com a lista | Uma pergunta só | Navegação e URL |
| Passos | Uso raro com dependência real | Uso diário por especialista | Esconde o todo; voltar complica |
| Salvar sozinho | Rascunho, preferência | Valor que dispara efeito ou aprovação | Precisa de histórico e "salvo às" |
| Lista suspensa | 5 a 15 opções conhecidas | 2 a 4 (mostre todas); dezenas (busca) | Esconde opções |
| Tutorial de abertura | Conceito novo inevitável | Tentativa de explicar tela confusa | Pulado; conserte a tela |
| Voz | Mãos e olhos ocupados, aviso | Dado sigiloso, lugar ruidoso, única via | Erro de reconhecimento precisa de volta |
| Otimista (mostra antes de confirmar) | Falha rara e barata | Dinheiro, aceite, integração | Tem de desmentir a tela |

## Antipadrões

- **Vazio mentiroso**: falha vira lista vazia. Detecte com o Grep da seção "Verificação por stack". Saia: estado de erro com "Tentar de novo", mantendo os dados anteriores marcados como antigos.
- **Fecha e depois valida**: diálogo some, o servidor recusa, o digitado se perdeu. Detecte `Navigator.pop` ou `onClose()` antes do resultado. Saia: feche só no sucesso; erro aparece dentro, com os valores.
- **Uma mensagem para vários motivos**: texto fixo + `${motivo}`. Detecte interpolação de motivo em texto de tela. Saia: tabela motivo → frase → o que está a salvo → ação, com ramo padrão que não promete nada.
- **Rótulo muda antes do dado**: aba ou perfil troca, conteúdo antigo fica. Detecte estado de seleção trocado antes da resposta. Saia: guarde a seleção **dentro** do dado recebido, ou limpe o conteúdo na troca.
- **Conflito que joga fora**: 409 recarrega e sobrescreve o digitado. Saia: guarde a cópia local, destaque o que diverge, deixe reaplicar.
- **Aviso espremido**: a consequência mais importante na menor letra, em linha única. Saia: consequência perto da decisão, com quebra.
- **Botão morto**: cinza sem motivo. Saia: frase curta ao lado com o que falta.
- **Erro discreto**: erro na mesma cor e no mesmo tamanho do texto auxiliar. Saia: ícone + palavra + lugar; a cor é reforço.
- **Configuração no lugar de decisão**: "deixa o usuário escolher" porque a equipe não decidiu. Saia: decida o padrão; só vira opção com dois grupos reais com necessidades opostas.

## Verificação por stack

Grep que acusa suspeitos (rode na raiz de cada repositório; cada linha precisa de leitura, não é condenação):

```bash
# React: falha que vira lista vazia
git grep -nE "catch\(\(\) => set[A-Z][A-Za-z]*\(\[\]\)" -- src
# Flutter: letra de 9 a 12 no canvas
git grep -nE "fontSize: ?(9|1[0-2])(\.[0-9]+)?\b" -- src
# Compose: texto que não quebra
git grep -n "softWrap = false" -- src
```

Contraste e altura de letra, sem instalar nada:

```bash
python -X utf8 - <<'E'
import math
def l(h):
    c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def contraste(a,b):
    a,b=sorted((l(a),l(b)),reverse=True); return round((a+0.05)/(b+0.05),2)
def minutos(maiuscula_mm,dist_mm): return round(math.degrees(math.atan(maiuscula_mm/dist_mm))*60,1)
print(contraste("767676","FFFFFF"), minutos(3.3,700))
E
```

Saída esperada: `4.54 16.2`.

- **Compose**: teste com `fontScale = 2.0f` no `@Config` do Robolectric e `assertHeightIsAtLeast(48.dp)`.
- **Flutter**: `await expectLater(tester, meetsGuideline(androidTapTargetGuideline))` e `textContrastGuideline`, do `flutter_test`. Limite: mede em pixel lógico; com tela escalada, confira o tamanho final.
- **Web**: no navegador, aba de rede em "Offline" e depois "3G", e bloqueie a chamada principal. Zoom em 400% numa janela de 1280 px equivale a 320 px.
- **Aparelho**: régua no vidro para a maiúscula; foto no sol das 12 h; luva real; alguém que nunca viu.
- Inspeção de código prova que o estado existe. Não prova que a pessoa entende. Escreva qual das duas você fez.

## Checklist de revisão

Severidade de partida; ajuste pelo impacto.

- [4] Toda afirmação de "salvo/enviado/guardado" sai de um retorno de sucesso, em todos os ramos.
- [4] Andando: nada pede leitura longa, digitação ou decisão.
- [4] Registro com valor legal funciona sem rede, sem foto e sem classificação.
- [4] Ação irreversível mostra objeto e consequência e tem um caminho de correção.
- [3] Vazio, filtro vazio, erro e sem permissão são telas diferentes.
- [3] Erro mantém o digitado; fechar, Esc e clicar fora não apagam em silêncio.
- [3] Toque duplo e reenvio não criam dois registros.
- [3] Rótulo de aba, perfil ou período corresponde ao dado visível durante a carga e após falha.
- [3] Tarefa termina só com teclado e com letra a 200%.
- [3] Dado lido de relance atinge 16 minutos de arco na distância real.
- [2] Botão desabilitado explica o motivo.
- [2] Nenhuma sigla ou código interno na tela do operador.
- [2] Erro visível sem depender da cor.
- [2] Filtro e página sobrevivem ao voltar.
- [2] Toda unidade está escrita.

## Roteiro 1: revisar tela que já existe

1. Escreva: quem, qual tarefa, onde, com que frequência, quanto custa errar. Faltou: declare a hipótese.
2. Liste os estados da seção "Fluxo crítico" e marque quais existem **no código**.
3. Percorra a tarefa com o erro ligado primeiro, depois o caminho feliz.
4. Para cada achado: local (`arquivo:linha` ou tela) → quem perde o quê → fundamento → nota com as três parcelas → menor conserto.
5. Ordene por nota. Publique só 2, 3 e 4. No máximo 7; o resto vira anexo.
6. Diga o que **não** verificou (aparelho real, sol, gente).
7. Aponte o que está certo e não pode ser mexido: quem corrige costuma quebrar isso.

## Roteiro 2: desenhar fluxo crítico de campo

1. Conte a cena: mãos, olhos, luz, ruído, pressa, quem cobra.
2. Corte passos: o que o sistema detecta, preenche ou adia? Alvo: um toque para registrar o fato.
3. Desenhe a linha do tempo do dado: toque → aparelho → fila → servidor → aceito ou recusado. Uma palavra de tela para cada ponto.
4. Escreva as frases antes do layout. Se a frase não fecha, o fluxo não fecha.
5. Faça os sete estados da seção "Fluxo crítico" e o caso "largou no meio".
6. Pense no abuso: registrar pelo colega, aparelho trocado, hora mexida. Resolva com registro e sinal, não com barreira a quem está certo.
7. Teste em papel ou protótipo com 5 pessoas do perfil, com luva, no local. Corrija. Repita com outras.
8. Entregue: fluxo, frases, estados, números a medir e o que faria voltar atrás.

## Roteiro 3: formulário longo ou simulador

1. Pegue a planilha ou o papel usado hoje. A ordem e os nomes dele são o ponto de partida.
2. Classifique cada campo: decide, calcula, registra ou ninguém sabe. O último sai.
3. Separe o que muda sempre (à vista) do que tem padrão (recolhido, com o valor visível).
4. Coloque o resultado à vista durante a edição, com as premissas e a marca de desatualizado.
5. Defina rascunho, conflito e versão antes do layout. Pergunte: duas pessoas editam juntas?
6. Teste com um caso real já fechado: a pessoa refaz e compara. Divergência achada aqui é de unidade ou de nome.
7. Meça: valores corrigidos depois do fechamento, tempo até o primeiro resultado, voltas à planilha antiga. Voltou à planilha: o simulador perdeu; descubra qual célula ela oferece.

## O que o pleno erra e o sênior não

1. Pleno revisa a tela; sênior revisa o **ramo do código** que escolhe a frase. A mensagem bonita e falsa só aparece lendo quem a chama.
2. Pleno adiciona confirmação após um erro do usuário; sênior pergunta se foi deslize ou engano, e quase sempre troca por desfazer ou informação antes.
3. Pleno desenha "offline" como um aviso; sênior desenha o **recusado horas depois**, quando a pessoa já foi embora.
4. Pleno confia em 48 no código; sênior confere a escala. Tela de 1000 desenhada em 800 dp transforma 48 em 38 dp, e 12 de letra em 9,6.
5. Pleno mede tempo; sênior mede **quem terminou errado achando que acertou**.
6. Pleno ouve "quero um botão de exportar" e desenha o botão; sênior pergunta o que foi feito com a última planilha e às vezes descobre o relatório que faltava.
7. Pleno testa com 5 pessoas e declara "validado"; sênior diz que 5 acertos em 5 ainda admitem 45% de falha e que achou problemas, não provou ausência.
8. Pleno simplifica para todos; sênior separa quem usa uma vez por mês de quem usa 200 vezes por dia. O segundo quer densidade, teclado e memória muscular intacta.
9. Pleno trava a ação errada do operador; sênior deixa registrar e sinaliza, quando o registro é direito dele. Travar cria registro por fora, que ninguém vê.
10. Pleno põe o estado vazio com botão "Criar"; sênior garante que o vazio é verdadeiro, porque "Criar" depois de uma falha de carga fabrica duplicado.
11. Pleno escreve "tente de novo"; sênior pergunta se repetir é seguro e só então escreve.
12. Pleno usa tema escuro em campo porque "cansa menos"; sênior testa ao meio-dia com reflexo e à noite, e pede os dois.

## Onde a minha área costuma estar errada

- **Trata heurística como lei.** É lista de suspeitas. Sem tarefa quebrada, cede.
- **Pede pesquisa para tudo.** Erro reversível e barato se resolve lançando e olhando. Pesquisa se paga quando a decisão é cara de desfazer ou a equipe não conhece o usuário.
- **Remove atrito bom.** Em pagamento, exclusão e envio a outro sistema, um passo a mais é controle. Se Finanças ou Cibersegurança pedir, discuta a forma, não a existência.
- **Esconde complexidade de especialista.** Analista quer tabela densa. "Limpo" para quem visita é lento para quem trabalha.
- **Redesenha o que funciona.** Mudança cobra reaprendizado de todo mundo. Só proponha refazer se o ganho por uso, vezes a frequência, passar esse custo; senão conserte no lugar.
- **Fala pelo usuário sem ter visto nenhum.** "O usuário vai se confundir" é inferência. Marque como tal.
- **Importa padrão de consumo para o campo.** Gesto, animação e minimalismo de app de loja falham com luva e poeira.
- **Infla severidade para ganhar prioridade.** Tudo 4 = nada é 4, e o próximo 4 verdadeiro é ignorado.
- **Ignora custo de construção.** Salvar sozinho e editar em dupla custam servidor, conflito e histórico. Peça o preço ao Frontend e ao Backend antes de exigir.
- **Cede quando**: a lei fixa texto ou passo (Jurídico); o risco é de invasão (Cibersegurança); há dado de uso contra a sua heurística; ou o conserto mínimo resolve 80% e o ideal atrasa uma correção de nota 4.
