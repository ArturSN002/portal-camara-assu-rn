# Câmara Municipal de Assú/RN · Fase 1

**[Abrir o guia para copiar os prompts](./guia-stitch.html)** · [Ler todos os prompts em Markdown](./prompts.md)

A primeira demonstração acompanha uma pessoa que quer saber o que será discutido na Câmara. Ela abre a pauta da próxima sessão, encontra um projeto sobre arborização e consulta o texto original. A mesma matéria aparece na busca, na agenda, no perfil de quem a propôs e na notícia de destaque.

## Como começar

1. Abra o arquivo HTML no navegador. No [Google Stitch](https://stitch.withgoogle.com/), crie um projeto para **Câmara Municipal de Assú/RN**. Copie o prompt 01 inteiro. Ele já traz a direção visual. Se tiver a tela “Portal Institucional Municipal” do projeto anterior, use-a como referência de composição.
2. Escolha a versão da inicial que melhor mostra a busca e a próxima sessão. Use essa tela como base para 02 e use o resultado de 02 para 03. Gere um bloco de cada vez no mesmo projeto. Cada bloco identifica sua tela de referência.
3. Complete 04 a 08 antes de ampliar o protótipo. Verifique o mesmo documento e o caminho de volta no computador e no celular. Os demais blocos podem ser gerados por assunto. As rotas sugeridas servem para organizar a futura implementação e não aparecem no desenho.

## O que apresentar primeiro

| Percurso | Sequência de prompts | O que a pessoa deve conseguir fazer |
|---|---|---|
| Pauta no computador | 01 → 04 → 05 | Abrir a pauta, identificar o projeto e localizar o PDF original. |
| Pauta no celular | 02 → 06 → 07 | Ler a ementa sem rolar a página para os lados e voltar à pauta. |
| Busca | 01 → 08 → 05 | Buscar “arborização”, reconhecer a matéria e preservar a consulta ao voltar. |
| Calendário | 03 → 09 (usar a adaptação móvel) → 06 | Encontrar uma sessão pelo dia e abrir sua pauta. |
| Representação | 01 → 12 → 13 → 05 | Consultar um perfil e abrir uma matéria de sua autoria. |
| Atendimento | 01 → 18 → 19 | Distinguir uma manifestação de um pedido de acesso à informação. |

## Escolhas de projeto

O portal público é o escopo desta fase. A pasta é independente do gerador e da publicação da Prefeitura. O painel editorial e o console de gestão do projeto original ficam fora desta rodada. Não há integração ou envio de dados.

| Padrão do portal municipal | Adaptação proposta |
|---|---|
| Busca por categoria | Pesquisa de proposições, legislação, sessões, vereadores e notícias. |
| Destaques e notícias por secretaria | Notícias legislativas por tema com links para a sessão e a matéria citadas. |
| Diretório de secretarias | Vereadores, Mesa Diretora e comissões, com o mesmo peso visual para cada representante. |
| Editais e agenda municipal | Matérias e agenda legislativa lado a lado. Editais próprios continuam em Transparência. |
| Conheça Assú | Conheça a Câmara, visita ao plenário, documentos institucionais e canais de atendimento. |

**Conteúdo de demonstração.** A 12ª Sessão Ordinária, o PL 012/2026, as datas, os nomes de exemplo e a tramitação formam um cenário fictício. A transmissão, o acervo, os filtros, a Ouvidoria e os encaminhamentos são propostas de interface. Antes de publicar, confirmar canais ativos, identidade gráfica, contatos, composição, documentos e disponibilidade de vídeo com a Câmara. Não presumir o uso do SAPL, do 1Doc ou de serviços de outro município.

## Referências consultadas em 15/12/2026

- [Portal Institucional no GitHub](https://github.com/ArturSN002/portal-assu-rn/blob/main/scripts/build.py) — A função build_home troca o carrossel de atalhos do modelo por destaques de notícias. Mantivemos esse uso e acrescentamos uma faixa fixa para a próxima sessão.
- [Portal Municipal Minimalista](https://github.com/ArturSN002/portal-assu-rn/blob/main/referencias/stitch/portal_municipal_design_system.md) — Paleta, tipografia, cantos, espaçamento e grade de 1.200 px do modelo do Stitch. O CSS da aplicação também prevê larguras maiores.
- [Câmara de Assú](https://www.acu.rn.leg.br/) — Nome da instituição e do plenário, calendário, projetos, vereadores, Mesa Diretora, Lei Orgânica e Regimento Interno.
- [Comissões de Assú](https://www.acu.rn.leg.br/comissoes) — Denominação da Comissão de Constituição, Justiça e Redação. Os integrantes do exemplo são fictícios.
- [Serviços ao cidadão de Assú](https://www.acu.rn.leg.br/servicos-ao-cidadao) — Referência para o e-SIC, Fale conosco e acesso à transparência.
- [Câmara de Ceará-Mirim](https://www.cearamirim.rn.leg.br/) — Separação entre pauta, Ordem do Dia, matérias em tramitação e leis.
- [Câmara de Natal](https://www.cmnat.rn.gov.br/) — Diretório parlamentar, contato com o gabinete e ligação entre notícias e comunicação audiovisual.
- [Câmara de Parnamirim](https://camaraparnamirim.rn.gov.br/) — Agenda com data, horário e local, atalhos de atendimento e distinção entre Ouvidoria e e-SIC.

O [guia anterior](../referencias/guia_google_stitch_portal_ceara_mirim.md), a [inicial para computador](../referencias/stitch/portal_institucional_municipal/code.html) e a [inicial móvel](../referencias/stitch/portal_institucional_municipal_mobile_claro/code.html) ajudam a comparar as decisões com os modelos originais.
