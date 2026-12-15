# Câmara Municipal de Assú/RN · Prompts para o Google Stitch

[Guia de uso e referências](README.md) · [Versão com botão de copiar](guia-stitch.html)

Copie um bloco de texto por vez. Use 01 como ponto de partida e mantenha o mesmo projeto. Cada referência indica a tela a selecionar antes de gerar a próxima. Os números são do guia e as rotas são sugestões de organização.

## Primeira demonstração

### 01 · Página inicial · Desktop

**Referência** — Comece aqui · **Rota** — `/`

```text
Crie uma única página inicial de alta fidelidade para o portal público da Câmara Municipal de Assú/RN. Desenhe a página inteira, em português do Brasil, com 1440 px de largura, sem moldura de navegador. O objetivo é descobrir a próxima sessão e consultar o que será discutido.

Siga o Portal Institucional Municipal do projeto de Assú. Tema claro, grade central de 1200 px, 12 colunas, intervalos de 24 px, seções separadas por 56 px. Use Google Sans ou equivalente, título principal 40/48 px, títulos de seção 28/36 px e corpo 16/24 px. Use Source Code Pro para datas e números. Ações em grafite azulado #172029 com texto branco, texto principal #1B1B1C, secundário #44474B. Alterne #F8F9FA e #F3F4F6, cartões brancos, bordas #D5D8DD de 1 px, cantos de 8 px nos campos e cartões, 6 px nos botões. Use Material Symbols Outlined com rótulos, foco visível e áreas de toque de 44 px. Evite sombras fortes, degradês, banners de campanha e painéis de indicadores.

Cabeçalho branco fixo, com área reservada para a marca oficial, “Câmara Municipal de Assú” e “Poder Legislativo · RN”. Na linha de navegação, use “A Câmara”, “Vereadores”, “Atividade legislativa”, “Notícias”, “Serviços” e “Transparência”. Inclua “Acessibilidade” e alto contraste. Não invente brasão. Sinalize “Protótipo · Dados de exemplo” discretamente e mantenha esse aviso nas demais telas.

Centralize “O que você procura na Câmara?” sobre os filtros Todos, Matérias, Legislação, Sessões, Vereadores e Notícias. Marque Todos. Abaixo, campo de busca de até 768 px com lupa, exemplo “Projeto de lei, assunto ou nome” e botão “Buscar”.

Ainda na primeira dobra, desenhe uma faixa branca estática com bloco de data, rótulo “Próxima sessão”, “12ª Sessão Ordinária”, 18/03/2026 às 10h00, Plenário João Marcolino de Vasconcelos, botão principal “Ver pauta” e link “Ver agenda”. A sessão está agendada. Nenhum selo ao vivo. Abaixo, uma linha de quatro atalhos com ícones e texto para “Matérias legislativas”, “Vereadores”, “Transparência” e “Serviços ao cidadão”.

Em “Notícias da Câmara”, mostre três cartões de igual largura com imagem horizontal, categoria, data, título e “Ler notícia”. Destaque “Projeto sobre arborização entra na pauta da Câmara”, de 16/03/2026. Use controles manuais de carrossel e “Todas as notícias”. Reserve fotos documentais de plenário, reunião e fachada, com espaços neutros se faltarem fotos locais.

Continue com duas colunas equilibradas, “Matérias recentes” e “Agenda legislativa”. Na primeira, mostre “PL 012/2026 · Arborização de praças públicas”, situação “Em pauta” e “Ver matéria”. Na segunda, repita a sessão e inclua uma audiência de exemplo. Termine com “Conheça a Câmara”, links para Mesa Diretora, Comissões, Lei Orgânica e Regimento Interno, e rodapé grafite com atendimento, Ouvidoria, e-SIC, mapa do site e acessibilidade. Não invente contatos ou serviços da Prefeitura.
```

### 02 · Página inicial · Celular

**Referência** — 01 · Página inicial · **Rota** — `/`

