(() => {
  "use strict";
  const themeKey = "camara-assu-theme";
  const contrastKey = "camara-assu-contrast";
  const fontKey = "camara-assu-font";
  const base = document.body?.dataset?.base || "./";

  const selectAll = (selector, root = document) => [...root.querySelectorAll(selector)];
  const node = (tag, text = "", className = "") => {
    const el = document.createElement(tag);
    el.textContent = text;
    if (className) el.className = className;
    return el;
  };
  const normalize = (text = "") =>
    text
      .toString()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .trim();

  let toastTimeout;
  function notify(message) {
    const inlineStatus = document.querySelector("[data-inline-status]");
    if (inlineStatus) {
      inlineStatus.textContent = message;
      return;
    }
    const output = document.querySelector(".toast");
    if (!output) return;
    output.textContent = message;
    clearTimeout(toastTimeout);
    toastTimeout = setTimeout(() => {
      output.textContent = "";
    }, 4500);
  }

  function syncInlineStatusSummary() {
    const inlineStatus = document.querySelector("[data-inline-status]");
    if (!inlineStatus) return;
    const isContrast = document.documentElement?.classList?.contains?.("high-contrast");
    const isDark = document.documentElement?.classList?.contains?.("dark");
    const isXl = document.documentElement?.classList?.contains?.("font-xl");
    const isLg = document.documentElement?.classList?.contains?.("font-lg");
    const themeLabel = isContrast ? "alto contraste" : isDark ? "modo escuro" : "tema claro";
    const fontLabel = isXl ? "texto ampliado (A++)" : isLg ? "texto grande (A+)" : "texto padrão (A)";
    inlineStatus.textContent = `Preferências atuais: ${themeLabel}, ${fontLabel}.`;
  }

  function safeSetStorage(key, val) {
    try {
      localStorage.setItem(key, val);
    } catch {
      /* ambiente sem storage persistente */
    }
  }

  function safeGetStorage(key) {
    try {
      return localStorage.getItem(key);
    } catch {
      return null;
    }
  }

  /* 1. Tema escuro, Alto Contraste e Tamanho da fonte */
  function syncThemeUI() {
    const isDark = document.documentElement?.classList?.contains?.("dark") || false;
    selectAll("[data-theme-toggle]").forEach(btn => {
      btn.setAttribute("aria-pressed", isDark ? "true" : "false");
      btn.setAttribute("aria-label", isDark ? "Alternar para modo claro" : "Alternar para modo escuro");
      const icon = btn.querySelector?.("[data-theme-icon]");
      if (icon) icon.textContent = isDark ? "light_mode" : "dark_mode";
      const label = btn.querySelector?.("[data-theme-label]");
      if (label) label.textContent = isDark ? "Tema claro" : "Modo escuro";
    });
  }

  function syncContrastUI() {
    const isContrast = document.documentElement?.classList?.contains?.("high-contrast") || false;
    selectAll("[data-contrast-toggle]").forEach(btn => {
      btn.setAttribute("aria-pressed", isContrast ? "true" : "false");
      const label = btn.querySelector?.("[data-contrast-label]");
      if (label) {
        label.textContent = isContrast ? "Alto contraste: Ativo (Voltar ao claro)" : "Alto contraste";
      }
    });
    selectAll("[data-contrast-status]").forEach(el => {
      el.hidden = !isContrast;
    });
  }

  function syncCompactNav() {
    const root = document.documentElement;
    if (!root?.classList || typeof window.getComputedStyle !== "function") return;
    const row = document.querySelector("[data-header-row]");
    const brand = document.querySelector("[data-header-brand]");
    const nav = document.querySelector(".portal-desktop-nav");
    if (!row || !brand || !nav) return;

    root.classList.remove("nav-compact");
    if (window.getComputedStyle(nav).display === "none") return;

    const rowStyle = window.getComputedStyle(row);
    const padX = (parseFloat(rowStyle.paddingLeft) || 0) + (parseFloat(rowStyle.paddingRight) || 0);
    const available = row.clientWidth - padX;
    const needed = brand.getBoundingClientRect().width + nav.scrollWidth + 20;
    if (needed > available || row.scrollWidth > row.clientWidth + 1) {
      root.classList.add("nav-compact");
    }
  }

  function applyFontSize(mode) {
    const root = document.documentElement;
    if (!root?.classList) return;
    root.classList.remove("font-lg", "font-xl");
    if (mode === "lg") root.classList.add("font-lg");
    if (mode === "xl") root.classList.add("font-xl");
    selectAll("[data-font-size]").forEach(btn => {
      btn.setAttribute("aria-pressed", btn.dataset.fontSize === mode ? "true" : "false");
    });
    syncCompactNav();
  }

  function initAccessibilityControls() {
    const savedTheme = safeGetStorage(themeKey);
    if (savedTheme === "dark") document.documentElement?.classList?.add("dark");
    const savedContrast = safeGetStorage(contrastKey);
    if (savedContrast === "on") document.documentElement?.classList?.add("high-contrast");
    const savedFont = safeGetStorage(fontKey) || "md";
    applyFontSize(savedFont);
    syncThemeUI();
    syncContrastUI();
    syncInlineStatusSummary();

    window.addEventListener?.("resize", syncCompactNav);
    document.fonts?.ready?.then?.(syncCompactNav);

    selectAll("[data-theme-toggle]").forEach(btn => {
      btn.addEventListener("click", () => {
        const isDark = document.documentElement?.classList?.toggle("dark");
        if (isDark && document.documentElement?.classList?.contains("high-contrast")) {
          document.documentElement.classList.remove("high-contrast");
          safeSetStorage(contrastKey, "off");
          syncContrastUI();
        }
        safeSetStorage(themeKey, isDark ? "dark" : "light");
        syncThemeUI();
        notify(isDark ? "Modo escuro ativado." : "Tema claro ativado.");
      });
    });

    selectAll("[data-contrast-toggle]").forEach(btn => {
      btn.addEventListener("click", () => {
        const isContrast = document.documentElement?.classList?.toggle("high-contrast");
        if (isContrast) {
          document.documentElement?.classList?.remove("dark");
          safeSetStorage(themeKey, "light");
          syncThemeUI();
        }
        safeSetStorage(contrastKey, isContrast ? "on" : "off");
        syncContrastUI();
        notify(isContrast ? "Modo de alto contraste ativado." : "Modo de alto contraste desativado.");
      });
    });

    selectAll("[data-font-size]").forEach(btn => {
      btn.addEventListener("click", () => {
        const mode = btn.dataset.fontSize || "md";
        safeSetStorage(fontKey, mode);
        applyFontSize(mode);
        notify(mode === "xl" ? "Texto ampliado (grande)." : mode === "lg" ? "Texto ampliado." : "Tamanho padrão restaurado.");
      });
    });
  }

  /* 2. Menu desktop dropdown e Drawer móvel */
  function initNavigation() {
    const dropdownBtns = selectAll("[data-dropdown-btn]");
    function closeAllDropdowns(exceptBtn = null) {
      dropdownBtns.forEach(btn => {
        if (btn === exceptBtn) return;
        const targetId = btn.getAttribute("aria-controls");
        const menu = targetId ? document.getElementById(targetId) : null;
        btn.setAttribute("aria-expanded", "false");
        if (menu) menu.hidden = true;
      });
    }

    dropdownBtns.forEach(btn => {
      const targetId = btn.getAttribute("aria-controls");
      const menu = targetId ? document.getElementById(targetId) : null;
      if (!menu) return;
      btn.addEventListener("click", event => {
        event.stopPropagation();
        const willOpen = btn.getAttribute("aria-expanded") !== "true";
        closeAllDropdowns(willOpen ? btn : null);
        btn.setAttribute("aria-expanded", willOpen ? "true" : "false");
        menu.hidden = !willOpen;
      });
    });

    document.addEventListener?.("click", event => {
      if (!event.target?.closest?.("[data-dropdown-wrapper]")) {
        closeAllDropdowns();
      }
    });

    const mobileBtn = document.getElementById("btn-mobile-menu");
    const mobileCloseBtn = document.getElementById("btn-close-mobile-menu");
    const mobileDrawer = document.getElementById("mobile-nav-drawer");
    const mobileBackdrop = document.getElementById("mobile-nav-backdrop");

    function setMobileOpen(open, restoreFocus = true) {
      if (!mobileDrawer || !mobileBtn) return;
      mobileDrawer.hidden = !open;
      if (mobileBackdrop) mobileBackdrop.hidden = !open;
      mobileBtn.setAttribute("aria-expanded", open ? "true" : "false");
      if (open) {
        mobileCloseBtn?.focus?.();
      } else if (restoreFocus) {
        mobileBtn.focus?.();
      }
    }

    mobileBtn?.addEventListener("click", () => setMobileOpen(true));
    mobileCloseBtn?.addEventListener("click", () => setMobileOpen(false));
    mobileBackdrop?.addEventListener("click", () => setMobileOpen(false));

    selectAll("[data-drawer-toggle]").forEach(btn => {
      btn.addEventListener("click", () => {
        const targetId = btn.getAttribute("aria-controls");
        const panel = targetId ? document.getElementById(targetId) : null;
        if (!panel) return;
        const willOpen = btn.getAttribute("aria-expanded") !== "true";
        selectAll("[data-drawer-toggle]").forEach(other => {
          const otherId = other.getAttribute("aria-controls");
          const otherPanel = otherId ? document.getElementById(otherId) : null;
          other.setAttribute("aria-expanded", "false");
          if (otherPanel) otherPanel.hidden = true;
        });
        btn.setAttribute("aria-expanded", willOpen ? "true" : "false");
        panel.hidden = !willOpen;
      });
    });

    document.addEventListener?.("keydown", event => {
      if (event.key === "Escape") {
        closeAllDropdowns();
        if (mobileDrawer && !mobileDrawer.hidden) setMobileOpen(false, true);
      }
    });
  }

  function initPanelNavigation() {
    const panelBtn = document.getElementById("btn-panel-menu");
    const panelCloseBtn = document.getElementById("btn-close-panel-menu");
    const panelDrawer = document.getElementById("panel-sidebar-drawer");
    const panelBackdrop = document.getElementById("panel-sidebar-backdrop");
    if (!panelDrawer || !panelBtn) return;

    function setPanelOpen(open, restoreFocus = true) {
      panelDrawer.hidden = !open;
      if (panelBackdrop) panelBackdrop.hidden = !open;
      panelBtn.setAttribute("aria-expanded", open ? "true" : "false");
      if (open) {
        panelCloseBtn?.focus?.();
      } else if (restoreFocus) {
        panelBtn.focus?.();
      }
    }

    panelBtn.addEventListener("click", () => setPanelOpen(true));
    panelCloseBtn?.addEventListener("click", () => setPanelOpen(false));
    panelBackdrop?.addEventListener("click", () => setPanelOpen(false));

    document.addEventListener?.("keydown", event => {
      if (event.key === "Escape" && !panelDrawer.hidden) {
        setPanelOpen(false, true);
      }
    });
  }

  /* 3. Busca da página inicial + página /busca/ */
  const SCOPE_META = {
    todos: { label: "Todos", emptyWord: "registro" },
    materias: { label: "Matérias", emptyWord: "matéria" },
    legislacao: { label: "Legislação", emptyWord: "norma" },
    sessoes: { label: "Sessões", emptyWord: "sessão" },
    vereadores: { label: "Vereadores", emptyWord: "vereador" },
    noticias: { label: "Notícias", emptyWord: "notícia" },
  };

  function setPillActive(buttons, activeBtn) {
    buttons.forEach(b => {
      const active = b === activeBtn;
      b.setAttribute("aria-selected", active ? "true" : "false");
      b.classList?.toggle("bg-primary", active);
      b.classList?.toggle("text-on-primary", active);
      b.classList?.toggle("hover:bg-primary-container", active);
      b.classList?.toggle("bg-surface-container-lowest", !active);
      b.classList?.toggle("border", !active);
      b.classList?.toggle("border-outline-variant", !active);
      b.classList?.toggle("text-on-surface-variant", !active);
      b.classList?.toggle("hover:bg-surface-container", !active);
      if (active) b.classList?.toggle("text-on-surface", false);
    });
  }

  function initHomeSearch() {
    const form = document.querySelector("form[data-home-search]");
    if (!form) return;
    const scopeBtns = selectAll(".camara-scope-btn", form.parentElement || document);
    const hiddenScope = form.querySelector?.('input[name="escopo"]') || form.elements?.namedItem?.("escopo");
    const mobileScope = document.querySelector("[data-mobile-scope]");

    scopeBtns.forEach(btn => {
      btn.addEventListener("click", () => {
        setPillActive(scopeBtns, btn);
        const val = btn.dataset.scope || "todos";
        if (hiddenScope) hiddenScope.value = val;
        if (mobileScope) mobileScope.value = val;
      });
    });

    mobileScope?.addEventListener("change", () => {
      const val = mobileScope.value || "todos";
      if (hiddenScope) hiddenScope.value = val;
      const matching = scopeBtns.find(b => b.dataset.scope === val);
      if (matching) setPillActive(scopeBtns, matching);
    });
  }

  function appendHighlighted(parent, text, queryNorm) {
    if (!queryNorm) {
      parent.textContent = text;
      return;
    }
    const raw = String(text || "");
    const folded = raw.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
    const idx = folded.indexOf(queryNorm);
    if (idx === -1) {
      parent.textContent = raw;
      return;
    }
    // Map folded index roughly when diacritics length matches 1:1 (true for pt-BR NFD? Wait: in NFD, 'ç' becomes 2 chars!)
    // Use regex accent-insensitive matching directly on raw text so indices are exact!
    const pattern = queryNorm
      .split("")
      .map(ch => {
        const map = {
          a: "[aáàâãä]",
          e: "[eéèêë]",
          i: "[iíìîï]",
          o: "[oóòôõö]",
          u: "[uúùûü]",
          c: "[cç]",
          n: "[nñ]",
        };
        return map[ch] || ch.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      })
      .join("");
    try {
      const re = new RegExp(`(${pattern})`, "gi");
      const parts = raw.split(re);
      parts.forEach((part, i) => {
        if (!part) return;
        if (i % 2 === 1) {
          const mark = node("mark", part, "bg-secondary-container text-on-secondary-container px-1 rounded-sm font-medium");
          parent.append(mark);
        } else {
          parent.append(document.createTextNode(part));
        }
      });
    } catch {
      parent.textContent = raw;
    }
  }

  function initSearchPage() {
    const listEl = document.querySelector("[data-search-results]");
    const countEl = document.querySelector("[data-search-count]");
    if (!listEl || !countEl) return;

    const form = document.querySelector("[data-search-form]");
    const input = document.querySelector("[data-search-input]");
    const scopeBtns = selectAll("[data-search-scope]");
    const sortSelect = document.querySelector("[data-search-sort]");
    const clearBtn = document.querySelector("[data-search-clear]");
    const emptyBox = document.querySelector("[data-search-empty]");
    const emptyTitle = document.querySelector("[data-search-empty-title]");
    const emptyDesc = document.querySelector("[data-search-empty-desc]");
    const searchAllBtn = document.querySelector("[data-search-all]");
    const items = Array.isArray(window.portalIndex) ? window.portalIndex : [];

    const params = new URLSearchParams(location.search || "");
    let currentQuery = params.get("q") || "";
    let currentScope = params.get("escopo") || "todos";
    if (!SCOPE_META[currentScope]) currentScope = "todos";
    let currentSort = params.get("ordem") || "relevancia";

    if (input) input.value = currentQuery;
    if (sortSelect) sortSelect.value = currentSort;

    function syncUrl() {
      if (typeof window.history?.replaceState !== "function") return;
      const next = new URLSearchParams();
      if (currentQuery.trim()) next.set("q", currentQuery.trim());
      if (currentScope !== "todos") next.set("escopo", currentScope);
      if (currentSort !== "relevancia") next.set("ordem", currentSort);
      const qs = next.toString();
      window.history.replaceState(null, "", (location.pathname || "./") + (qs ? "?" + qs : ""));
    }

    function scoreItem(item, termNorm) {
      if (!termNorm) return item.priority || 10;
      const titleNorm = normalize(item.title);
      const descNorm = normalize(item.description);
      const keyNorm = normalize(item.keywords || "");
      let score = 0;
      if (titleNorm.includes(termNorm)) score += 30;
      if (keyNorm.includes(termNorm)) score += 20;
      if (descNorm.includes(termNorm)) score += 10;
      return score;
    }

    function render() {
      const term = currentQuery.trim();
      const termNorm = normalize(term);

      const activeBtn = scopeBtns.find(b => b.dataset.searchScope === currentScope) || scopeBtns[0];
      if (activeBtn) setPillActive(scopeBtns, activeBtn);

      let matches = items.filter(item => {
        const scopeMatch = currentScope === "todos" || item.scope === currentScope;
        if (!scopeMatch) return false;
        if (!termNorm) return true;
        const hay = normalize(`${item.title} ${item.description} ${item.group} ${item.keywords || ""} ${item.badge || ""}`);
        return hay.includes(termNorm);
      });

      if (currentSort === "recentes") {
        matches = [...matches].sort((a, b) => (b.isoDate || "").localeCompare(a.isoDate || ""));
      } else {
        matches = [...matches].sort((a, b) => scoreItem(b, termNorm) - scoreItem(a, termNorm));
      }

      const scopeLabel = SCOPE_META[currentScope]?.label || "Todos";
      if (term) {
        countEl.textContent = `${matches.length} ${matches.length === 1 ? "resultado" : "resultados"} para '${term}'` + (currentScope !== "todos" ? ` em ${scopeLabel}` : "");
      } else {
        countEl.textContent = `${matches.length} ${matches.length === 1 ? "registro disponível" : "registros disponíveis"}` + (currentScope !== "todos" ? ` em ${scopeLabel}` : "");
      }

      if (clearBtn) clearBtn.hidden = !term && currentScope === "todos";

      listEl.replaceChildren();
      if (!matches.length) {
        listEl.hidden = true;
        if (emptyBox) emptyBox.hidden = false;
        if (emptyTitle) {
          const word = SCOPE_META[currentScope]?.emptyWord || "registro";
          emptyTitle.textContent = term
            ? `Nenhum ${word} encontrado para ‘${term}’`
            : `Nenhum registro encontrado em ${scopeLabel}`;
        }
        if (emptyDesc) {
          emptyDesc.textContent = currentScope !== "todos"
            ? "Tente buscar esse assunto em todas as categorias."
            : "Tente outro termo ou limpe a busca para visualizar todo o acervo demonstrativo.";
        }
        if (searchAllBtn) searchAllBtn.hidden = currentScope === "todos";
        return;
      }

      listEl.hidden = false;
      if (emptyBox) emptyBox.hidden = true;

      matches.forEach(item => {
        const article = node("article", "", "p-6 flex flex-col gap-3");
        const top = node("div", "", "flex flex-wrap items-center justify-between gap-2");
        const badges = node("div", "", "flex flex-wrap items-center gap-2");
        badges.append(node("span", item.group || "Portal", "px-2.5 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-label text-label-sm text-on-surface"));
        if (item.badge) {
          badges.append(node("span", item.badge, "px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-sm"));
        }
        top.append(badges);
        if (item.date) {
          top.append(node("span", item.date, "font-mono text-mono-md text-on-surface-variant tabular-nums"));
        }

        const heading = node("h2", "", "font-headline text-headline-sm text-on-surface");
        const href = base + (item.path ? item.path.replace(/\/+$/, "") + "/" : "");
        const titleLink = node("a", "", "inline-block rounded-sm text-on-surface hover:text-primary hover:underline");
        titleLink.href = href;
        appendHighlighted(titleLink, item.title || "", termNorm);
        heading.append(titleLink);

        const desc = node("p", "", "font-body text-body-md text-on-surface-variant max-w-[780px]");
        appendHighlighted(desc, item.description || "", termNorm);

        const actionWrap = node("div", "", "pt-1");
        const actionLink = node("a", "", "min-h-[44px] inline-flex items-center gap-1.5 font-label text-label-lg text-primary hover:underline rounded-sm");
        actionLink.href = href;
        actionLink.append(node("span", item.cta || "Abrir página"));
        const arrow = node("span", "arrow_forward", "material-symbols-outlined text-[18px]");
        arrow.setAttribute("aria-hidden", "true");
        actionLink.append(arrow);
        actionWrap.append(actionLink);

        article.append(top, heading, desc, actionWrap);
        listEl.append(article);
      });
    }

    scopeBtns.forEach(btn => {
      btn.addEventListener("click", () => {
        currentScope = btn.dataset.searchScope || "todos";
        syncUrl();
        render();
      });
    });

    form?.addEventListener("submit", event => {
      event.preventDefault();
      currentQuery = input?.value || "";
      syncUrl();
      render();
    });

    sortSelect?.addEventListener("change", () => {
      currentSort = sortSelect.value || "relevancia";
      syncUrl();
      render();
    });

    clearBtn?.addEventListener("click", () => {
      currentQuery = "";
      currentScope = "todos";
      if (input) input.value = "";
      syncUrl();
      render();
      input?.focus?.();
    });

    searchAllBtn?.addEventListener("click", () => {
      currentScope = "todos";
      syncUrl();
      render();
    });

    render();
  }

  /* 4. Carrossel manual de notícias na Inicial */
  function initHomeNewsCarousel() {
    const slides = selectAll("[data-news-slide]");
    if (!slides.length) return;
    const prevBtn = document.getElementById("news-prev-btn");
    const nextBtn = document.getElementById("news-next-btn");
    const indicator = document.getElementById("news-page-indicator");
    let current = 0;

    function update(idx) {
      current = (idx + slides.length) % slides.length;
      slides.forEach((s, i) => {
        s.hidden = i !== current;
      });
      if (indicator) indicator.textContent = `${current + 1} / ${slides.length}`;
    }

    prevBtn?.addEventListener("click", () => update(current - 1));
    nextBtn?.addEventListener("click", () => update(current + 1));
    update(0);
  }

  /* 5. Diretório de Vereadores */
  function initVereadores() {
    const grid = document.getElementById("vereadores-grid");
    if (!grid) return;
    const nameInput = document.getElementById("input-buscar-nome");
    const partySelect = document.getElementById("select-partido");
    const commSelect = document.getElementById("select-comissao");
    const sortSelect = document.getElementById("select-ordenacao");
    const countEl = document.getElementById("vereadores-count");
    const emptyEl = document.getElementById("vereadores-empty");
    const chipsBox = document.getElementById("vereadores-chips");
    const clearAllBtn = document.getElementById("btn-limpar-vereadores");
    const cards = selectAll("[data-vereador-card]", grid);

    function renderChips() {
      if (!chipsBox) return;
      chipsBox.replaceChildren();
      const chips = [];
      if (nameInput?.value.trim()) {
        chips.push({ label: `Nome: ${nameInput.value.trim()}`, clear: () => { nameInput.value = ""; } });
      }
      if (partySelect && partySelect.value !== "todos") {
        chips.push({ label: `Partido: ${partySelect.value}`, clear: () => { partySelect.value = "todos"; } });
      }
      if (commSelect && commSelect.value !== "todas") {
        const optText = commSelect.options?.[commSelect.selectedIndex]?.text || commSelect.value;
        chips.push({ label: `Comissão: ${optText}`, clear: () => { commSelect.value = "todas"; } });
      }
      if (!chips.length) {
        chipsBox.append(node("span", "Nenhum filtro específico selecionado", "font-body text-body-sm text-on-surface-variant"));
        return;
      }
      chips.forEach(c => {
        const btn = node("button", "", "min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-secondary-container text-on-secondary-container border border-outline-variant font-label text-label-md hover:bg-surface-container");
        btn.type = "button";
        btn.append(node("span", c.label));
        const icon = node("span", "close", "material-symbols-outlined text-[16px]");
        icon.setAttribute("aria-hidden", "true");
        btn.append(icon);
        btn.addEventListener("click", () => {
          c.clear();
          apply();
        });
        chipsBox.append(btn);
      });
    }

    function apply() {
      const q = normalize(nameInput?.value || "");
      const party = partySelect?.value || "todos";
      const comm = commSelect?.value || "todas";
      const order = sortSelect?.value || "az";

      const sorted = [...cards].sort((a, b) => {
        const na = a.dataset.nome || "";
        const nb = b.dataset.nome || "";
        return order === "za" ? nb.localeCompare(na, "pt-BR") : na.localeCompare(nb, "pt-BR");
      });
      sorted.forEach(c => grid.append(c));

      let visible = 0;
      sorted.forEach(card => {
        const nome = normalize(card.dataset.nome || "");
        const full = normalize(card.dataset.fullname || "");
        const cardParty = card.dataset.partido || "";
        const cardComms = (card.dataset.comissoes || "").split(",");
        const ok =
          (!q || nome.includes(q) || full.includes(q)) &&
          (party === "todos" || cardParty === party) &&
          (comm === "todas" || cardComms.includes(comm));
        card.hidden = !ok;
        if (ok) visible += 1;
      });

      if (countEl) {
        countEl.textContent = `Exibindo ${visible} de ${cards.length} parlamentares (Legislatura 2025–2028)`;
      }
      if (emptyEl) emptyEl.hidden = visible > 0;
      renderChips();
    }

    [nameInput, partySelect, commSelect, sortSelect].forEach(el => {
      el?.addEventListener("input", apply);
      el?.addEventListener("change", apply);
    });
    clearAllBtn?.addEventListener("click", () => {
      if (nameInput) nameInput.value = "";
      if (partySelect) partySelect.value = "todos";
      if (commSelect) commSelect.value = "todas";
      if (sortSelect) sortSelect.value = "az";
      apply();
    });
    apply();
  }

  /* 6. Perfil parlamentar (abas + filtro Atuação) */
  function initPerfilParlamentar() {
    const tabBtns = selectAll("[data-perfil-tab]");
    const panels = selectAll("[data-perfil-panel]");
    if (tabBtns.length && panels.length) {
      tabBtns.forEach(btn => {
        btn.addEventListener("click", () => {
          const target = btn.dataset.perfilTab;
          tabBtns.forEach(b => {
            const active = b === btn;
            b.setAttribute("aria-selected", active ? "true" : "false");
            b.classList?.toggle("text-primary", active);
            b.classList?.toggle("border-primary", active);
            b.classList?.toggle("text-on-surface-variant", !active);
            b.classList?.toggle("border-transparent", !active);
          });
          panels.forEach(p => {
            p.hidden = p.dataset.perfilPanel !== target;
          });
        });
      });
    }

    const yearSel = document.getElementById("filtro-ano");
    const typeSel = document.getElementById("filtro-tipo");
    const items = selectAll("[data-atuacao-item]");
    const empty = document.getElementById("atuacao-empty");
    if (items.length && (yearSel || typeSel)) {
      const filter = () => {
        const y = yearSel?.value || "todos";
        const t = typeSel?.value || "todos";
        let vis = 0;
        items.forEach(it => {
          const ok = (y === "todos" || it.dataset.ano === y) && (t === "todos" || it.dataset.tipo === t);
          it.hidden = !ok;
          if (ok) vis += 1;
        });
        if (empty) empty.hidden = vis > 0;
      };
      yearSel?.addEventListener("change", filter);
      typeSel?.addEventListener("change", filter);
    }
  }

  /* 7. Comissões */
  function initComissoes() {
    const items = selectAll(".comissao-item");
    const panels = selectAll(".comissao-detalhe");
    if (!items.length || !panels.length) return;
    const searchInput = document.getElementById("input-buscar-comissao");
    const periodSel = document.getElementById("select-periodo");

    function selectComissao(id) {
      items.forEach(btn => {
        const active = btn.dataset.comissao === id;
        btn.setAttribute("aria-selected", active ? "true" : "false");
        btn.classList?.toggle("bg-surface-container-low", active);
        btn.classList?.toggle("border-primary", active);
        btn.classList?.toggle("bg-surface-container-lowest", !active);
        btn.classList?.toggle("border-transparent", !active);
      });
      panels.forEach(p => {
        p.hidden = p.dataset.comissaoPanel !== id;
      });
    }

    items.forEach(btn => {
      btn.addEventListener("click", () => selectComissao(btn.dataset.comissao));
    });

    searchInput?.addEventListener("input", () => {
      const q = normalize(searchInput.value);
      let firstVisible = null;
      items.forEach(btn => {
        const match = !q || normalize(btn.textContent).includes(q);
        btn.hidden = !match;
        if (match && !firstVisible) firstVisible = btn.dataset.comissao;
      });
      if (firstVisible) selectComissao(firstVisible);
    });

    periodSel?.addEventListener("change", () => {
      selectAll("[data-comissao-bienio]").forEach(el => {
        el.textContent = periodSel.value === "2023-2024" ? "Biênio 2023–2024" : "Biênio 2025–2026";
      });
    });
  }

  /* 8. Agenda Legislativa */
  function initAgenda() {
    const items = selectAll(".agenda-item");
    const layoutEl = document.getElementById("agenda-layout");
    if (!items.length && !layoutEl) return;

    const filterBtns = selectAll(".agenda-filter-btn");
    const countEl = document.getElementById("agenda-count");
    const emptyEl = document.getElementById("agenda-empty");
    const emptyTextEl = document.getElementById("agenda-empty-text");
    const backToMarchBtn = document.getElementById("btn-voltar-marco");
    const clearDayBtn = document.getElementById("btn-limpar-dia-agenda");
    const viewListBtn = document.getElementById("view-list-btn");
    const viewCalBtn = document.getElementById("view-cal-btn");
    const monthPrev = document.getElementById("month-prev-btn");
    const monthNext = document.getElementById("month-next-btn");
    const monthLabel = document.getElementById("current-month-label");
    const subtitleEl = document.getElementById("agenda-subtitle");
    const calTitleEl = document.getElementById("agenda-cal-title");
    const calGridEl = document.getElementById("agenda-cal-grid");
    const calLegendEl = document.getElementById("agenda-cal-legend");
    const eventsHeadingEl = document.getElementById("agenda-events-heading");
    const calColEl = document.getElementById("agenda-calendario-col");
    const eventsColEl = document.getElementById("agenda-eventos-col");

    const MONTHS = [
      {
        year: 2026,
        month: 3,
        label: "Março de 2026",
        shortTitle: "Março 2026",
        subtitle: "Sessões plenárias, audiências públicas e reuniões de comissão previstas para março de 2026.",
        note: "Exibindo programação legislativa de março de 2026.",
        highlights: [
          "Dia 18: 12ª Sessão Ordinária agendada.",
          "Dias 20 e 23: audiência pública (remarcada de 25/03) e comissão.",
        ],
        marked: {
          4: { cls: "bg-surface-container text-on-surface", title: "04/03: 10ª Sessão Ordinária" },
          11: { cls: "bg-surface-container text-on-surface", title: "11/03: 11ª Sessão Ordinária" },
          18: { cls: "bg-primary text-on-primary font-semibold", title: "18/03: 12ª Sessão Ordinária" },
          20: { cls: "bg-secondary-container text-on-secondary-container font-medium", title: "20/03: Audiência pública" },
          23: { cls: "bg-secondary-container text-on-secondary-container font-medium", title: "23/03: Reunião de comissão" },
        },
        struck: {
          25: "25/03: Remarcada para 20/03",
        },
      },
      {
        year: 2026,
        month: 4,
        label: "Abril de 2026",
        shortTitle: "Abril 2026",
        subtitle: "Programação legislativa de abril de 2026 (aguardando convocação e publicação das pautas).",
        note: "Nenhum compromisso publicado para abril de 2026 até o momento.",
        highlights: [
          "As sessões ordinárias, audiências e reuniões de abril serão exibidas aqui após publicação oficial.",
        ],
        marked: {},
        struck: {},
      },
    ];

    let activeMonthIdx = 0;
    let activeCat = "todos";
    let activeDate = null;
    let calDayBtns = selectAll("[data-cal-day]");

    function formatDateBR(d, m, y) {
      return `${String(d).padStart(2, "0")}/${String(m).padStart(2, "0")}/${y}`;
    }

    function apply() {
      const cur = MONTHS[activeMonthIdx];
      let monthTotal = 0;
      let visible = 0;

      items.forEach(it => {
        const itYear = Number(it.dataset.year || 2026);
        const itMonth = Number(it.dataset.month || 3);
        const inMonth = itYear === cur.year && itMonth === cur.month;
        if (inMonth) monthTotal += 1;
        const okCat = activeCat === "todos" || it.dataset.cat === activeCat;
        const okDay =
          !activeDate ||
          (activeDate.year === cur.year &&
            activeDate.month === cur.month &&
            Number(it.dataset.day) === activeDate.day);
        const ok = inMonth && okCat && okDay;
        it.hidden = !ok;
        if (ok) visible += 1;
      });

      if (countEl) {
        if (activeDate && activeDate.year === cur.year && activeDate.month === cur.month) {
          countEl.textContent = `${visible} evento(s) em ${formatDateBR(activeDate.day, cur.month, cur.year)}`;
        } else {
          countEl.textContent = `${visible} evento(s) em ${cur.label.toLowerCase()}`;
        }
      }

      if (emptyEl) {
        emptyEl.hidden = visible > 0;
        if (emptyTextEl) {
          if (monthTotal === 0) {
            emptyTextEl.textContent = `Não há eventos publicados para ${cur.label.toLowerCase()} até o momento.`;
          } else if (activeDate && (activeDate.day === 4 || activeDate.day === 11) && cur.month === 3) {
            emptyTextEl.textContent = `O compromisso de ${formatDateBR(activeDate.day, cur.month, cur.year)} já foi realizado. Consulte a lista de Sessões anteriores realizadas abaixo.`;
          } else {
            emptyTextEl.textContent = "Nenhum compromisso encontrado para o filtro selecionado.";
          }
        }
        if (backToMarchBtn) backToMarchBtn.hidden = !(monthTotal === 0 && activeMonthIdx !== 0);
      }

      if (clearDayBtn) {
        clearDayBtn.hidden = !(activeDate && activeDate.year === cur.year && activeDate.month === cur.month);
      }

      calDayBtns.forEach(b => {
        const selected =
          Boolean(activeDate) &&
          Number(b.dataset.calYear || cur.year) === activeDate.year &&
          Number(b.dataset.calMonth || cur.month) === activeDate.month &&
          Number(b.dataset.calDay) === activeDate.day;
        b.setAttribute("aria-pressed", selected ? "true" : "false");
        b.classList?.toggle("ring-2", selected);
        b.classList?.toggle("ring-primary", selected);
      });
    }

    function bindDayButton(btn) {
      btn.addEventListener("click", () => {
        const cur = MONTHS[activeMonthIdx];
        const y = Number(btn.dataset.calYear || cur.year);
        const m = Number(btn.dataset.calMonth || cur.month);
        const d = Number(btn.dataset.calDay);
        const isSame = activeDate && activeDate.year === y && activeDate.month === m && activeDate.day === d;
        activeDate = isSame ? null : { year: y, month: m, day: d };
        apply();
      });
    }

    function renderCalendar(cur) {
      if (calGridEl) {
        const firstWeekday = new Date(cur.year, cur.month - 1, 1).getDay();
        const totalDays = new Date(cur.year, cur.month, 0).getDate();
        const cells = [];

        for (let i = 0; i < firstWeekday; i += 1) {
          const blank = node("span", "", "h-9");
          blank.setAttribute("aria-hidden", "true");
          cells.push(blank);
        }

        for (let d = 1; d <= totalDays; d += 1) {
          const mark = cur.marked[d];
          if (mark) {
            const btn = node("button", String(d), `h-9 flex items-center justify-center rounded-sm ${mark.cls}`);
            btn.type = "button";
            btn.dataset.calYear = String(cur.year);
            btn.dataset.calMonth = String(cur.month);
            btn.dataset.calDay = String(d);
            btn.title = mark.title;
            btn.setAttribute("aria-pressed", "false");
            bindDayButton(btn);
            cells.push(btn);
          } else if (cur.struck[d]) {
            const struck = node("span", String(d), "h-9 flex items-center justify-center text-on-surface-variant line-through");
            struck.title = cur.struck[d];
            cells.push(struck);
          } else {
            cells.push(node("span", String(d), "h-9 flex items-center justify-center text-on-surface"));
          }
        }

        calGridEl.replaceChildren(...cells);
        calDayBtns = cells.filter(el => el.dataset?.calDay);
      }

      if (calLegendEl) {
        const noteP = node("p", cur.note);
        noteP.id = "agenda-cal-note";
        const extra = cur.highlights.map(text => node("p", text));
        calLegendEl.replaceChildren(noteP, ...extra);
      } else {
        const calNote = document.getElementById("agenda-cal-note");
        if (calNote) calNote.textContent = cur.note;
      }
    }

    function renderMonth() {
      const cur = MONTHS[activeMonthIdx];
      if (activeDate && (activeDate.year !== cur.year || activeDate.month !== cur.month)) {
        activeDate = null;
      }
      if (monthLabel) monthLabel.textContent = cur.label;
      if (subtitleEl) subtitleEl.textContent = cur.subtitle;
      if (calTitleEl) calTitleEl.textContent = `Calendário — ${cur.shortTitle}`;
      if (eventsHeadingEl) eventsHeadingEl.textContent = `Próximos eventos — ${cur.label}`;
      if (monthPrev) monthPrev.disabled = activeMonthIdx === 0;
      if (monthNext) monthNext.disabled = activeMonthIdx === MONTHS.length - 1;
      renderCalendar(cur);
      apply();
    }

    calDayBtns.forEach(bindDayButton);

    filterBtns.forEach(btn => {
      btn.addEventListener("click", () => {
        activeCat = btn.dataset.cat || "todos";
        setPillActive(filterBtns, btn);
        apply();
      });
    });

    clearDayBtn?.addEventListener("click", () => {
      activeDate = null;
      apply();
    });

    backToMarchBtn?.addEventListener("click", () => {
      activeMonthIdx = 0;
      activeDate = null;
      renderMonth();
    });

    function syncViewBtn(btn, active) {
      if (!btn) return;
      btn.setAttribute("aria-pressed", active ? "true" : "false");
      btn.classList?.toggle("bg-primary", active);
      btn.classList?.toggle("text-on-primary", active);
      btn.classList?.toggle("hover:bg-primary-container", active);
      btn.classList?.toggle("bg-transparent", !active);
      btn.classList?.toggle("text-on-surface-variant", !active);
      btn.classList?.toggle("hover:bg-surface-container", !active);
      btn.classList?.toggle("hover:text-on-surface", !active);
    }

    function setViewMode(mode) {
      const isCal = mode === "cal";
      syncViewBtn(viewListBtn, !isCal);
      syncViewBtn(viewCalBtn, isCal);
      if (layoutEl) layoutEl.dataset.view = isCal ? "cal" : "list";
      if (calColEl) {
        calColEl.classList?.toggle("order-1", isCal);
        calColEl.classList?.toggle("order-2", !isCal);
        calColEl.classList?.toggle("lg:order-1", true);
        calColEl.classList?.toggle("lg:col-span-8", isCal);
        calColEl.classList?.toggle("lg:col-span-4", !isCal);
      }
      if (eventsColEl) {
        eventsColEl.classList?.toggle("order-2", isCal);
        eventsColEl.classList?.toggle("order-1", !isCal);
        eventsColEl.classList?.toggle("lg:order-2", true);
        eventsColEl.classList?.toggle("lg:col-span-12", isCal);
        eventsColEl.classList?.toggle("lg:col-span-8", !isCal);
      }
    }

    viewListBtn?.addEventListener("click", () => setViewMode("list"));
    viewCalBtn?.addEventListener("click", () => setViewMode("cal"));

    function updateMonth(delta) {
      const nextIdx = Math.max(0, Math.min(MONTHS.length - 1, activeMonthIdx + delta));
      if (nextIdx === activeMonthIdx) return;
      activeMonthIdx = nextIdx;
      renderMonth();
    }
    monthPrev?.addEventListener("click", () => updateMonth(-1));
    monthNext?.addEventListener("click", () => updateMonth(1));

    setViewMode("list");
    renderMonth();
  }

  /* 9. Controles de transmissão / arquivo e acordeão da pauta */
  function initSessionPages() {
    selectAll("[data-accordion-toggle]").forEach(btn => {
      btn.addEventListener("click", () => {
        const targetId = btn.getAttribute("aria-controls");
        const panel = targetId ? document.getElementById(targetId) : null;
        if (!panel) return;
        const expanded = btn.getAttribute("aria-expanded") === "true";
        btn.setAttribute("aria-expanded", expanded ? "false" : "true");
        panel.hidden = expanded;
        const icon = btn.querySelector?.("[data-acc-icon]");
        if (icon) icon.textContent = expanded ? "expand_more" : "expand_less";
      });
    });

    const playBtn = document.getElementById("btn-play-pause");
    const statusBadge = document.getElementById("player-status-badge");
    if (playBtn && statusBadge) {
      let playing = false;
      playBtn.addEventListener("click", () => {
        playing = !playing;
        playBtn.setAttribute("aria-pressed", playing ? "true" : "false");
        const ic = document.getElementById("icon-play-pause");
        const lb = document.getElementById("label-play-pause");
        if (ic) ic.textContent = playing ? "pause" : "play_arrow";
        if (lb) lb.textContent = playing ? "Pausar" : "Reproduzir";
        statusBadge.textContent = playing ? "Reprodução simulada ativa · 10h15" : "Em pausa · 10h15";
      });
    }

    const volBtn = document.getElementById("btn-volume");
    volBtn?.addEventListener("click", () => {
      const muted = volBtn.getAttribute("aria-pressed") === "true";
      volBtn.setAttribute("aria-pressed", muted ? "false" : "true");
      const ic = document.getElementById("icon-volume");
      if (ic) ic.textContent = muted ? "volume_up" : "volume_off";
      notify(muted ? "Áudio ativado na simulação." : "Áudio silenciado na simulação.");
    });

    const capBtn = document.getElementById("btn-captions");
    capBtn?.addEventListener("click", () => {
      const on = capBtn.getAttribute("aria-pressed") !== "true";
      capBtn.setAttribute("aria-pressed", on ? "true" : "false");
      notify(on ? "Legendas simuladas ativadas." : "Legendas simuladas desativadas.");
    });

    const fsBtn = document.getElementById("btn-fullscreen");
    fsBtn?.addEventListener("click", () => {
      notify("Tela cheia indisponível no modo de simulação estática.");
    });

    const watchRecBtn = document.getElementById("btn-assistir-gravacao");
    const recStatus = document.getElementById("archive-player-status");
    const recFeedback = document.getElementById("archive-feedback");
    if (watchRecBtn) {
      let playing = false;
      watchRecBtn.addEventListener("click", () => {
        playing = !playing;
        watchRecBtn.setAttribute("aria-pressed", playing ? "true" : "false");
        const ic = document.getElementById("icon-assistir");
        const lb = document.getElementById("label-assistir");
        if (ic) ic.textContent = playing ? "pause" : "play_arrow";
        if (lb) lb.textContent = playing ? "Pausar gravação" : "Assistir à gravação";
        if (recStatus) recStatus.textContent = playing ? "Reprodução de arquivo simulada · 18/03/2026" : "Arquivo · 18/03/2026";
        if (recFeedback) recFeedback.hidden = !playing;
      });
    }

    const archCapBtn = document.getElementById("btn-legendas-arquivo");
    archCapBtn?.addEventListener("click", () => {
      const on = archCapBtn.getAttribute("aria-pressed") !== "true";
      archCapBtn.setAttribute("aria-pressed", on ? "true" : "false");
      notify(on ? "Legendas da gravação ativadas." : "Legendas da gravação desativadas.");
    });
  }

  /* 10. Detalhe de matéria e simulação de erro de PDF */
  function initMateriaDetail() {
    const simErrBtn = document.querySelector("[data-simulate-pdf-error]");
    const errBox = document.getElementById("pdf-error-box");
    const retryBtn = document.querySelector("[data-retry-pdf]");
    const okFeedback = document.getElementById("texto-pdf-feedback");

    simErrBtn?.addEventListener("click", () => {
      if (errBox) errBox.hidden = false;
      if (okFeedback) okFeedback.hidden = true;
    });

    retryBtn?.addEventListener("click", async () => {
      const pdfUrl = retryBtn.dataset.pdfUrl;
      if (typeof fetch === "function" && /^https?:/.test(location.protocol || "") && pdfUrl) {
        retryBtn.disabled = true;
        try {
          const res = await fetch(pdfUrl, { method: "HEAD" });
          if (!res.ok) throw new Error("PDF indisponível");
        } catch {
          notify("Não foi possível confirmar o arquivo PDF neste momento.");
          retryBtn.disabled = false;
          return;
        }
        retryBtn.disabled = false;
      }
      if (errBox) errBox.hidden = true;
      if (okFeedback) okFeedback.hidden = false;
      notify("Documento verificado com sucesso.");
    });
  }

  /* 11. Matérias e Legislação */
  function initMateriasAndLegislacao() {
    const moreBtn = document.getElementById("btn-mais-filtros");
    const moreBox = document.getElementById("mais-filtros-box");
    moreBtn?.addEventListener("click", () => {
      if (!moreBox) return;
      const open = moreBtn.getAttribute("aria-expanded") !== "true";
      moreBtn.setAttribute("aria-expanded", open ? "true" : "false");
      moreBox.hidden = !open;
    });

    const matForm = document.getElementById("materias-filtros-form");
    const matCards = selectAll("[data-materia-row]");
    const matCount = document.getElementById("materias-count");
    const matEmpty = document.getElementById("materias-empty");
    if (matForm && matCards.length) {
      const qEl = document.getElementById("filtro-ementa");
      const numEl = document.getElementById("filtro-numero");
      const anoEl = document.getElementById("filtro-ano-mat");
      const tipoEl = document.getElementById("filtro-tipo-mat");
      const autEl = document.getElementById("filtro-autoria");
      const sitEl = document.getElementById("filtro-situacao");
      const comEl = document.getElementById("filtro-comissao-mat");

      const applyMat = () => {
        const q = normalize(qEl?.value || "");
        const num = normalize(numEl?.value || "");
        const ano = anoEl?.value || "todos";
        const tipo = tipoEl?.value || "todos";
        const aut = autEl?.value || "todos";
        const sit = sitEl?.value || "todas";
        const com = comEl?.value || "todas";
        let vis = 0;
        matCards.forEach(card => {
          const text = normalize(card.textContent);
          const ok =
            (!q || text.includes(q)) &&
            (!num || normalize(card.dataset.num || "").includes(num)) &&
            (ano === "todos" || card.dataset.ano === ano) &&
            (tipo === "todos" || card.dataset.tipo === tipo) &&
            (aut === "todos" || card.dataset.autoria === aut) &&
            (sit === "todas" || card.dataset.situacao === sit) &&
            (com === "todas" || card.dataset.comissao === com);
          card.hidden = !ok;
          if (ok) vis += 1;
        });
        if (matCount) matCount.textContent = `${vis} matéria(s) legislativa(s) encontrada(s)`;
        if (matEmpty) matEmpty.hidden = vis > 0;
      };

      matForm.addEventListener("submit", e => { e.preventDefault(); applyMat(); });
      matForm.addEventListener("reset", () => setTimeout(applyMat, 0));
      [qEl, numEl, anoEl, tipoEl, autEl, sitEl, comEl].forEach(el => {
        el?.addEventListener("input", applyMat);
        el?.addEventListener("change", applyMat);
      });
    }

    const legForm = document.getElementById("legislacao-filtros-form");
    const legCards = selectAll(".norma-item");
    const legCount = document.getElementById("contagem-normas");
    const legEmpty = document.getElementById("estado-vazio-normas");
    const legReset = document.getElementById("btn-limpar-normas");
    if (legForm && legCards.length) {
      const subEl = document.getElementById("filtro-assunto");
      const tipoEl = document.getElementById("filtro-tipo-norma");
      const numEl = document.getElementById("filtro-num-norma");
      const anoEl = document.getElementById("filtro-ano-norma");

      const applyLeg = () => {
        const q = normalize(subEl?.value || "");
        const tipo = tipoEl?.value || "todos";
        const num = normalize(numEl?.value || "");
        const ano = anoEl?.value || "todos";
        let vis = 0;
        legCards.forEach(card => {
          const ok =
            (!q || normalize(card.textContent).includes(q)) &&
            (tipo === "todos" || card.dataset.tipo === tipo) &&
            (!num || normalize(card.dataset.num || "").includes(num)) &&
            (ano === "todos" || card.dataset.ano === ano);
          card.hidden = !ok;
          if (ok) vis += 1;
        });
        if (legCount) legCount.textContent = `Exibindo ${vis} norma(s) publicada(s)`;
        if (legEmpty) legEmpty.hidden = vis > 0;
      };

      legForm.addEventListener("submit", e => { e.preventDefault(); applyLeg(); });
      [subEl, tipoEl, numEl, anoEl].forEach(el => {
        el?.addEventListener("input", applyLeg);
        el?.addEventListener("change", applyLeg);
      });
      legReset?.addEventListener("click", () => {
        if (subEl) subEl.value = "";
        if (tipoEl) tipoEl.value = "todos";
        if (numEl) numEl.value = "";
        if (anoEl) anoEl.value = "todos";
        applyLeg();
      });
    }
  }

  /* 12. Notícias, Serviços, Atendimento, Transparência, Editais */
  function initCommunicationAndServices() {
    // Notícias
    const newsCards = selectAll(".news-card");
    if (newsCards.length) {
      const tabs = selectAll(".news-tab");
      const searchEl = document.getElementById("busca-noticias");
      const periodEl = document.getElementById("filtro-periodo");
      const clearBtn = document.getElementById("btn-limpar-noticias");
      const emptyEl = document.getElementById("estado-vazio-noticias");
      let activeCat = "todas";

      const applyNews = () => {
        const q = normalize(searchEl?.value || "");
        const per = periodEl?.value || "";
        let vis = 0;
        newsCards.forEach(c => {
          const ok =
            (activeCat === "todas" || c.dataset.cat === activeCat) &&
            (!per || c.dataset.periodo === per) &&
            (!q || normalize(c.textContent).includes(q));
          c.hidden = !ok;
          if (ok) vis += 1;
        });
        if (emptyEl) emptyEl.hidden = vis > 0;
      };

      tabs.forEach(t => {
        t.addEventListener("click", () => {
          activeCat = t.dataset.tab || "todas";
          setPillActive(tabs, t);
          applyNews();
        });
      });
      searchEl?.addEventListener("input", applyNews);
      periodEl?.addEventListener("change", applyNews);
      clearBtn?.addEventListener("click", () => {
        activeCat = "todas";
        if (searchEl) searchEl.value = "";
        if (periodEl) periodEl.value = "";
        if (tabs[0]) setPillActive(tabs, tabs[0]);
        applyNews();
      });
    }

    // Copiar link & Imprimir na leitura da notícia
    selectAll("[data-copy-link]").forEach(btn => {
      btn.addEventListener("click", () => {
        const href = window.location?.href || "";
        if (navigator?.clipboard?.writeText) {
          navigator.clipboard.writeText(href).catch(() => {});
        }
        notify("Link da notícia copiado para a área de transferência.");
      });
    });
    selectAll("[data-print-page]").forEach(btn => {
      btn.addEventListener("click", () => window.print?.());
    });

    // Serviços
    const servCards = selectAll(".servico-card");
    if (servCards.length) {
      const temaBtns = selectAll(".tema-btn");
      const searchEl = document.getElementById("input-busca-servico");
      const emptyEl = document.getElementById("servicos-empty");
      let tema = "todos";
      const applyServ = () => {
        const q = normalize(searchEl?.value || "");
        let vis = 0;
        servCards.forEach(c => {
          const ok = (tema === "todos" || c.dataset.temaCard === tema) && (!q || normalize(c.textContent).includes(q));
          c.hidden = !ok;
          if (ok) vis += 1;
        });
        if (emptyEl) emptyEl.hidden = vis > 0;
      };
      temaBtns.forEach(b => {
        b.addEventListener("click", () => {
          tema = b.dataset.tema || "todos";
          setPillActive(temaBtns, b);
          applyServ();
        });
      });
      searchEl?.addEventListener("input", applyServ);
    }

    // Atendimento (e-SIC vs Ouvidoria)
    const cardEsic = document.getElementById("card-esic");
    const cardOuv = document.getElementById("card-ouvidoria");
    const fichaEsic = document.getElementById("ficha-esic");
    const fichaOuv = document.getElementById("ficha-ouvidoria");
    if (cardEsic && cardOuv && fichaEsic && fichaOuv) {
      const badgeEsic = document.getElementById("badge-esic");
      const badgeOuv = document.getElementById("badge-ouvidoria");
      const selectChannel = ch => {
        const isEsic = ch !== "ouvidoria";
        cardEsic.setAttribute("aria-checked", isEsic ? "true" : "false");
        cardOuv.setAttribute("aria-checked", isEsic ? "false" : "true");
        cardEsic.classList?.toggle("border-2", isEsic);
        cardEsic.classList?.toggle("border-primary", isEsic);
        cardEsic.classList?.toggle("border", !isEsic);
        cardEsic.classList?.toggle("border-outline-variant", !isEsic);
        cardOuv.classList?.toggle("border-2", !isEsic);
        cardOuv.classList?.toggle("border-primary", !isEsic);
        cardOuv.classList?.toggle("border", isEsic);
        cardOuv.classList?.toggle("border-outline-variant", isEsic);
        if (badgeEsic) badgeEsic.hidden = !isEsic;
        if (badgeOuv) badgeOuv.hidden = isEsic;
        fichaEsic.hidden = !isEsic;
        fichaOuv.hidden = isEsic;
      };
      cardEsic.addEventListener("click", () => selectChannel("esic"));
      cardOuv.addEventListener("click", () => selectChannel("ouvidoria"));
      const urlCanal = new URLSearchParams(location.search || "").get("canal");
      if (urlCanal === "ouvidoria") selectChannel("ouvidoria");
    }

    // Transparência
    const transInput = document.getElementById("busca-assunto");
    const transCards = selectAll("[data-assunto]");
    const transEmpty = document.getElementById("estado-vazio-busca");
    const transClear = document.getElementById("btn-limpar-busca");
    if (transInput && transCards.length) {
      const applyTrans = () => {
        const q = normalize(transInput.value);
        let vis = 0;
        transCards.forEach(c => {
          const ok = !q || normalize(`${c.dataset.assunto || ""} ${c.textContent}`).includes(q);
          c.hidden = !ok;
          if (ok) vis += 1;
        });
        if (transEmpty) transEmpty.hidden = vis > 0;
      };
      transInput.addEventListener("input", applyTrans);
      transClear?.addEventListener("click", () => {
        transInput.value = "";
        applyTrans();
      });
    }

    // Editais
    const editais = selectAll(".edital-item");
    if (editais.length) {
      const anoEl = document.getElementById("filtro-ano");
      const tipoEl = document.getElementById("filtro-tipo");
      const sitEl = document.getElementById("filtro-situacao");
      const termEl = document.getElementById("filtro-termo");
      const clearBtn = document.getElementById("btn-limpar-filtros");
      const emptyEl = document.getElementById("estado-vazio");

      selectAll(".edital-toggle").forEach(btn => {
        btn.addEventListener("click", () => {
          const id = btn.getAttribute("aria-controls");
          const panel = id ? document.getElementById(id) : null;
          if (!panel) return;
          const open = btn.getAttribute("aria-expanded") !== "true";
          btn.setAttribute("aria-expanded", open ? "true" : "false");
          panel.hidden = !open;
          const lbl = btn.querySelector?.(".toggle-label");
          const ic = btn.querySelector?.(".toggle-icon");
          if (lbl) lbl.textContent = open ? "Recolher" : "Ver documentos";
          if (ic) ic.textContent = open ? "expand_less" : "expand_more";
        });
      });

      const applyEd = () => {
        const a = anoEl?.value || "";
        const t = tipoEl?.value || "";
        const s = sitEl?.value || "";
        const q = normalize(termEl?.value || "");
        let vis = 0;
        editais.forEach(it => {
          const ok =
            (!a || it.dataset.ano === a) &&
            (!t || it.dataset.tipo === t) &&
            (!s || it.dataset.situacao === s) &&
            (!q || normalize(it.textContent).includes(q));
          it.hidden = !ok;
          if (ok) vis += 1;
        });
        if (emptyEl) emptyEl.hidden = vis > 0;
      };

      [anoEl, tipoEl, sitEl, termEl].forEach(el => {
        el?.addEventListener("input", applyEd);
        el?.addEventListener("change", applyEd);
      });
      clearBtn?.addEventListener("click", () => {
        if (anoEl) anoEl.value = "";
        if (tipoEl) tipoEl.value = "";
        if (sitEl) sitEl.value = "";
        if (termEl) termEl.value = "";
        applyEd();
      });
    }
  }

  initAccessibilityControls();
  initNavigation();
  initPanelNavigation();
  initHomeSearch();
  initSearchPage();
  initHomeNewsCarousel();
  initVereadores();
  initPerfilParlamentar();
  initComissoes();
  initAgenda();
  initSessionPages();
  initMateriaDetail();
  initMateriasAndLegislacao();
  initCommunicationAndServices();
})();
