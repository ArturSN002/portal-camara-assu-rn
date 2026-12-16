"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const browserSource = fs.readFileSync(
  path.join(__dirname, "../assets/portal.js"),
  "utf8"
);
const storageMap = new Map();

function classListMock(initial = []) {
  const set = new Set(initial);
  return {
    add: (...cls) => cls.forEach(c => set.add(c)),
    remove: (...cls) => cls.forEach(c => set.delete(c)),
    contains: c => set.has(c),
    toggle(c, force) {
      if (force === undefined) {
        if (set.has(c)) { set.delete(c); return false; }
        set.add(c); return true;
      }
      if (force) { set.add(c); return true; }
      set.delete(c); return false;
    },
  };
}

function element(tag = "div", dataset = {}) {
  return {
    tag,
    dataset: { ...dataset },
    listeners: {},
    className: "",
    children: [],
    textContent: "",
    value: "",
    hidden: false,
    disabled: false,
    attributes: {},
    classList: classListMock(),
    setAttribute(k, v) { this.attributes[k] = String(v); },
    getAttribute(k) { return this.attributes[k] ?? null; },
    removeAttribute(k) { delete this.attributes[k]; },
    append(...children) { this.children.push(...children); },
    replaceChildren(...children) { this.children = [...children]; },
    focus() {},
    querySelector: () => null,
    querySelectorAll: () => [],
    addEventListener(name, cb) { this.listeners[name] = cb; },
    fire(name, extra = {}) {
      if (this.disabled) return;
      let prevented = false;
      this.listeners[name]?.({ preventDefault() { prevented = true; }, stopPropagation() {}, ...extra });
      return prevented;
    },
  };
}

function runScenario({ search = "", index = [], byId = {}, selectors = {} } = {}) {
  const docElement = element("html");
  const toast = element("div");
  const location = { pathname: "/portal-camara-assu-rn/busca/", search };

  const allMap = {
    "[data-theme-toggle]": [],
    "[data-contrast-toggle]": [],
    "[data-font-size]": [],
    "[data-dropdown-btn]": [],
    "[data-drawer-toggle]": [],
    "[data-news-slide]": [],
    "[data-perfil-tab]": [],
    "[data-perfil-panel]": [],
    "[data-atuacao-item]": [],
    ".comissao-item": [],
    ".comissao-detalhe": [],
    ".agenda-item": [],
    ".agenda-filter-btn": [],
    "[data-cal-day]": [],
    "[data-accordion-toggle]": [],
    "[data-simulate-pdf-error]": [],
    "[data-retry-pdf]": [],
    "[data-copy-link]": [],
    "[data-print-page]": [],
    ".news-card": [],
    ".servico-card": [],
    "[data-assunto]": [],
    ".edital-item": [],
    "[data-contrast-status]": [],
    ...selectors,
  };

  const singleMap = {
    ".toast": toast,
    "[data-inline-status]": null,
    ...Object.fromEntries(Object.entries(allMap).map(([k, v]) => [k, Array.isArray(v) ? (v[0] || null) : v])),
  };

  const docListeners = {};
  const document = {
    documentElement: docElement,
    body: { dataset: { base: "../" } },
    createElement: tag => element(tag),
    createTextNode: txt => ({ nodeType: 3, textContent: txt }),
    getElementById: id => byId[id] || null,
    querySelectorAll: sel => (Array.isArray(allMap[sel]) ? allMap[sel] : allMap[sel] ? [allMap[sel]] : []),
    querySelector: sel => singleMap[sel] || null,
    addEventListener(name, cb) {
      docListeners[name] = docListeners[name] || [];
      docListeners[name].push(cb);
    },
  };

  const window = {
    location,
    portalIndex: index,
    history: { replaceState() {} },
    print() {},
  };

  const localStorage = {
    getItem: k => storageMap.get(k) ?? null,
    setItem: (k, v) => storageMap.set(k, String(v)),
  };

  vm.runInNewContext(browserSource, {
    window,
    document,
    location,
    localStorage,
    navigator: {},
    URLSearchParams,
    Date,
    setTimeout: () => 1,
    clearTimeout() {},
  });

  return {
    docElement,
    toast,
    fireDoc(name, extra = {}) {
      (docListeners[name] || []).forEach(cb => cb({ preventDefault() {}, stopPropagation() {}, ...extra }));
    },
  };
}