```text
Crie uma única tela para celular do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Página inicial”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Adapte a inicial para 390 px de largura, em uma única página vertical, com margens de 16 px. Cabeçalho branco com marca reservada, nome em duas linhas e botão “Menu” à direita, fechado. Título “O que você procura na Câmara?” em 28/36 px, subtítulos 22/28 px. Substitua a fileira de filtros por um seletor “Buscar em · Todos”. Mostre campo e ação “Buscar” sem cortar o texto.

Na primeira área visível de 844 px, mantenha a busca e o cartão “Próxima sessão” com 12ª Sessão Ordinária, 18/03/2026 às 10h00, Plenário João Marcolino de Vasconcelos, “Ver pauta” em largura total e “Ver agenda”. Logo depois, grade 2 × 2 com Matérias legislativas, Vereadores, Transparência e Serviços ao cidadão.

Exiba um destaque por vez, com setas rotuladas e contador “1 de 3”. O primeiro título é “Projeto sobre arborização entra na pauta da Câmara”. Empilhe Matérias recentes, Agenda legislativa e Conheça a Câmara. Preserve os links do rodapé. Sem barra de aplicativo ou rolagem lateral da página.
```

### 03 · Menu aberto · Celular

**Referência** — 02 · Página inicial móvel · **Rota** — `/`

```text
Crie uma única tela para celular do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Página inicial móvel”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Mostre o estado aberto do botão “Menu” na mesma inicial móvel de 390 px. Preserve a página visível ao fundo sob uma camada escura translúcida. Abra pela direita um painel branco de 320 px com rolagem vertical própria. Cabeçalho “Menu” e botão “Fechar” com foco visível.

Ordene os itens como na inicial. Mostre “A Câmara” recolhido, “Vereadores” como link e “Atividade legislativa” expandido com Agenda legislativa, Pautas e sessões, Matérias legislativas, Legislação e Vídeos das sessões. Em seguida, Notícias, Serviços e Transparência. No final inclua Ouvidoria, e-SIC, Acessibilidade e Alto contraste. Diferencie expansão e navegação usando setas e rótulos. Apenas um grupo aberto. Ao fechar ou usar Esc, o foco volta a Menu e a página mantém a posição.
```

### 04 · Pauta da sessão · Desktop

**Referência** — 01 · Ver pauta · **Rota** — `/sessoes/12-2026/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Ver pauta”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Mostre o destino de “Ver pauta”. Trilha Início / Agenda legislativa / 12ª Sessão Ordinária. Exiba “Agendada”, 18/03/2026 às 10h00 e Plenário João Marcolino de Vasconcelos. Destaque “Baixar pauta (PDF)” e o link “Ver agenda”. Sem player ou resultados de votação antecipados.

Use oito colunas para “Pauta da sessão” e quatro para um resumo de local, horário e acesso ao plenário. Na coluna principal, separe “Expediente” de “Ordem do Dia”. No primeiro item da Ordem do Dia, mostre “01”, “PL 012/2026”, “Arborização de praças públicas”, “Autoria de Marina Exemplo”, situação “Em pauta” e “Ver matéria”. Abaixo, outro item demonstrativo mais curto. Use linhas separadas por divisores finos, com o número alinhado à esquerda. Deixe a primeira matéria visível sem atravessar um banner.
```

### 05 · Detalhe da matéria · Desktop

**Referência** — 04 · Ver matéria · **Rota** — `/materias/pl-012-2026/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Ver matéria”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Abra a ficha do “Projeto de Lei nº 012/2026”. Mostre “Voltar à pauta” junto à trilha, título curto “Arborização de praças públicas”, etiqueta “Em pauta” e a ementa “Propõe diretrizes para o plantio e o cuidado de árvores nas praças públicas de Assú.” O botão principal “Baixar texto original (PDF)” deve estar visível na primeira dobra.

Ocupe oito colunas com a ementa e uma linha do tempo vertical de tramitação, com marcadores, datas e descrições. Mostre apresentação em 03/03/2026, parecer recebido em 11/03/2026 e inclusão em pauta em 16/03/2026. Nas quatro colunas laterais, mostre autoria “Marina Exemplo” vinculada ao perfil, parecer em PDF e link para a 12ª Sessão Ordinária, agendada para 18/03/2026 às 10h00. Identifique o formato de cada anexo. O projeto ainda não foi votado. Não lhe atribua número de lei, resultado ou sanção.
```

### 06 · Pauta da sessão · Celular

**Referência** — 04 · Pauta + 02 · Cabeçalho · **Rota** — `/sessoes/12-2026/`

