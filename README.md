# Portal da Câmara Municipal de Assú/RN — Protótipo Visual (GitHub Pages)

Protótipo estático multipágina para o portal público da **Câmara Municipal de Assú/RN** (`Palácio Ulisses Olegário Lins Caldas` / `Plenário Dr. João Marcolino de Vasconcelos`), construído no mesmo padrão visual minimalista e arquitetura do [Portal Municipal de Assú/RN](https://github.com/ArturSN002/portal-assu-rn) a partir dos 27 modelos do Google Stitch preservados em `referencias/stitch/`.

## Rodar localmente

```bash
python scripts/build.py
python scripts/validate.py
node --check assets/portal.js
node scripts/validate-flows.js
python -m http.server 8000 --directory dist
```

Abra `http://localhost:8000/`. O gerador utiliza apenas a biblioteca padrão do Python 3.9+.

## Imagens reais e fontes oficiais utilizadas

- **Portal Oficial da Câmara:** [`acu.rn.leg.br`](https://www.acu.rn.leg.br/) — retratos oficiais dos 15 vereadores da Legislatura 2025–2028, arte da Mesa Diretora (Biênio 2025–2026), composição das 3 comissões permanentes, história, estrutura organizacional, Lei Orgânica (`LOM.pdf`), Regimento Interno (`RI.pdf`), Calendário Legislativo 2026 (`CalendarioLegislativo2026.pdf`), perguntas frequentes, endereço, telefone e e-SIC.
- **Portal da Transparência oficial:** [`transparencia.agilicloud.com.br/camassu-rn`](https://transparencia.agilicloud.com.br/camassu-rn) — links diretos para empenhos/despesas, diárias, licitações, contratos e publicações LRF.
- **Acervo fotográfico documental:** fotografias reais de sessões plenárias, Mesa Diretora, audiências públicas e arborização em Assú/RN provenientes de `acu.rn.leg.br` e `assu.rn.gov.br`, armazenadas localmente em `assets/img/`.

> **Nota sobre dados demonstrativos:** O cenário da *12ª Sessão Ordinária* (`18/03/2026`), o *PL 012/2026* (*Arborização de praças públicas*), o *REQ 044/2026*, o *PL 009/2026* e o *Edital de exemplo 01/2026* são registros demonstrativos para validação de fluxo visual.

## Principais rotas geradas (`dist/rotas.json`)

| Rota | Conteúdo |
|---|---|
| `/` | Busca por categoria, faixa da 12ª Sessão Ordinária, 4 atalhos, notícias com fotos reais, matérias, agenda e Conheça a Câmara |
| `/busca/` | Busca dinâmica com destaque de termo, filtros e estado vazio contextual com botão *Buscar em todos* |
| `/a-camara/` | Conheça a Câmara, história do Palácio Ulisses Olegário Lins Caldas, estrutura, documentos e informações de visita |
| `/mesa-diretora/` | Composição oficial Biênio 2025–2026 (Júnior do Trapiá, Gigi da Saúde, Wedson e Tê) |
| `/vereadores/` | Diretório dos 15 vereadores reais (2025–2028) com busca, filtros por partido/comissão e perfis individuais (`/vereadores/<slug>/`) |
| `/comissoes/` | Comissões permanentes oficiais, membros e parecer demonstrativo do PL 012/2026 |
| `/agenda/` | Calendário mensal (março de 2026), remarcação de audiência pública, sessões anteriores e Agenda da Presidência |
| `/sessoes/12-2026/` | Pauta da sessão, além das simulações `/ao-vivo/` e `/arquivo/` |
| `/materias/` e `/legislacao/` | Central de consulta legislativa, detalhe `/materias/pl-012-2026/` (com simulação de erro de PDF) e acervo oficial |
| `/noticias/` | Notícias da Câmara com fotos reais, abas por categoria e páginas de leitura |
| `/servicos/` e `/atendimento/` | Carta de serviços ao cidadão, FAQ real da Câmara e seleção entre e-SIC e Ouvidoria |
| `/transparencia/` e `/editais/` | Diretório de transparência integrado ao AgiliCloud e lista cronológica de editais |
| `/acessibilidade/` e `/mapa-do-prototipo/` | Controles de alto contraste, modo escuro, ampliação de fonte e índice completo de rotas |

## Publicação no GitHub Pages

O workflow `.github/workflows/pages.yml` compila e valida todo o projeto na branch `main` e publica `dist/` em `https://artursn002.github.io/portal-camara-assu-rn/`.