const sampleIndex = [
  {
    path: "materias/pl-012-2026",
    title: "PL 012/2026 — Arborização de praças públicas",
    description: "Propõe diretrizes para arborização nas praças de Assú.",
    group: "Matéria legislativa",
    scope: "materias",
    date: "16/03/2026",
    isoDate: "2026-03-16",
    badge: "Em pauta",
    cta: "Ver matéria",
    keywords: "arborizacao",
    priority: 25,
  },
  {
    path: "sessoes/12-2026",
    title: "12ª Sessão Ordinária",
    description: "Ordem do Dia inclui debate sobre arborização.",
    group: "Sessão plenária",
    scope: "sessoes",
    date: "18/03/2026",
    isoDate: "2026-03-18",
    badge: "Agendada",
    cta: "Ver pauta",
    keywords: "arborizacao",
    priority: 18,
  },
  {
    path: "noticias/arborizacao",
    title: "Projeto sobre arborização entra na pauta da Câmara",
    description: "Proposição PL 012/2026 será apreciada em plenário.",
    group: "Notícia",
    scope: "noticias",
    date: "16/03/2026",
    isoDate: "2026-03-16",
    badge: "Plenário",
    cta: "Ler notícia",
    keywords: "arborizacao",
    priority: 15,
  },
  {
    path: "vereadores/junior-do-trapia",
    title: "Júnior do Trapiá",
    description: "Presidente da Mesa Diretora (PT).",
    group: "Vereadores",
    scope: "vereadores",
    date: "2025–2028",
    isoDate: "2025-01-01",
    badge: "PT",
    cta: "Ver perfil",
    keywords: "joao batista junior trapia",
    priority: 10,
  },
];

// 1. Busca por 'arborizacao' em todos -> 3 resultados e link relativo válido
const searchResults = element("div");
const searchCount = element("h2");
const searchEmpty = element("div");
const searchEmptyTitle = element("h3");
const searchInput = element("input");
const searchAllBtn = element("button");
const scopeBtns = ["todos", "materias", "legislacao", "sessoes", "vereadores", "noticias"].map(s =>
  element("button", { searchScope: s })
);

runScenario({
  search: "?q=arborizacao&escopo=todos",
  index: sampleIndex,
  selectors: {
    "[data-search-results]": [searchResults],
    "[data-search-count]": [searchCount],
    "[data-search-empty]": [searchEmpty],
    "[data-search-empty-title]": [searchEmptyTitle],
    "[data-search-input]": [searchInput],
    "[data-search-all]": [searchAllBtn],
    "[data-search-scope]": scopeBtns,
  },
});

assert.equal(searchResults.children.length, 3);
assert.equal(searchEmpty.hidden, true);
assert.match(searchCount.textContent, /3 resultados/);
const firstArticleLink = searchResults.children[0].children[1].children[0];
assert.equal(firstArticleLink.href, "../materias/pl-012-2026/");

// 2. Busca por 'arborizacao' em vereadores -> vazio -> 'Buscar em todos' restaura 3 resultados
scopeBtns.find(b => b.dataset.searchScope === "vereadores").fire("click");
assert.equal(searchResults.hidden, true);
assert.equal(searchEmpty.hidden, false);
assert.match(searchEmptyTitle.textContent, /Nenhum vereador encontrado/);

searchAllBtn.fire("click");
assert.equal(searchEmpty.hidden, true);
assert.equal(searchResults.children.length, 3);

// 3. Atendimento e-SIC <-> Ouvidoria
const cardEsic = element("button");
const cardOuv = element("button");
const fichaEsic = element("section");
const fichaOuv = element("section");
runScenario({
  search: "?canal=ouvidoria",
  byId: {
    "card-esic": cardEsic,
    "card-ouvidoria": cardOuv,
    "ficha-esic": fichaEsic,
    "ficha-ouvidoria": fichaOuv,
  },
});
assert.equal(cardOuv.getAttribute("aria-checked"), "true");
assert.equal(fichaOuv.hidden, false);
assert.equal(fichaEsic.hidden, true);
cardEsic.fire("click");
assert.equal(cardEsic.getAttribute("aria-checked"), "true");
assert.equal(fichaEsic.hidden, false);