```text
Crie uma única tela para celular do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Pauta + 02 · Cabeçalho”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Reorganize a pauta em uma coluna de 390 px. Mostre “Voltar à agenda”, 12ª Sessão Ordinária, situação Agendada, 18/03/2026 às 10h00, Plenário João Marcolino de Vasconcelos e “Baixar pauta (PDF)”. Transforme o resumo lateral em linhas com ícones de calendário e local, sem repetir informação.

Use seções recolhíveis com contagens. Deixe “Expediente” fechado e “Ordem do Dia” aberto. O primeiro item deve mostrar “PL 012/2026”, “Arborização de praças públicas”, Marina Exemplo, “Em pauta” e botão “Ver matéria”. Faça a ação caber na primeira tela de 844 px. Preserve o espaço de toque entre download e navegação. Evite tabela horizontal.
```

### 07 · Detalhe da matéria · Celular

**Referência** — 05 · Matéria + 06 · Pauta móvel · **Rota** — `/materias/pl-012-2026/`

```text
Crie uma única tela para celular do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Matéria + 06 · Pauta móvel”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Converta a ficha do Projeto de Lei nº 012/2026 para 390 px. A primeira tela reúne “Voltar à pauta”, número e título “Arborização de praças públicas”, “Em pauta”, autoria de Marina Exemplo, a ementa integral e “Baixar texto original (PDF)” em largura total.

Continue com “Tramitação” em uma linha vertical fina. Mantenha as datas 03, 11 e 16/03/2026 e seu histórico da versão desktop. Coloque cada data acima da descrição. Em “Documentos”, apresente o parecer e seu formato. Termine com o atalho para a 12ª Sessão Ordinária de 18/03/2026. Ao voltar, preserve a Ordem do Dia expandida e o item de origem em foco. Sem rodapé flutuante sobre o texto.
```

### 08 · Resultados da busca · Desktop

**Referência** — 01 · Buscar · **Rota** — `/busca/?q=arborizacao`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Buscar”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Desenhe a busca por “arborização” com o termo preenchido e “Todos” selecionado. Repita os filtros da inicial. Mostre “3 resultados para ‘arborização’”, ação “Limpar busca” e ordenação por relevância.

Em uma lista de leitura com divisores, apresente primeiro a matéria “PL 012/2026 — Arborização de praças públicas” com situação Em pauta e “Ver matéria”. Em seguida, exiba a 12ª Sessão Ordinária de 18/03/2026 com a ocorrência na Ordem do Dia e “Ver pauta”. Por último, a notícia “Projeto sobre arborização entra na pauta da Câmara” de 16/03/2026 com “Ler notícia”. Use etiqueta de tipo, data e um trecho curto que realce a palavra buscada. Mostre foco de teclado no primeiro link. Ao retornar, mantenha termo, categoria e posição.
```

## Agenda e sessões

### 09 · Agenda legislativa · Desktop

**Referência** — 01 · Ver agenda · **Rota** — `/agenda/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Ver agenda”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie “Agenda legislativa” para março de 2026. Disponha seletor de mês com anterior e próximo, opção Lista ou Calendário e filtros Todos, Sessões, Audiências públicas e Reuniões de comissão. Selecione Lista. Na coluna menor, desenhe um calendário mensal que comece no domingo, com dia 18 destacado na quarta-feira. Mostre uma legenda em texto.

Na coluna maior agrupe por data. Mostre a 12ª Sessão Ordinária em 18/03/2026 às 10h00 no Plenário João Marcolino de Vasconcelos, situação Agendada, com “Ver pauta”. Inclua uma audiência em 20/03 e uma reunião de comissão em 23/03. Use blocos de dia e mês como no Portal Institucional. Destaque remarcação com texto e nova data quando houver. Inclua “Sessões anteriores” e acesso separado à Agenda da Presidência.
```

### 10 · Sessão ao vivo · Desktop

**Referência** — 04 · Variante durante a sessão · **Rota** — `/sessoes/12-2026/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Variante durante a sessão”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie uma variação da 12ª Sessão Ordinária durante a transmissão simulada, em 18/03/2026 às 10h15. Destaque “Ao vivo · Simulação” com ícone de transmissão e o horário de início. No lugar do resumo da sessão agendada, use um reprodutor 16:9 ocupando oito colunas, com imagem neutra do plenário, pausa, volume, legendas e tela cheia. Não reproduza automaticamente.

