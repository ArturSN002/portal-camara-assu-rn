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
    children: [],
    textContent: "",
    value: "",
    hidden: false,
    disabled: false,
    attributes: {},
    classList: classListMock(),
    setAttribute(k, v) { this.attributes[k] = String(v); },
    getAttribute(k) { return this.attributes[k] ?? null; },
    append(...children) { this.children.push(...children); },
    replaceChildren(...children) { this.children = [...children]; },
    querySelector: () => null,
    querySelectorAll: () => [],
    addEventListener(name, cb) { this.listeners[name] = cb; },
    fire(name, extra = {}) {
      this.listeners[name]?.({ preventDefault() {}, stopPropagation() {}, ...extra });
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
    ...Object.fromEntries(Object.entries(allMap).map(([k, v]) => [k, Array.isArray(v) ? (v[0] || null) : v])),
  };

  const document = {
    documentElement: docElement,
    body: { dataset: { base: "../" } },
    createElement: tag => element(tag),
    createTextNode: txt => ({ nodeType: 3, textContent: txt }),
    getElementById: id => byId[id] || null,
    querySelectorAll: sel => (Array.isArray(allMap[sel]) ? allMap[sel] : allMap[sel] ? [allMap[sel]] : []),
    querySelector: sel => singleMap[sel] || null,
    addEventListener() {},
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
    setTimeout: () => 1,
    clearTimeout() {},
  });

  return { docElement, toast };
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

console.log(
  "Fluxos do Portal da Câmara Municipal de Assú/RN conferidos: busca, estado vazio + buscar em todos, e-SIC/Ouvidoria, modo escuro/alto contraste e erro de PDF."
);