// 4. Modo Escuro e Alto Contraste persistentes
const themeBtn = element("button");
const contrastBtn = element("button");
const { docElement } = runScenario({
  selectors: {
    "[data-theme-toggle]": [themeBtn],
    "[data-contrast-toggle]": [contrastBtn],
  },
});
themeBtn.fire("click");
assert.equal(storageMap.get("camara-assu-theme"), "dark");
assert.equal(docElement.classList.contains("dark"), true);

contrastBtn.fire("click");
assert.equal(storageMap.get("camara-assu-contrast"), "on");
assert.equal(docElement.classList.contains("high-contrast"), true);
assert.equal(docElement.classList.contains("dark"), false);

// 5. Falha ao abrir PDF em PL 012/2026
const simErrBtn = element("button");
const retryBtn = element("button");
const pdfErrBox = element("div");
const pdfOkBox = element("p");
pdfErrBox.hidden = true;
pdfOkBox.hidden = true;

runScenario({
  byId: { "pdf-error-box": pdfErrBox, "texto-pdf-feedback": pdfOkBox },
  selectors: {
    "[data-simulate-pdf-error]": [simErrBtn],
    "[data-retry-pdf]": [retryBtn],
  },
});
simErrBtn.fire("click");
assert.equal(pdfErrBox.hidden, false);
retryBtn.fire("click");
assert.equal(pdfErrBox.hidden, true);
assert.equal(pdfOkBox.hidden, false);

// 6. V04, V05, V06: Agenda — contraste em alternância Lista/Calendário, estado de mês único e ordem móvel
const agendaLayout = element("div", { view: "list" });
const agendaCalCol = element("aside");
agendaCalCol.classList.add("order-2", "lg:order-1", "lg:col-span-4");
const agendaEventsCol = element("div");
agendaEventsCol.classList.add("order-1", "lg:order-2", "lg:col-span-8");
const viewListBtn = element("button");
viewListBtn.classList.add("bg-primary", "text-on-primary");
const viewCalBtn = element("button");
viewCalBtn.classList.add("text-on-surface-variant", "hover:bg-surface-container");
const monthPrevBtn = element("button");
const monthNextBtn = element("button");
const currentMonthLabel = element("span");
const agendaSubtitle = element("p");
const agendaCalTitle = element("h2");
const agendaCalGrid = element("div");
const agendaCalLegend = element("div");
const agendaEventsHeading = element("h2");
const agendaCount = element("span");
const agendaEmpty = element("div");
const agendaEmptyText = element("p");
const backToMarchBtn = element("button");
const clearDayBtn = element("button");

const agendaItems = [
  element("article", { year: "2026", month: "3", cat: "sessoes", day: "18" }),
  element("article", { year: "2026", month: "3", cat: "audiencias", day: "20" }),
  element("article", { year: "2026", month: "3", cat: "comissoes", day: "23" }),
];
const agendaFilterBtns = ["todos", "sessoes", "audiencias", "comissoes"].map(cat =>
  element("button", { cat })
);

runScenario({
  byId: {
    "agenda-layout": agendaLayout,
    "agenda-calendario-col": agendaCalCol,
    "agenda-eventos-col": agendaEventsCol,
    "view-list-btn": viewListBtn,
    "view-cal-btn": viewCalBtn,
    "month-prev-btn": monthPrevBtn,
    "month-next-btn": monthNextBtn,
    "current-month-label": currentMonthLabel,
    "agenda-subtitle": agendaSubtitle,
    "agenda-cal-title": agendaCalTitle,
    "agenda-cal-grid": agendaCalGrid,
    "agenda-cal-legend": agendaCalLegend,
    "agenda-events-heading": agendaEventsHeading,
    "agenda-count": agendaCount,
    "agenda-empty": agendaEmpty,
    "agenda-empty-text": agendaEmptyText,
    "btn-voltar-marco": backToMarchBtn,
    "btn-limpar-dia-agenda": clearDayBtn,
  },
  selectors: {
    ".agenda-item": agendaItems,
    ".agenda-filter-btn": agendaFilterBtns,
  },
});

// Março inicial: 31 células (1º de março 2026 = domingo, sem células vazias) e 3 eventos
assert.equal(agendaCalGrid.children.length, 31);
assert.equal(agendaItems.filter(it => !it.hidden).length, 3);
assert.equal(monthPrevBtn.disabled, true);
assert.equal(monthNextBtn.disabled, false);