À direita, mostre “Em discussão”, PL 012/2026 — Arborização de praças públicas, ação “Ver matéria” e a sequência da pauta. Abaixo do vídeo, mantenha “Baixar pauta (PDF)” e “Abrir no canal oficial” com indicação de saída. Não invente nome de emissora, endereço de transmissão ou placar. Esta tela representa a hipótese de haver sinal disponível.
```

### 11 · Sessão encerrada · Desktop

**Referência** — 10 · Variante após a sessão · **Rota** — `/sessoes/12-2026/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Variante após a sessão”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie o estado de arquivo da mesma sessão após o encerramento. Substitua o selo ao vivo por “Encerrada”. Preserve a data 18/03/2026 e o local. Desenhe uma capa 16:9 com “Assistir à gravação”, controles de legenda e link para “Todas as gravações”. Mantenha a pauta acessível mesmo se a mídia ainda não estiver disponível.

Na lateral, dê prioridade aos documentos. Exiba “Pauta (PDF)”, “Ata aguardando publicação” como informação sem botão e “Resultados ainda não publicados”. Abaixo, organize os itens da Ordem do Dia e vincule PL 012/2026 ao seu detalhe. Não deduza o resultado da votação. Preserve o aviso de simulação.
```

## Representação e legislação

### 12 · Vereadores · Desktop

**Referência** — 01 · Vereadores · **Rota** — `/vereadores/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Vereadores”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Projete o diretório “Vereadores”. Mostre seletor de legislatura, campo “Buscar por nome”, filtros de partido e comissão e ordenação alfabética. Em uma linha auxiliar inclua “Mesa Diretora” e “Comissões”.

Desenhe uma amostra de oito cartões em quatro colunas iguais com retrato reservado em proporção 4:5, nome parlamentar, campo de partido e “Ver perfil”. Use nomes demonstrativos em ordem alfabética, incluindo Marina Exemplo. Identifique partido como “A confirmar” quando ausente. Evite inventar siglas ou associar fotografias reais a nomes fictícios. Não apresente a amostra como total de cadeiras. Todos os cartões têm a mesma escala, sem publicidade eleitoral. Mostre paginação e um filtro ativo removível.
```

### 13 · Perfil parlamentar · Desktop

**Referência** — 12 · Ver perfil · **Rota** — `/vereadores/marina-exemplo/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Ver perfil”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie a ficha de “Marina Exemplo”, com indicação “Perfil fictício”. No topo, retrato neutro reservado, nome, legislatura de referência, área para filiação e “Contato do gabinete”. Mantenha o link “Todos os vereadores”. Ao lado, dados institucionais do gabinete com campos a confirmar, sem telefone ou endereço pessoal.

Use abas “Atuação”, “Comissões” e “Biografia”. Abra Atuação. Inclua filtros por ano e tipo, uma lista de matérias de autoria da parlamentar, data de apresentação e situação. O primeiro item é PL 012/2026 — Arborização de praças públicas, de 03/03/2026, Em pauta, com “Ver matéria”. Destaque a atividade legislativa. Evite contadores de popularidade, slogans e redes de campanha.
```

### 14 · Mesa Diretora · Desktop

**Referência** — 01 · Conheça a Câmara · **Rota** — `/mesa-diretora/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Conheça a Câmara”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Desenhe “Mesa Diretora” com seletor de biênio e link para composições anteriores. Use o biênio 2025–2026 como referência de navegação. Inclua uma explicação breve sobre a direção dos trabalhos da Casa e “Consultar Regimento Interno”.

Organize os cargos em linhas de igual altura com área de retrato, função, nome demonstrativo e “Ver perfil”. Use Presidência, Vice-presidência e Secretarias apenas para exemplificar a composição. Reserve os nomes para validação e deixe claro que a lista é ilustrativa. Inclua acesso à Agenda da Presidência. Mantenha a mesma linguagem dos cartões de Vereadores.
```

### 15 · Comissões · Desktop

**Referência** — 01 · Conheça a Câmara · **Rota** — `/comissoes/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Conheça a Câmara”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Abra “Comissões” com seletor de período e busca por nome. Organize uma lista à esquerda e o detalhe selecionado à direita. Destaque “Comissão de Constituição, Justiça e Redação”. Permita trocar para “Comissão de Finanças, Orçamento e Fiscalização Financeira”. Preveja quebra de linha natural nos nomes longos.

Mostre no detalhe a área de atuação, presidência, titulares e suplentes em grupos distintos, perfis de exemplo, próxima reunião com “Ver agenda” e seção “Pareceres”. Inclua um parecer demonstrativo de 11/03/2026 vinculado ao PL 012/2026 com acesso separado ao PDF e à matéria. Use o rótulo “Composição ilustrativa”.
```

### 16 · A Câmara · Desktop

**Referência** — 01 · A Câmara · **Rota** — `/a-camara/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “A Câmara”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie “Conheça a Câmara” com uma abertura em duas colunas. À esquerda, explique em linguagem direta o trabalho de legislar, fiscalizar e ouvir a população. À direita, reserve uma foto horizontal da sede, com legenda “Palácio Ulisses Olegário Lins Caldas”. Se faltar a foto oficial, use um espaço neutro identificado, sem simular a fachada.

Na sequência, apresente História, Estrutura organizacional, Mesa Diretora, Comissões, Vereadores e Agenda da Presidência. Separe “Documentos institucionais”, com Lei Orgânica e Regimento Interno, de “Visite a Câmara”, com o Plenário João Marcolino de Vasconcelos, orientações de acesso e campos de endereço, horários e contato a confirmar. Não crie datas históricas, números de telefone ou mapas fictícios.
```

### 17 · Matérias e legislação · Desktop

**Referência** — 01 · Matérias legislativas · **Rota** — `/materias/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Matérias legislativas”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie uma central de consulta com duas abas de primeiro nível, “Matérias legislativas” selecionada e “Legislação” inativa. Explique em uma frase que a primeira reúne propostas e a segunda reúne normas publicadas. Use filtros visíveis por palavra da ementa, número, ano e tipo. Em “Mais filtros”, inclua autoria, situação e comissão. Mostre “Pesquisar” e “Limpar filtros”.

No resultado, use linhas com hierarquia clara para identificador, ementa, autoria, atualização e situação. Destaque PL 012/2026 — Arborização de praças públicas, Marina Exemplo, 16/03/2026, Em pauta, com “Ver matéria”. Inclua um requerimento e uma indicação de exemplo. Ofereça paginação, ordenação e acesso à Lei Orgânica e ao Regimento Interno. Não misture projetos em análise com leis publicadas.
```

## Atendimento e transparência

### 18 · Serviços ao cidadão · Desktop

**Referência** — 01 · Serviços ao cidadão · **Rota** — `/servicos/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Serviços ao cidadão”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie a Carta de Serviços com título “Serviços ao cidadão”, campo “Qual serviço você procura?” e filtros por tema. Reutilize os cartões de serviços do portal municipal com ícone, título, descrição de uma linha e ação específica.

Apresente as tarefas “Pedir informação pelo e-SIC”, “Enviar manifestação à Ouvidoria”, “Falar com um gabinete”, “Consultar a agenda”, “Acessar a transparência” e “Planejar uma visita”. As duas primeiras levam à escolha de canal, com a intenção correspondente selecionada. Abaixo, organize perguntas frequentes em acordeão e um bloco “Fale conosco”. Mantenha “Área do servidor” como atalho secundário externo. Não desenhe login para consultas públicas.
```

### 19 · Ouvidoria e e-SIC · Desktop

**Referência** — 18 · Pedir informação · **Rota** — `/atendimento/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Pedir informação”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie “Como podemos ajudar?” com dois cartões lado a lado. No primeiro, “Acesso à informação (e-SIC)” e o exemplo “Quero uma cópia de um documento”. No segundo, “Ouvidoria” e “Quero enviar uma sugestão ou reclamação”. Deixe e-SIC selecionado com marca e borda.

Logo abaixo, mostre a ficha do serviço selecionado com o que preparar, como solicitar, onde acompanhar e alternativa presencial. A ação principal é “Acessar o e-SIC”, com ícone externo e explicação de que o atendimento continua no canal responsável. Preveja o mesmo padrão para “Acessar a Ouvidoria”. Identifique os canais como demonstração. Não solicite CPF, senha ou relato e não gere protocolos, prazos ou confirmação de envio.
```

### 20 · Transparência · Desktop

**Referência** — 01 · Transparência · **Rota** — `/transparencia/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Transparência”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie “Transparência e acesso à informação”. No alto, use uma frase que oriente a consulta de despesas e documentos da Câmara e um botão “Abrir Portal da Transparência”, com indicação de sistema externo. Abaixo, desenhe um campo “Buscar por assunto” e um diretório em três colunas.