// Filtrar por dia 18 em março
agendaFilterBtns[0].fire("click");
const day18Btn = agendaCalGrid.children[17];
assert.equal(day18Btn.dataset.calDay, "18");
day18Btn.fire("click");
assert.equal(agendaItems.filter(it => !it.hidden).length, 1);
assert.match(agendaCount.textContent, /18\/03\/2026/);

// V04 + V06: alternar para Calendário remove classes inativas e move grade antes dos eventos no celular
viewCalBtn.fire("click");
assert.equal(viewCalBtn.getAttribute("aria-pressed"), "true");
assert.equal(viewListBtn.getAttribute("aria-pressed"), "false");
assert.equal(viewCalBtn.classList.contains("bg-primary"), true);
assert.equal(viewCalBtn.classList.contains("text-on-primary"), true);
assert.equal(viewCalBtn.classList.contains("text-on-surface-variant"), false);
assert.equal(viewCalBtn.classList.contains("hover:bg-surface-container"), false);
assert.equal(agendaLayout.dataset.view, "cal");
assert.equal(agendaCalCol.classList.contains("order-1"), true);
assert.equal(agendaEventsCol.classList.contains("order-2"), true);
// Filtro do dia 18 preservado
assert.equal(agendaItems.filter(it => !it.hidden).length, 1);

// V05: avançar para abril reconstrói grade (3 vazias + 30 dias = 33 células) e esvazia lista sem manter março
monthNextBtn.fire("click");
assert.equal(currentMonthLabel.textContent, "Abril de 2026");
assert.match(agendaSubtitle.textContent, /abril de 2026/);
assert.equal(agendaCalTitle.textContent, "Calendário — Abril 2026");
assert.equal(agendaCalGrid.children.length, 33);
assert.equal(agendaItems.filter(it => !it.hidden).length, 0);
assert.equal(agendaEmpty.hidden, false);
assert.equal(backToMarchBtn.hidden, false);
assert.equal(agendaCount.textContent, "0 evento(s) em abril de 2026");
assert.equal(monthNextBtn.disabled, true);

// Voltar para março restaura 3 eventos e voltar para Lista restaura ordem
monthPrevBtn.fire("click");
assert.equal(currentMonthLabel.textContent, "Março de 2026");
assert.equal(agendaItems.filter(it => !it.hidden).length, 3);
assert.equal(agendaEmpty.hidden, true);
viewListBtn.fire("click");
assert.equal(agendaLayout.dataset.view, "list");
assert.equal(agendaEventsCol.classList.contains("order-1"), true);
assert.equal(agendaCalCol.classList.contains("order-2"), true);

// 7. V07: Confirmação inline em /acessibilidade/ não dispara .toast fixa
const inlineStatus = element("p");
const accContrastBtn = element("button");
const v07Res = runScenario({
  selectors: {
    "[data-inline-status]": [inlineStatus],
    "[data-contrast-toggle]": [accContrastBtn],
  },
});
accContrastBtn.fire("click");
assert.match(inlineStatus.textContent, /alto contraste/i);
assert.equal(v07Res.toast.textContent, "");

// 8. Conferência do índice gerado real para 'arborizacao' (apenas 3 resultados pertinentes, sem bônus artificial)
const realIndexPath = path.join(__dirname, "../dist/assets/search-index.js");
if (fs.existsSync(realIndexPath)) {
  const idxCtx = { window: {} };
  vm.runInNewContext(fs.readFileSync(realIndexPath, "utf8"), idxCtx);
  const realResults = element("div");
  const realCount = element("h2");
  runScenario({
    search: "?q=arborizacao&escopo=todos",
    index: idxCtx.window.portalIndex,
    selectors: {
      "[data-search-results]": [realResults],
      "[data-search-count]": [realCount],
    },
  });
  assert.equal(realResults.children.length, 3);
  const returnedPaths = realResults.children.map(card => card.children[1].children[0].href);
  assert.equal(returnedPaths[0], "../materias/pl-012-2026/");
  assert.deepEqual(
    [...returnedPaths].sort(),
    ["../materias/pl-012-2026/", "../noticias/arborizacao/", "../sessoes/12-2026/"]
  );
}