Agrupe “Receitas e despesas”, “Pessoal e diárias”, “Licitações e contratos”, “Editais e publicações”, “Relatórios de gestão” e “Estrutura organizacional”. Use subtítulos curtos com exemplos do conteúdo de cada grupo. Diferencie claramente os destinos internos dos externos. Termine com “Não encontrou a informação?” e acesso ao e-SIC. Sem gráficos, selos de avaliação, valores inventados ou endereço de fornecedor.
```

### 21 · Editais e publicações · Desktop

**Referência** — 20 · Editais e publicações · **Rota** — `/editais/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Editais e publicações”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Use o modelo de editais do Portal Institucional para “Editais e publicações” da Câmara. Crie filtros por ano, tipo, situação e termo, seguidos de uma lista cronológica. Abra o primeiro item em linha, “Edital de exemplo 01/2026 · Manutenção da sede”. Mostre data de publicação e situação demonstrativa.

No painel expandido, separe o documento original de eventuais retificações, com data, versão, formato e ação “Baixar PDF”. Mostre “Consultar Diário Oficial” com indicação externa. Mantenha o restante da lista recolhido. Inclua “Voltar à transparência”. Evite dados de fornecedores, valores e prazos de certame reais.
```

## Comunicação

### 22 · Notícias da Câmara · Desktop

**Referência** — 01 · Todas as notícias · **Rota** — `/noticias/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Todas as notícias”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie “Notícias da Câmara” com abas Todas, Plenário, Comissões, Audiências públicas e Institucional. Ofereça busca por assunto e filtro por período. Retome os cartões da página inicial, com imagem 16:9, categoria pequena, data e título em até três linhas. Use grade de três colunas e paginação.

Comece com “Projeto sobre arborização entra na pauta da Câmara”, de 16/03/2026, categoria Plenário. Nos próximos cartões, use orientações para acompanhar uma sessão e conhecer o trabalho das comissões. Inclua um acesso separado a vídeos e gravações. Imagens de reserva devem ser neutras, com a mesma proporção. Evite duplicar a manchete principal na grade.
```

### 23 · Leitura da notícia · Desktop

**Referência** — 22 · Ler notícia · **Rota** — `/noticias/arborizacao/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Ler notícia”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie o detalhe “Projeto sobre arborização entra na pauta da Câmara”. Exiba categoria Plenário, 16/03/2026, indicação de notícia de exemplo e um resumo que esclareça que a proposta ainda será discutida. Reserve uma imagem do plenário com legenda e crédito a confirmar.

Use coluna de texto de até 720 px com dois parágrafos curtos que expliquem o tema e como acompanhar a sessão. Em uma coluna auxiliar, apresente “Documentos relacionados” com “Consultar PL 012/2026” e “Ver pauta de 18/03/2026”. Inclua “Copiar link”, “Imprimir” e “Voltar às notícias”. Não crie citações de parlamentares ou anuncie aprovação.
```

## Variações e revisão

### 24 · Busca sem resultados · Desktop

**Referência** — 08 · Resultados da busca · **Rota** — `/busca/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Resultados da busca”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie uma variação da busca com “arborização” no campo e apenas a categoria “Vereadores” selecionada. Preserve o cabeçalho e os filtros. No lugar da lista, mostre “Nenhum vereador encontrado para ‘arborização’” e a sugestão “Tente buscar esse assunto em todas as categorias”. Destaque “Buscar em todos” e deixe “Limpar busca” como opção secundária. Ao trocar a categoria, o termo permanece e os três resultados originais voltam. Evite ilustração grande, tela de erro ou campo vazio.
```

### 25 · Adaptação para celular · Celular

**Referência** — Selecione uma página interna desktop · **Rota** — `Mesma rota da tela escolhida`

```text
Crie uma única tela para celular do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base a tela selecionada. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Transforme apenas a página interna selecionada em uma versão de 390 px. Reutilize a barra superior e o menu fechado da inicial móvel. Use margens de 16 px, corpo de 16/24 px e título de 28/36 px. Substitua a trilha extensa por “Voltar” com o nome do destino. Preserve os dados, o filtro ativo e a ação principal.