// 9. Drawer do painel administrativo (#btn-panel-menu, #panel-sidebar-drawer, Escape)
const panelBtn = element("button");
const panelCloseBtn = element("button");
const panelDrawer = element("nav");
const panelBackdrop = element("div");
panelDrawer.hidden = true;
panelBackdrop.hidden = true;
const panelRes = runScenario({
  byId: {
    "btn-panel-menu": panelBtn,
    "btn-close-panel-menu": panelCloseBtn,
    "panel-sidebar-drawer": panelDrawer,
    "panel-sidebar-backdrop": panelBackdrop,
  },
});
panelBtn.fire("click");
assert.equal(panelDrawer.hidden, false);
assert.equal(panelBackdrop.hidden, false);
assert.equal(panelBtn.getAttribute("aria-expanded"), "true");
panelRes.fireDoc("keydown", { key: "Escape" });
assert.equal(panelDrawer.hidden, true);
assert.equal(panelBackdrop.hidden, true);
assert.equal(panelBtn.getAttribute("aria-expanded"), "false");

console.log(
  "Fluxos do Portal da Câmara Municipal de Assú/RN conferidos: busca (inclusive índice real), e-SIC/Ouvidoria, tema/contraste/status inline, agenda (V04-V07) e drawer do painel."
);

// 10. P01: Validação e redirecionamento único de #form-nova-sessao em dist/painel/agenda/nova-sessao/index.html
const novaSessaoPath = path.join(__dirname, "../dist/painel/agenda/nova-sessao/index.html");
if (fs.existsSync(novaSessaoPath)) {
  const nsHtml = fs.readFileSync(novaSessaoPath, "utf8");
  const scripts = [...nsHtml.matchAll(/<script(?![^>]*src=)(?![^>]*tailwind)[^>]*>([\s\S]*?)<\/script>/g)];
  const nsScript = scripts.map(m => m[1]).join("\n");

  const byIdNs = {
    "convocacao-anexo": element("div"),
    "convocacao-vazia": element("p"),
    "btn-remover-convocacao": element("button"),
    "btn-anexar-convocacao": element("button"),
    "form-nova-sessao": element("form"),
    "erro-nova-sessao": element("div"),
    "erro-nova-sessao-texto": element("span"),
    "status-nova-sessao": element("div"),
    "status-nova-sessao-texto": element("span"),
    "btn-salvar-rascunho": element("button"),
    "sessao-numero": element("input"),
    "sessao-data": element("input"),
    "sessao-inicio": element("input"),
    "sessao-fim": element("input"),
    "sessao-local": element("input"),
    "sessao-transmissao": element("input"),
    "msg-numero-duplicado": element("p"),
    "msg-horario-incompativel": element("p"),
  };
  byIdNs["erro-nova-sessao"].hidden = true;
  byIdNs["status-nova-sessao"].hidden = true;
  byIdNs["sessao-numero"].value = "12ª";
  byIdNs["sessao-data"].value = "18/03/2026";
  byIdNs["sessao-inicio"].value = "10h00";
  byIdNs["sessao-fim"].value = "09h00";
  byIdNs["sessao-local"].value = "Plenário Dr. João Marcolino de Vasconcelos";
  byIdNs["sessao-transmissao"].value = "";

  const winNs = { location: { href: "" } };
  vm.runInNewContext(nsScript, {
    window: winNs,
    document: { getElementById: id => byIdNs[id] || null },
    sessionStorage: { setItem() {} },
  });

  // 10a. Horário inválido mantém na página e marca erro
  const preventedBad = byIdNs["form-nova-sessao"].fire("submit");
  assert.equal(preventedBad, true);
  assert.equal(byIdNs["erro-nova-sessao"].hidden, false);
  assert.equal(byIdNs["sessao-fim"].getAttribute("aria-invalid"), "true");
  assert.equal(winNs.location.href, "");

  // 10b. Dados válidos avançam uma única vez para pauta-12-2026/
  byIdNs["sessao-fim"].value = "12h00";
  const preventedOk = byIdNs["form-nova-sessao"].fire("submit");
  assert.equal(preventedOk, true);
  assert.equal(byIdNs["erro-nova-sessao"].hidden, true);
  assert.match(winNs.location.href, /pauta-12-2026\/$/);
  console.log("Validação P01 (nova sessão -> pauta) conferida.");
}