Converta tabelas em listas com rótulos, cartões em uma coluna e barras laterais em seções abaixo do conteúdo. Na agenda, priorize a lista e recolha o calendário mensal. Nas buscas, use “Filtros” com contagem e resumo dos filtros ativos. Nas fichas, posicione o acesso ao documento ou ao canal perto do título. Quebre nomes longos sem cortar palavras. Mantenha o vídeo em 16:9 quando houver. Garanta leitura a 320 px, sem rolagem horizontal da página ou controles sobrepostos.
```

### 26 · Legislação publicada · Desktop

**Referência** — 17 · Aba Legislação · **Rota** — `/legislacao/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Aba Legislação”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie a variação da central de consulta com a aba “Legislação” selecionada. Mostre dois acessos prioritários, “Lei Orgânica” e “Regimento Interno”. Abaixo, adicione consulta de normas por assunto, tipo, número e ano, sem filtros de fase de tramitação.

Apresente uma lista demonstrativa de normas publicadas com tipo, identificador de exemplo, ementa, data, origem e ações para ler a íntegra e baixar o arquivo quando disponível. Destaque uma versão disponível com indicação textual de data e fonte a confirmar. Ofereça “Procurar uma proposta em tramitação” para retornar a Matérias legislativas. Não liste o PL 012/2026 como lei nem invente conteúdo normativo.
```

### 27 · Documento indisponível · Celular

**Referência** — 07 · Falha ao abrir o PDF · **Rota** — `/materias/pl-012-2026/`

```text
Crie uma única tela para celular do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Falha ao abrir o PDF”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Tema claro, Google Sans, datas em Source Code Pro, grafite #172029, fundo #F8F9FA e cartões brancos com borda #D5D8DD, raio 8 px. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Mostre a ficha móvel do PL 012/2026 após uma falha ao abrir o PDF. Preserve o título, a ementa, o histórico e a posição do leitor. Junto à ação de download, mostre um aviso com ícone, título “Não foi possível abrir o documento” e orientação “Tente novamente ou peça uma cópia pelo e-SIC”. Inclua “Tentar novamente” e “Pedir uma cópia”. Use #BA1A1A apenas no sinal de erro e em texto de alto contraste. Não use modal, mensagem técnica ou aviso que desapareça sozinho.
```

### 28 · Alto contraste · Desktop

**Referência** — 01 · Acessibilidade · **Rota** — `/`

```text
Crie uma única tela desktop de 1440 px do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base “Acessibilidade”. Preserve a identidade da inicial, o cabeçalho e o rodapé. Use foco visível, ações de pelo menos 44 px e o aviso “Protótipo · Dados de exemplo”.

Crie uma variação da inicial com “Alto contraste” ativado. Mantenha o conteúdo, os destinos e a posição dos blocos. Deixe visíveis o estado do controle e a opção de voltar ao tema claro. Reforce os contrastes de fundo, texto, ações e contornos. Sublinhe links e comunique seleção com forma e texto.

Mostre a navegação por teclado com foco nítido em “Ver pauta”. Preserve a leitura de data, título, horário e nome do plenário com texto ampliado. Evite depender de cor ou de movimento para explicar a sessão. Não declare certificação de acessibilidade.
```

### 29 · Revisão visual · Revisão

**Referência** — Selecione a tela a corrigir · **Rota** — `Mesma rota da tela escolhida`

```text
Revise uma única tela na largura original do portal público da Câmara Municipal de Assú/RN, em português do Brasil. Use como base a tela selecionada.

Revise apenas a tela selecionada por comparação com a inicial aprovada da Câmara e a versão móvel correspondente. Corrija diferenças de cabeçalho, nome, grafia de Assú, tipografia, bordas, cantos, botões, áreas de toque e rodapé. Preserve conteúdo, largura, estado da sessão e ordem de leitura. Mantenha o aviso de dados de exemplo.

Verifique se o mesmo PL 012/2026 conserva título, autoria e datas onde aparecer. Não transforme a proposta em lei nem apresente como real uma transmissão simulada. Remova sobras do Executivo municipal, links genéricos “Saiba mais”, fotos inventadas de autoridades, textos truncados ou ações duplicadas. Entregue somente a tela revisada, sem relatório ou grade de alternativas.
```
