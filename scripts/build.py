"""Gerador estático do protótipo visual do Portal da Câmara Municipal de Assú/RN."""
from html import escape
import json
from pathlib import Path
import posixpath
import shutil

import data
import panel

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist"

PAGES = {}
PUBLIC_INDEX = []

TAILWIND_BLOCK = """<script>
  try {
    if (localStorage.getItem('camara-assu-contrast') === 'on') {
      document.documentElement.classList.add('high-contrast');
    } else if (localStorage.getItem('camara-assu-theme') === 'dark') {
      document.documentElement.classList.add('dark');
    }
    const f = localStorage.getItem('camara-assu-font');
    if (f === 'lg') document.documentElement.classList.add('font-lg');
    if (f === 'xl') document.documentElement.classList.add('font-xl');
  } catch (e) {}
</script>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<script id="tailwind-config">
globalThis.tailwind = globalThis.tailwind || {};
globalThis.tailwind.config = {
  darkMode: 'class',
  theme: {
    extend: {
      screens: {
        '3xl': '1920px',
        '4xl': '2560px',
      },
      colors: {
        'primary': 'rgb(var(--rgb-primary) / <alpha-value>)',
        'on-primary': 'rgb(var(--rgb-on-primary) / <alpha-value>)',
        'primary-container': 'rgb(var(--rgb-primary-container) / <alpha-value>)',
        'on-primary-container': 'rgb(var(--rgb-on-primary-container) / <alpha-value>)',
        'secondary': 'rgb(var(--rgb-secondary) / <alpha-value>)',
        'on-secondary': 'rgb(var(--rgb-on-secondary) / <alpha-value>)',
        'secondary-container': 'rgb(var(--rgb-secondary-container) / <alpha-value>)',
        'on-secondary-container': 'rgb(var(--rgb-on-secondary-container) / <alpha-value>)',
        'error': 'rgb(var(--rgb-error) / <alpha-value>)',
        'on-error': 'rgb(var(--rgb-on-error) / <alpha-value>)',
        'error-container': 'rgb(var(--rgb-error-container) / <alpha-value>)',
        'on-error-container': 'rgb(var(--rgb-on-error-container) / <alpha-value>)',
        'background': 'rgb(var(--rgb-surface) / <alpha-value>)',
        'on-background': 'rgb(var(--rgb-on-surface) / <alpha-value>)',
        'surface': 'rgb(var(--rgb-surface) / <alpha-value>)',
        'surface-bright': 'rgb(var(--rgb-surface-lowest) / <alpha-value>)',
        'surface-container-lowest': 'rgb(var(--rgb-surface-lowest) / <alpha-value>)',
        'surface-container-low': 'rgb(var(--rgb-surface-low) / <alpha-value>)',
        'surface-container': 'rgb(var(--rgb-surface-container) / <alpha-value>)',
        'surface-container-high': 'rgb(var(--rgb-surface-high) / <alpha-value>)',
        'surface-container-highest': 'rgb(var(--rgb-surface-highest) / <alpha-value>)',
        'surface-variant': 'rgb(var(--rgb-surface-container) / <alpha-value>)',
        'on-surface': 'rgb(var(--rgb-on-surface) / <alpha-value>)',
        'on-surface-variant': 'rgb(var(--rgb-on-surface-variant) / <alpha-value>)',
        'outline': 'rgb(var(--rgb-outline) / <alpha-value>)',
        'outline-variant': 'rgb(var(--rgb-outline-variant) / <alpha-value>)',
        'inverse-surface': 'rgb(var(--rgb-inverse-surface) / <alpha-value>)',
        'inverse-on-surface': 'rgb(var(--rgb-inverse-on-surface) / <alpha-value>)',
        'inverse-primary': 'rgb(var(--rgb-inverse-primary) / <alpha-value>)',
      },
      borderRadius: {
        'sm': '6px',
        'DEFAULT': '8px',
        'md': '8px',
        'lg': '12px',
        'xl': '16px',
        'full': '9999px',
      },
      fontFamily: {
        'sans': ['"Google Sans"', 'sans-serif'],
        'display': ['"Google Sans"', 'sans-serif'],
        'headline': ['"Google Sans"', 'sans-serif'],
        'title': ['"Google Sans"', 'sans-serif'],
        'body': ['"Google Sans"', 'sans-serif'],
        'label': ['"Google Sans"', 'sans-serif'],
        'mono': ['"Source Code Pro"', 'monospace'],
      },
      fontSize: {
        'display-lg': ['2.5rem', { lineHeight: '3rem', letterSpacing: '-0.03125rem', fontWeight: '700' }],
        'display-lg-mobile': ['1.75rem', { lineHeight: '2.25rem', letterSpacing: '-0.015625rem', fontWeight: '700' }],
        'headline-lg': ['1.75rem', { lineHeight: '2.25rem', letterSpacing: '-0.015625rem', fontWeight: '700' }],
        'headline-lg-mobile': ['1.375rem', { lineHeight: '1.75rem', letterSpacing: '0', fontWeight: '700' }],
        'headline-md': ['1.375rem', { lineHeight: '1.75rem', letterSpacing: '-0.009375rem', fontWeight: '600' }],
        'headline-sm': ['1.125rem', { lineHeight: '1.5rem', letterSpacing: '0', fontWeight: '600' }],
        'title-md': ['1rem', { lineHeight: '1.375rem', letterSpacing: '0', fontWeight: '600' }],
        'body-lg': ['1rem', { lineHeight: '1.5rem', letterSpacing: '0', fontWeight: '400' }],
        'body-md': ['0.875rem', { lineHeight: '1.375rem', letterSpacing: '0', fontWeight: '400' }],
        'body-sm': ['0.8125rem', { lineHeight: '1.125rem', letterSpacing: '0', fontWeight: '400' }],
        'label-lg': ['0.875rem', { lineHeight: '1.25rem', letterSpacing: '0.00625rem', fontWeight: '600' }],
        'label-md': ['0.75rem', { lineHeight: '1rem', letterSpacing: '0.0125rem', fontWeight: '600' }],
        'label-sm': ['0.6875rem', { lineHeight: '0.875rem', letterSpacing: '0.01875rem', fontWeight: '500' }],
        'mono-md': ['0.8125rem', { lineHeight: '1.125rem', letterSpacing: '0', fontWeight: '500' }],
      },
      transitionDuration: {
        'state-change': '120ms',
        'surface-enter': '240ms',
      },
    },
  },
};
</script>"""


def url(page="", suffix=""):
    if page.startswith("assets/"):
        return "@@BASE@@" + page
    return "@@BASE@@" + (page.rstrip("/") + "/" if page else "") + suffix


def ext_link(label, href, cls="", icon="open_in_new"):
    ic = f' <span class="material-symbols-outlined text-[16px]" aria-hidden="true">{icon}</span>' if icon else ""
    return f'<a href="{escape(href)}" target="_blank" rel="noopener noreferrer" class="{cls}"><span>{escape(label)}</span>{ic}</a>'


def register(path, title, body, description="", group="", parent="", scope="", date="", iso="", badge="", cta="Abrir página", keywords="", priority=10, layout="public"):
    if path in PAGES:
        raise ValueError(f"Duplicate route {path}")
    PAGES[path] = (title, body, parent, layout)
    if group and scope:
        PUBLIC_INDEX.append({
            "path": path,
            "title": title,
            "description": description,
            "group": group,
            "scope": scope,
            "date": date,
            "isoDate": iso,
            "badge": badge,
            "cta": cta,
            "keywords": keywords,
            "priority": priority,
        })


def breadcrumb(path, parent, current_label=None):
    if not path:
        return ""
    levels = []
    cur = parent
    while cur and cur in PAGES:
        lbl, _, pref, _ = PAGES[cur]
        levels.append(f'<a href="{url(cur)}" class="hover:text-primary hover:underline">{escape(lbl)}</a>')
        cur = pref
    sep = '<span aria-hidden="true">/</span>'
    home = f'<a href="{url()}" class="hover:text-primary hover:underline">Início</a>'
    label = current_label if current_label is not None else PAGES[path][0]
    parts = [home, *reversed(levels), f'<span class="text-on-surface font-medium" aria-current="page">{escape(label)}</span>']
    return f'<nav aria-label="Trilha de navegação" class="flex flex-wrap items-center gap-2 font-body text-body-sm text-on-surface-variant">{sep.join(parts)}</nav>'


def page_header_band(path, parent, title, subtitle="", badge_text="Protótipo · Dados de exemplo", action_html="", back_html="", subtitle_id=""):
    crumb = breadcrumb(path, parent, title)
    top_left = f'<div class="flex flex-wrap items-center gap-4">{back_html}<span class="text-outline-variant" aria-hidden="true">|</span>{crumb}</div>' if back_html else crumb
    sub_id_attr = f' id="{subtitle_id}"' if subtitle_id else ""
    sub_html = f'<p{sub_id_attr} class="font-body text-body-md text-on-surface-variant max-w-2xl">{escape(subtitle)}</p>' if subtitle else ""
    return f'''<section class="bg-surface py-8 border-b border-outline-variant">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-5">
    <div class="flex flex-wrap items-center justify-between gap-4">
      {top_left}
      <span class="px-2.5 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-mono text-mono-md text-on-surface-variant break-words max-w-full">{escape(badge_text)}</span>
    </div>
    <div class="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
      <div class="flex flex-col gap-2 min-w-0">
        <h1 class="font-display text-display-lg-mobile sm:text-display-lg text-on-surface break-words">{escape(title)}</h1>
        {sub_html}
      </div>
      {action_html}
    </div>
  </div>
</section>'''


def public_header(current=""):
    camara_active = current in ("a-camara", "mesa-diretora", "comissoes")
    ativ_active = current in ("agenda", "sessoes", "sessoes/12-2026", "sessoes/12-2026/ao-vivo", "sessoes/12-2026/arquivo", "materias", "materias/pl-012-2026", "materias/req-044-2026", "materias/pl-009-2026", "legislacao")

    def link_cls(active):
        if active:
            return "min-h-[44px] inline-flex items-center font-label text-label-lg text-primary border-b-2 border-primary px-1 whitespace-nowrap"
        return "min-h-[44px] inline-flex items-center font-label text-label-lg text-on-surface hover:text-primary px-1 whitespace-nowrap"

    return f'''<div class="demo-banner" role="region" aria-label="Barra de acessibilidade e aviso do protótipo">
  <div class="demo-banner-inner">
    <div class="flex flex-wrap items-center gap-2">
      <span class="font-mono font-semibold">Protótipo · Dados de exemplo</span>
      <span class="hidden sm:inline opacity-80">· Imagens e links oficiais de <a href="{data.LINKS['oficial']}" target="_blank" rel="noopener noreferrer" class="underline">acu.rn.leg.br</a></span>
      <span data-contrast-status hidden class="px-2 py-0.5 rounded-sm bg-primary text-on-primary font-label text-label-sm">Alto contraste ativo</span>
    </div>
    <div class="demo-banner-links">
      <a href="{url('acessibilidade')}">Acessibilidade</a>
      <button type="button" data-contrast-toggle aria-pressed="false"><span data-contrast-label>Alto contraste</span></button>
      <span class="hidden md:inline-flex items-center gap-1" role="group" aria-label="Tamanho do texto">
        <button type="button" data-font-size="md" aria-pressed="true" title="Tamanho padrão">A</button>
        <button type="button" data-font-size="lg" aria-pressed="false" title="Texto grande">A+</button>
        <button type="button" data-font-size="xl" aria-pressed="false" title="Texto ampliado">A++</button>
      </span>
      <button type="button" data-theme-toggle aria-pressed="false" aria-label="Alternar para modo escuro" class="inline-flex items-center gap-1">
        <span class="material-symbols-outlined text-[15px]" data-theme-icon aria-hidden="true">dark_mode</span>
        <span data-theme-label>Modo escuro</span>
      </button>
      <a href="{url('mapa-do-prototipo')}">Mapa do site</a>
      <a href="{url('painel/acesso')}">Painel da equipe</a>
    </div>
  </div>
</div>

<header class="bg-surface-container-lowest border-b border-outline-variant sticky top-0 z-30">
  <div data-header-row class="portal-header-row portal-container px-3 sm:px-6 lg:px-8 py-3 flex items-center justify-between gap-2 sm:gap-4">
    <a href="{url()}" data-header-brand class="flex items-center gap-2.5 sm:gap-3 min-w-0 shrink lg:shrink-0 rounded-md">
      <img src="@@BASE@@assets/img/brasao-assu.png" alt="Brasão Oficial de Assú/RN" class="w-9 h-9 sm:w-11 sm:h-11 object-contain shrink-0">
      <div class="flex flex-col min-w-0">
        <span class="font-headline text-title-md sm:text-headline-sm text-on-surface leading-tight break-words">{escape(data.BRAND_TITLE)}</span>
        <span class="font-body text-body-sm text-on-surface-variant leading-tight break-words">{escape(data.BRAND_SUB)}</span>
      </div>
    </a>

    <nav aria-label="Menu principal" class="portal-desktop-nav hidden lg:flex items-center gap-3 xl:gap-5 shrink-0">
      <div class="relative" data-dropdown-wrapper>
        <button type="button" id="btn-nav-camara" data-dropdown-btn aria-expanded="false" aria-controls="menu-nav-camara" aria-haspopup="true" class="{link_cls(camara_active)} gap-1">
          <span>A Câmara</span>
          <span class="material-symbols-outlined text-[18px]" aria-hidden="true">expand_more</span>
        </button>
        <div id="menu-nav-camara" role="menu" aria-labelledby="btn-nav-camara" hidden class="nav-dropdown-panel absolute left-0 top-full mt-2 w-72 bg-surface-container-lowest border border-outline-variant rounded-md p-2 z-40 shadow-xl">
          <a href="{url('a-camara')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Conheça a Câmara</a>
          <a href="{url('mesa-diretora')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Mesa Diretora (2025–2026)</a>
          <a href="{url('comissoes')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Comissões Permanentes</a>
          <a href="{data.LINKS['oficial']}" target="_blank" rel="noopener noreferrer" role="menuitem" class="flex items-center justify-between px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-body text-body-md text-primary">
            <span>Portal oficial acu.rn.leg.br</span>
            <span class="material-symbols-outlined text-[16px]" aria-hidden="true">open_in_new</span>
          </a>
        </div>
      </div>

      <a href="{url('vereadores')}" {"aria-current=\"page\" " if current == "vereadores" or current.startswith("vereadores/") else ""}class="{link_cls(current == 'vereadores' or current.startswith('vereadores/'))}">Vereadores</a>

      <div class="relative" data-dropdown-wrapper>
        <button type="button" id="btn-nav-atividade" data-dropdown-btn aria-expanded="false" aria-controls="menu-nav-atividade" aria-haspopup="true" class="{link_cls(ativ_active)} gap-1">
          <span>Atividade legislativa</span>
          <span class="material-symbols-outlined text-[18px]" aria-hidden="true">expand_more</span>
        </button>
        <div id="menu-nav-atividade" role="menu" aria-labelledby="btn-nav-atividade" hidden class="nav-dropdown-panel absolute left-0 top-full mt-2 w-72 bg-surface-container-lowest border border-outline-variant rounded-md p-2 z-40 shadow-xl">
          <a href="{url('agenda')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Agenda legislativa</a>
          <a href="{url('sessoes/12-2026')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Pauta da 12ª Sessão Ordinária</a>
          <a href="{url('sessoes')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Sessões e gravações</a>
          <a href="{url('materias')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Matérias legislativas</a>
          <a href="{url('legislacao')}" role="menuitem" class="block px-3 py-2.5 rounded-sm hover:bg-surface-container-low font-label text-label-lg text-on-surface">Legislação municipal</a>
        </div>
      </div>

      <a href="{url('noticias')}" {"aria-current=\"page\" " if current == "noticias" or current.startswith("noticias/") else ""}class="{link_cls(current == 'noticias' or current.startswith('noticias/'))}">Notícias</a>
      <a href="{url('servicos')}" {"aria-current=\"page\" " if current in ("servicos", "atendimento") else ""}class="{link_cls(current in ('servicos', 'atendimento'))}">Serviços</a>
      <a href="{url('transparencia')}" {"aria-current=\"page\" " if current in ("transparencia", "editais") else ""}class="{link_cls(current in ('transparencia', 'editais'))}">Transparência</a>
    </nav>

    <div class="portal-mobile-trigger flex lg:hidden items-center gap-2 shrink-0">
      <button type="button" id="btn-mobile-menu" aria-expanded="false" aria-controls="mobile-nav-drawer" aria-label="Abrir menu" class="min-h-[44px] inline-flex items-center gap-1.5 px-2.5 sm:px-3 py-2 rounded-md bg-surface-container-lowest border border-outline-variant text-on-surface font-label text-label-md shrink-0 whitespace-nowrap">
        <span class="material-symbols-outlined text-[20px]" aria-hidden="true">menu</span>
        <span>Menu</span>
      </button>
    </div>
  </div>

  <!-- Drawer móvel (320px à direita) -->
  <div id="mobile-nav-backdrop" hidden class="fixed inset-0 z-40 bg-inverse-surface/50"></div>
  <nav id="mobile-nav-drawer" aria-label="Menu móvel" hidden class="fixed top-0 right-0 z-50 w-[320px] max-w-full h-screen bg-surface-container-lowest border-l border-outline-variant px-4 py-5 flex flex-col gap-3 overflow-y-auto shadow-xl">
    <div class="flex items-center justify-between pb-3 border-b border-outline-variant">
      <span class="font-headline text-headline-sm text-on-surface">Menu</span>
      <button type="button" id="btn-close-mobile-menu" class="min-h-[44px] inline-flex items-center gap-1 px-3 py-1.5 rounded-sm border border-outline-variant bg-surface-container-low text-on-surface font-label text-label-md">
        <span>Fechar</span>
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">close</span>
      </button>
    </div>

    <div class="border border-outline-variant rounded-md bg-surface-container-low">
      <button type="button" data-drawer-toggle aria-expanded="false" aria-controls="m-grupo-camara" class="w-full min-h-[44px] flex items-center justify-between px-3.5 py-2.5 font-label text-label-lg text-on-surface">
        <span>A Câmara</span>
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">expand_more</span>
      </button>
      <div id="m-grupo-camara" hidden class="border-t border-outline-variant p-2 flex flex-col gap-1">
        <a href="{url('a-camara')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Conheça a Câmara</a>
        <a href="{url('mesa-diretora')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Mesa Diretora</a>
        <a href="{url('comissoes')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Comissões</a>
        <a href="{data.LINKS['oficial']}" target="_blank" rel="noopener noreferrer" class="min-h-[44px] flex items-center justify-between px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-primary">
          <span>Portal oficial acu.rn.leg.br</span>
          <span class="material-symbols-outlined text-[16px]" aria-hidden="true">open_in_new</span>
        </a>
      </div>
    </div>

    <a href="{url('vereadores')}" class="min-h-[44px] flex items-center justify-between px-3.5 py-2 rounded-md border border-outline-variant bg-surface-container-lowest font-label text-label-lg text-on-surface">
      <span>Vereadores</span>
      <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
    </a>

    <div class="border border-outline-variant rounded-md bg-surface-container-low">
      <button type="button" data-drawer-toggle aria-expanded="true" aria-controls="m-grupo-atividade" class="w-full min-h-[44px] flex items-center justify-between px-3.5 py-2.5 font-label text-label-lg text-on-surface">
        <span>Atividade legislativa</span>
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">expand_less</span>
      </button>
      <div id="m-grupo-atividade" class="border-t border-outline-variant p-2 flex flex-col gap-1">
        <a href="{url('agenda')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Agenda legislativa</a>
        <a href="{url('sessoes/12-2026')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Pautas e sessões</a>
        <a href="{url('materias')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Matérias legislativas</a>
        <a href="{url('legislacao')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Legislação</a>
        <a href="{url('sessoes')}" class="min-h-[44px] flex items-center px-3 rounded-sm hover:bg-surface-container-lowest text-body-md text-on-surface">Vídeos das sessões</a>
      </div>
    </div>

    <div class="flex flex-col gap-1">
      <a href="{url('noticias')}" class="min-h-[44px] flex items-center px-3.5 rounded-sm font-label text-label-lg text-on-surface hover:bg-surface-container-low">Notícias</a>
      <a href="{url('servicos')}" class="min-h-[44px] flex items-center px-3.5 rounded-sm font-label text-label-lg text-on-surface hover:bg-surface-container-low">Serviços</a>
      <a href="{url('transparencia')}" class="min-h-[44px] flex items-center px-3.5 rounded-sm font-label text-label-lg text-on-surface hover:bg-surface-container-low">Transparência</a>
      <a href="{url('editais')}" class="min-h-[44px] flex items-center px-3.5 rounded-sm font-label text-label-lg text-on-surface hover:bg-surface-container-low">Editais e publicações</a>
    </div>

    <div class="pt-3 border-t border-outline-variant flex flex-col gap-2">
      <a href="{url('atendimento', '?canal=ouvidoria')}" class="min-h-[44px] flex items-center px-3.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface">Ouvidoria</a>
      <a href="{url('atendimento')}" class="min-h-[44px] flex items-center px-3.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface">e-SIC (Acesso à informação)</a>
      <a href="{url('acessibilidade')}" class="min-h-[44px] flex items-center px-3.5 rounded-sm font-label text-label-md text-on-surface hover:bg-surface-container-low">Acessibilidade</a>
      <button type="button" data-contrast-toggle aria-pressed="false" class="min-h-[44px] flex items-center justify-between px-3.5 rounded-sm bg-primary text-on-primary font-label text-label-md">
        <span data-contrast-label>Alto contraste</span>
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">contrast</span>
      </button>
    </div>
  </nav>
</header>'''


def public_footer():
    return f'''<footer id="rodape-acessibilidade" class="portal-footer">
  <div class="portal-container px-4 sm:px-6 lg:px-8 py-12 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8">
    <div>
      <div class="flex items-center gap-3 mb-3">
        <div class="w-10 h-10 rounded-md bg-white p-1 flex items-center justify-center shrink-0">
          <img src="@@BASE@@assets/img/brasao-assu.png" alt="Brasão Oficial de Assú/RN" class="w-full h-full object-contain">
        </div>
        <div class="flex flex-col">
          <span class="font-headline text-headline-sm text-white leading-tight">{escape(data.BRAND_TITLE)}</span>
          <span class="font-body text-body-sm portal-footer-muted">{escape(data.BRAND_SUB)}</span>
        </div>
      </div>
      <p class="font-body text-body-sm portal-footer-muted">
        {escape(data.SEDE_NAME)} · Portal institucional do Poder Legislativo Municipal de Assú/RN.
      </p>
    </div>

    <div>
      <h2 class="font-title text-title-md text-white mb-3">Atendimento</h2>
      <p class="font-body text-body-sm portal-footer-muted mb-2">
        {escape(data.ADDRESS)}
      </p>
      <p class="font-mono text-mono-md portal-footer-muted mb-1 break-words">
        Telefone: {escape(data.PHONE)} · Fax: {escape(data.FAX)}
      </p>
      <p class="font-body text-body-sm portal-footer-muted break-words">
        E-mail: {escape(data.EMAIL)} · {escape(data.HOURS)}
      </p>
    </div>

    <div>
      <h2 class="font-title text-title-md text-white mb-3">Participação e Informação</h2>
      <ul class="flex flex-col gap-2 font-body text-body-sm portal-footer-muted">
        <li><a href="{url('atendimento', '?canal=ouvidoria')}" class="hover:text-white hover:underline">Ouvidoria da Câmara</a></li>
        <li><a href="{url('atendimento')}" class="hover:text-white hover:underline">e-SIC (Acesso à Informação)</a></li>
        <li><a href="{url('servicos')}" class="hover:text-white hover:underline">Serviços ao cidadão</a></li>
        <li><a href="{url('transparencia')}" class="hover:text-white hover:underline">Transparência</a></li>
        <li>{ext_link("Portal da Transparência (AgiliCloud)", data.LINKS["transparencia"], "inline-flex items-center gap-1 hover:text-white hover:underline")}</li>
      </ul>
    </div>

    <div>
      <h2 class="font-title text-title-md text-white mb-3">Navegação e Fontes Oficiais</h2>
      <ul class="flex flex-col gap-2 font-body text-body-sm portal-footer-muted">
        <li><a href="{url('mapa-do-prototipo')}" class="hover:text-white hover:underline">Mapa do site</a></li>
        <li><a href="{url('acessibilidade')}" class="hover:text-white hover:underline">Acessibilidade</a></li>
        <li>{ext_link("Site oficial acu.rn.leg.br", data.LINKS["oficial"], "inline-flex items-center gap-1 hover:text-white hover:underline")}</li>
        <li>{ext_link("Instagram @camaradoassu", data.LINKS["instagram"], "inline-flex items-center gap-1 hover:text-white hover:underline")}</li>
        <li>{ext_link("Portal da Prefeitura (protótipo)", data.LINKS["prefeitura_proto"], "inline-flex items-center gap-1 hover:text-white hover:underline")}</li>
        <li><a href="{url('painel')}" class="hover:text-white hover:underline">Painel da Câmara (protótipo)</a></li>
      </ul>
    </div>
  </div>

  <div class="portal-footer-divider">
    <div class="portal-container px-4 sm:px-6 lg:px-8 py-4 flex flex-wrap items-center justify-between gap-4 font-body text-body-sm portal-footer-muted">
      <span>© 2026 Câmara Municipal de Assú/RN · Poder Legislativo.</span>
      <span class="font-mono text-mono-md">Protótipo · Dados de exemplo</span>
    </div>
  </div>
</footer>'''


def build_home():
    # Slide 1 and Slide 2 cards (3 cards each)
    def news_card(n):
        target = n.get("target_route") or f"noticias/{n['slug']}"
        return f'''<article class="portal-card flex flex-col bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden h-full">
  <img src="@@BASE@@{n['imagem']}" alt="{escape(n['alt'])}" class="w-full h-48 object-cover border-b border-outline-variant">
  <div class="p-6 flex-1 flex flex-col justify-between gap-4">
    <div>
      <div class="flex items-center justify-between gap-2 mb-2">
        <span class="font-label text-label-md text-on-surface-variant">{escape(n['categoria'])}</span>
        <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">{escape(n['data'])}</span>
      </div>
      <h3 class="font-title text-title-md text-on-surface mb-2">{escape(n['titulo'])}</h3>
      <p class="font-body text-body-md text-on-surface-variant">{escape(n['resumo'])}</p>
    </div>
    <a href="{url(target)}" class="min-h-[44px] inline-flex items-center gap-1 font-label text-label-lg text-primary hover:underline rounded-sm self-start">
      <span>Ler notícia</span>
      <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
    </a>
  </div>
</article>'''

    slide1 = "\n".join(news_card(n) for n in data.NOTICIAS[:3])
    slide2 = "\n".join(news_card(n) for n in data.NOTICIAS[3:6])

    shortcuts = [
        ("Matérias legislativas", "Projetos, requerimentos e indicações", "materias", "gavel"),
        ("Vereadores", "Legislatura 2025–2028 e atuação", "vereadores", "groups"),
        ("Transparência", "Contas, diárias, licitações e editais", "transparencia", "policy"),
        ("Serviços ao cidadão", "e-SIC, Ouvidoria e visitas", "servicos", "support_agent"),
    ]
    shortcuts_html = "\n".join(
        f'''<a href="{url(route)}" class="portal-card min-h-[44px] flex items-start gap-3 p-4 rounded-md bg-surface-container-lowest border border-outline-variant hover:border-outline">
  <span class="material-symbols-outlined text-[22px] text-primary mt-0.5 shrink-0" aria-hidden="true">{icon}</span>
  <div>
    <span class="font-title text-title-md text-on-surface block">{escape(title)}</span>
    <span class="font-body text-body-sm text-on-surface-variant">{escape(desc)}</span>
  </div>
</a>'''
        for title, desc, route, icon in shortcuts
    )

    materias_cards = "\n".join(
        f'''<article class="portal-card bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col justify-between gap-3">
  <div class="flex items-center justify-between gap-2">
    <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">{escape(m['id'])}</span>
    <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">{escape(m['situacao_label'])}</span>
  </div>
  <div>
    <h3 class="font-title text-title-md text-on-surface">{escape(m['id'])} · {escape(m['titulo'])}</h3>
    <p class="font-body text-body-sm text-on-surface-variant mt-1">{escape(m['ementa'])}</p>
  </div>
  <div class="pt-3 border-t border-outline-variant flex items-center justify-between">
    <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">{escape(m['data_atualizacao'])}</span>
    <a href="{url(m['route'])}" class="min-h-[44px] inline-flex items-center gap-1 font-label text-label-lg text-primary hover:underline rounded-sm">
      <span>Ver matéria</span>
      <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
    </a>
  </div>
</article>'''
        for m in data.MATERIAS_DEMO[:3]
    )

    body = f'''<!-- 1. PRIMEIRA DOBRA: BUSCA + PRÓXIMA SESSÃO + 4 ATALHOS -->
<section id="inicio" class="bg-surface py-12 sm:py-14 border-b border-outline-variant">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-9">
    <div class="flex flex-col items-center text-center gap-5">
      <h1 class="font-display text-display-lg-mobile sm:text-display-lg text-on-surface text-balance">
        O que você procura na Câmara?
      </h1>

      <div role="tablist" aria-label="Filtros de busca" class="hidden sm:flex flex-wrap items-center justify-center gap-2">
        <button type="button" role="tab" aria-selected="true" data-scope="todos" class="camara-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-primary text-on-primary font-label text-label-md">Todos</button>
        <button type="button" role="tab" aria-selected="false" data-scope="materias" class="camara-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Matérias</button>
        <button type="button" role="tab" aria-selected="false" data-scope="legislacao" class="camara-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Legislação</button>
        <button type="button" role="tab" aria-selected="false" data-scope="sessoes" class="camara-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Sessões</button>
        <button type="button" role="tab" aria-selected="false" data-scope="vereadores" class="camara-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Vereadores</button>
        <button type="button" role="tab" aria-selected="false" data-scope="noticias" class="camara-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Notícias</button>
      </div>

      <form role="search" data-home-search action="{url('busca')}" method="get" class="w-full max-w-[768px] mx-auto flex flex-col gap-3">
        <input type="hidden" name="escopo" value="todos">
        <div class="sm:hidden flex items-center justify-between gap-2 bg-surface-container-lowest border border-outline-variant rounded-md px-3 py-1">
          <label for="mobile-scope-select" class="font-label text-label-md text-on-surface-variant">Buscar em</label>
          <select id="mobile-scope-select" data-mobile-scope class="min-h-[44px] border-0 bg-transparent font-label text-label-md text-on-surface focus:ring-0">
            <option value="todos" selected>Todos</option>
            <option value="materias">Matérias</option>
            <option value="legislacao">Legislação</option>
            <option value="sessoes">Sessões</option>
            <option value="vereadores">Vereadores</option>
            <option value="noticias">Notícias</option>
          </select>
        </div>
        <div class="flex flex-col sm:flex-row sm:items-center gap-2 bg-surface-container-lowest border border-outline-variant rounded-md p-2 sm:px-4 sm:py-1.5 focus-within:border-primary">
          <div class="flex items-center flex-1 min-w-0 px-1.5 sm:px-0">
            <span class="material-symbols-outlined text-[22px] text-on-surface-variant mr-2 sm:mr-3 shrink-0" aria-hidden="true">search</span>
            <input type="search" name="q" aria-label="Buscar na Câmara Municipal de Assú" aria-describedby="home-search-hint" placeholder="Ex.: projeto de lei" class="w-full min-w-0 flex-1 min-h-[44px] border-0 bg-transparent text-body-lg text-on-surface placeholder:text-on-surface-variant focus:ring-0 py-1.5 px-0">
          </div>
          <button type="submit" class="w-full sm:w-auto min-h-[44px] px-4 sm:px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg shrink-0">Buscar</button>
        </div>
        <p id="home-search-hint" class="font-body text-body-sm text-on-surface-variant text-left sm:text-center">Pesquise por projeto de lei, assunto, sessão ou nome de vereador.</p>
      </form>
    </div>

    <!-- Faixa estática: Próxima sessão -->
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 sm:p-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="flex flex-col sm:flex-row sm:items-center gap-5">
          <div class="w-20 h-20 rounded-md bg-surface-container-low border border-outline-variant flex flex-col items-center justify-center shrink-0">
            <span class="font-headline text-headline-lg text-on-surface font-mono tabular-nums leading-none">18</span>
            <span class="font-label text-label-md text-on-surface-variant uppercase mt-1">Mar</span>
          </div>
          <div class="flex flex-col gap-1.5">
            <div class="flex flex-wrap items-center gap-2">
              <span class="font-label text-label-md text-on-surface-variant uppercase tracking-wide">Próxima sessão</span>
              <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Agendada</span>
            </div>
            <h2 class="font-headline text-headline-md text-on-surface">12ª Sessão Ordinária</h2>
            <div class="flex flex-wrap items-center gap-x-5 gap-y-1 font-body text-body-md text-on-surface-variant">
              <span class="inline-flex items-center gap-1.5 font-mono text-mono-md tabular-nums">
                <span class="material-symbols-outlined text-[18px]" aria-hidden="true">schedule</span>
                <span>18/03/2026 às 10h00</span>
              </span>
              <span class="inline-flex items-center gap-1.5">
                <span class="material-symbols-outlined text-[18px]" aria-hidden="true">location_on</span>
                <span>{escape(data.PLENARIO_NAME)}</span>
              </span>
            </div>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-3 sm:gap-4">
          <a href="{url('sessoes/12-2026')}" class="min-h-[44px] w-full sm:w-auto inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg whitespace-nowrap">
            <span class="material-symbols-outlined text-[18px]" aria-hidden="true">list_alt</span>
            <span>Ver pauta</span>
          </a>
          <a href="{url('agenda')}" class="min-h-[44px] inline-flex items-center gap-1 px-2 font-label text-label-lg text-primary hover:underline rounded-sm whitespace-nowrap">
            <span>Ver agenda</span>
            <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
          </a>
        </div>
      </div>
    </div>

    <!-- Linha de 4 atalhos -->
    <div id="atalhos-rapidos" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {shortcuts_html}
    </div>
  </div>
</section>

<!-- 2. NOTÍCIAS DA CÂMARA (3 CARTÕES DE IGUAL LARGURA + CARROSSEL MANUAL) -->
<section id="noticias-camara" class="bg-surface-container-low py-14 border-b border-outline-variant">
  <div class="portal-container px-4 sm:px-6 lg:px-8">
    <div class="flex flex-wrap items-end justify-between gap-4 mb-8">
      <div>
        <h2 class="font-headline text-headline-lg text-on-surface">Notícias da Câmara</h2>
        <p class="font-body text-body-lg text-on-surface-variant mt-1">Acompanhe as pautas em plenário, reuniões de comissão e avisos oficiais.</p>
      </div>
      <div class="flex flex-wrap items-center gap-2 sm:gap-3">
        <button type="button" id="news-prev-btn" aria-label="Notícias anteriores" class="min-h-[44px] min-w-[44px] inline-flex items-center justify-center rounded-sm bg-surface-container-lowest border border-outline-variant text-on-surface hover:bg-surface-container">
          <span class="material-symbols-outlined text-[20px]" aria-hidden="true">chevron_left</span>
        </button>
        <span id="news-page-indicator" class="font-mono text-mono-md text-on-surface-variant tabular-nums px-1">1 / 2</span>
        <button type="button" id="news-next-btn" aria-label="Próximas notícias" class="min-h-[44px] min-w-[44px] inline-flex items-center justify-center rounded-sm bg-surface-container-lowest border border-outline-variant text-on-surface hover:bg-surface-container">
          <span class="material-symbols-outlined text-[20px]" aria-hidden="true">chevron_right</span>
        </button>
        <a href="{url('noticias')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 font-label text-label-lg text-primary hover:underline rounded-sm whitespace-nowrap">
          <span>Todas as notícias</span>
          <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
        </a>
      </div>
    </div>

    <div data-news-slide="1" class="grid grid-cols-1 md:grid-cols-3 gap-6">{slide1}</div>
    <div data-news-slide="2" hidden class="grid grid-cols-1 md:grid-cols-3 gap-6">{slide2}</div>
  </div>
</section>

<!-- 3. DUAS COLUNAS EQUILIBRADAS: MATÉRIAS RECENTES E AGENDA LEGISLATIVA -->
<section id="materias-agenda" class="bg-surface py-14 border-b border-outline-variant">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
    <div id="materias-recentes" class="lg:col-span-6 flex flex-col gap-5">
      <div class="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h2 class="font-headline text-headline-lg text-on-surface">Matérias recentes</h2>
          <p class="font-body text-body-md text-on-surface-variant mt-1">Proposições em pauta e tramitação legislativa.</p>
        </div>
        <a href="{url('materias')}" class="min-h-[44px] inline-flex items-center font-label text-label-lg text-primary hover:underline rounded-sm">Ver todas</a>
      </div>
      <div class="flex flex-col gap-4">{materias_cards}</div>
    </div>

    <div id="agenda-legislativa" class="lg:col-span-6 flex flex-col gap-5">
      <div class="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h2 class="font-headline text-headline-lg text-on-surface">Agenda legislativa</h2>
          <p class="font-body text-body-md text-on-surface-variant mt-1">Sessões plenárias, audiências públicas e reuniões de comissão.</p>
        </div>
        <a href="{url('agenda')}" class="min-h-[44px] inline-flex items-center font-label text-label-lg text-primary hover:underline rounded-sm">Ver agenda</a>
      </div>
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md divide-y divide-outline-variant">
        <article class="p-5 flex items-start gap-4">
          <div class="w-14 h-14 rounded-md bg-surface-container-low border border-outline-variant flex flex-col items-center justify-center shrink-0">
            <span class="font-headline text-headline-sm text-on-surface font-mono tabular-nums leading-none">18</span>
            <span class="font-label text-label-md text-on-surface-variant uppercase">Mar</span>
          </div>
          <div class="flex-1 min-w-0">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <span class="font-label text-label-md text-on-surface-variant">Sessão Ordinária</span>
              <span class="px-2 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-sm">Agendada</span>
            </div>
            <h3 class="font-title text-title-md text-on-surface mt-1"><a href="{url('sessoes/12-2026')}" class="hover:text-primary hover:underline">12ª Sessão Ordinária</a></h3>
            <p class="font-body text-body-sm text-on-surface-variant mt-1 tabular-nums">18/03/2026 às 10h00 · {escape(data.PLENARIO_NAME)}</p>
          </div>
        </article>
        <article class="p-5 flex items-start gap-4">
          <div class="w-14 h-14 rounded-md bg-surface-container-low border border-outline-variant flex flex-col items-center justify-center shrink-0">
            <span class="font-headline text-headline-sm text-on-surface font-mono tabular-nums leading-none">20</span>
            <span class="font-label text-label-md text-on-surface-variant uppercase">Mar</span>
          </div>
          <div class="flex-1 min-w-0">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <span class="font-label text-label-md text-on-surface-variant">Audiência Pública</span>
              <span class="px-2 py-0.5 rounded-sm bg-surface-container text-on-surface-variant font-label text-label-sm">Remarcada</span>
            </div>
            <h3 class="font-title text-title-md text-on-surface mt-1">Audiência Pública — Mobilidade e Acessibilidade Urbana</h3>
            <p class="font-body text-body-sm text-on-surface-variant mt-1 tabular-nums">20/03/2026 às 15h00 · {escape(data.PLENARIO_NAME)}</p>
          </div>
        </article>
        <article class="p-5 flex items-start gap-4">
          <div class="w-14 h-14 rounded-md bg-surface-container-low border border-outline-variant flex flex-col items-center justify-center shrink-0">
            <span class="font-headline text-headline-sm text-on-surface font-mono tabular-nums leading-none">23</span>
            <span class="font-label text-label-md text-on-surface-variant uppercase">Mar</span>
          </div>
          <div class="flex-1 min-w-0">
            <div class="flex flex-wrap items-center justify-between gap-2">
              <span class="font-label text-label-md text-on-surface-variant">Reunião de Comissão</span>
              <span class="px-2 py-0.5 rounded-sm bg-surface-container text-on-surface-variant font-label text-label-sm">Agendada</span>
            </div>
            <h3 class="font-title text-title-md text-on-surface mt-1">Comissão de Finanças e Orçamento — Análise de Contas</h3>
            <p class="font-body text-body-sm text-on-surface-variant mt-1 tabular-nums">23/03/2026 às 09h30 · Sala das Comissões</p>
          </div>
        </article>
      </div>
    </div>
  </div>
</section>

<!-- 4. CONHEÇA A CÂMARA -->
<section id="conheca-camara" class="bg-surface-container-low py-14">
  <div class="portal-container px-4 sm:px-6 lg:px-8">
    <div class="flex flex-wrap items-end justify-between gap-4 mb-8">
      <div>
        <h2 class="font-headline text-headline-lg text-on-surface">Conheça a Câmara</h2>
        <p class="font-body text-body-lg text-on-surface-variant mt-1">Estrutura institucional, órgãos colegiados e normas que regem o Poder Legislativo.</p>
      </div>
      <a href="{url('a-camara')}" class="min-h-[44px] inline-flex items-center gap-1 font-label text-label-lg text-primary hover:underline">
        <span>Página institucional completa</span>
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
      </a>
    </div>
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
      <a href="{url('mesa-diretora')}" class="portal-card min-h-[44px] group flex items-center justify-between p-5 rounded-md bg-surface-container-lowest border border-outline-variant hover:border-outline">
        <div>
          <h3 class="font-title text-title-md text-on-surface">Mesa Diretora</h3>
          <p class="font-body text-body-sm text-on-surface-variant mt-0.5">Biênio 2025–2026 · Júnior do Trapiá</p>
        </div>
        <span class="material-symbols-outlined text-[20px] text-on-surface-variant group-hover:text-primary shrink-0" aria-hidden="true">chevron_right</span>
      </a>
      <a href="{url('comissoes')}" class="portal-card min-h-[44px] group flex items-center justify-between p-5 rounded-md bg-surface-container-lowest border border-outline-variant hover:border-outline">
        <div>
          <h3 class="font-title text-title-md text-on-surface">Comissões</h3>
          <p class="font-body text-body-sm text-on-surface-variant mt-0.5">Comissões permanentes e pareceres</p>
        </div>
        <span class="material-symbols-outlined text-[20px] text-on-surface-variant group-hover:text-primary shrink-0" aria-hidden="true">chevron_right</span>
      </a>
      <a href="{data.LINKS['lom_pdf']}" target="_blank" rel="noopener noreferrer" class="portal-card min-h-[44px] group flex items-center justify-between p-5 rounded-md bg-surface-container-lowest border border-outline-variant hover:border-outline">
        <div>
          <h3 class="font-title text-title-md text-on-surface">Lei Orgânica (PDF)</h3>
          <p class="font-body text-body-sm text-on-surface-variant mt-0.5">Documento oficial em acu.rn.leg.br</p>
        </div>
        <span class="material-symbols-outlined text-[20px] text-on-surface-variant group-hover:text-primary shrink-0" aria-hidden="true">open_in_new</span>
      </a>
      <a href="{data.LINKS['ri_pdf']}" target="_blank" rel="noopener noreferrer" class="portal-card min-h-[44px] group flex items-center justify-between p-5 rounded-md bg-surface-container-lowest border border-outline-variant hover:border-outline">
        <div>
          <h3 class="font-title text-title-md text-on-surface">Regimento Interno (PDF)</h3>
          <p class="font-body text-body-sm text-on-surface-variant mt-0.5">Normas do processo legislativo</p>
        </div>
        <span class="material-symbols-outlined text-[20px] text-on-surface-variant group-hover:text-primary shrink-0" aria-hidden="true">open_in_new</span>
      </a>
    </div>
  </div>
</section>'''
    register("", f"{data.BRAND_TITLE} — {data.BRAND_SUB}", body)


def build_busca():
    header = page_header_band("busca", "", "Buscar na Câmara", "Pesquise matérias legislativas, normas, sessões, vereadores e notícias.")
    body = f'''{header}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 sm:p-6 flex flex-col gap-4">
      <form data-search-form role="search" class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
        <div class="flex-1 min-w-0 flex items-center bg-surface-container-lowest border border-outline-variant rounded-md px-4 py-1 focus-within:border-primary">
          <span class="material-symbols-outlined text-[22px] text-on-surface-variant mr-3 shrink-0" aria-hidden="true">search</span>
          <input data-search-input type="search" aria-label="Buscar na Câmara Municipal de Assú" placeholder="Ex.: projeto de lei" class="w-full min-w-0 flex-1 min-h-[44px] border-0 bg-transparent text-body-lg text-on-surface placeholder:text-on-surface-variant focus:ring-0 py-1 px-0">
        </div>
        <button type="submit" class="min-h-[44px] px-6 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg shrink-0">Buscar</button>
      </form>

      <div role="tablist" aria-label="Filtros de busca" class="flex flex-wrap items-center gap-2">
        <button type="button" role="tab" aria-selected="true" data-search-scope="todos" class="search-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-primary text-on-primary font-label text-label-md">Todos</button>
        <button type="button" role="tab" aria-selected="false" data-search-scope="materias" class="search-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Matérias</button>
        <button type="button" role="tab" aria-selected="false" data-search-scope="legislacao" class="search-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Legislação</button>
        <button type="button" role="tab" aria-selected="false" data-search-scope="sessoes" class="search-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Sessões</button>
        <button type="button" role="tab" aria-selected="false" data-search-scope="vereadores" class="search-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Vereadores</button>
        <button type="button" role="tab" aria-selected="false" data-search-scope="noticias" class="search-scope-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Notícias</button>
      </div>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-4">
      <div class="flex flex-wrap items-center gap-3">
        <h2 data-search-count class="font-headline text-headline-sm text-on-surface">Carregando resultados...</h2>
        <button type="button" data-search-clear class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container">
          <span class="material-symbols-outlined text-[18px]" aria-hidden="true">close</span>
          <span>Limpar busca</span>
        </button>
      </div>
      <div class="flex items-center gap-2">
        <label for="sort-select" class="font-label text-label-md text-on-surface-variant">Ordenar por</label>
        <select id="sort-select" data-search-sort class="min-h-[44px] bg-surface-container-lowest border border-outline-variant rounded-md px-3 py-1.5 font-label text-label-md text-on-surface">
          <option value="relevancia" selected>Relevância</option>
          <option value="recentes">Mais recentes</option>
        </select>
      </div>
    </div>

    <div data-search-results class="bg-surface-container-lowest border border-outline-variant rounded-md divide-y divide-outline-variant"></div>

    <div data-search-empty hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-8 flex flex-col items-start gap-4">
      <div class="flex flex-col gap-1.5">
        <h3 data-search-empty-title class="font-headline text-headline-md text-on-surface">Nenhum resultado encontrado</h3>
        <p data-search-empty-desc class="font-body text-body-md text-on-surface-variant">Tente buscar esse assunto em todas as categorias.</p>
      </div>
      <div class="flex flex-wrap items-center gap-3">
        <button type="button" data-search-all class="min-h-[44px] px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg">Buscar em todos</button>
        <button type="button" data-search-clear class="min-h-[44px] px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant text-on-surface font-label text-label-lg">Limpar busca</button>
      </div>
    </div>
  </div>
</section>'''
    register("busca", "Buscar na Câmara", body, parent="")


def build_a_camara():
    header = page_header_band(
        "a-camara", "", "Conheça a Câmara",
        "A Câmara Municipal de Assú é o Poder Legislativo do município. Seu trabalho cotidiano se apoia em legislar, fiscalizar e ouvir a população.",
    )
    body = f'''{header}
<section class="bg-surface py-10 border-b border-outline-variant">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
    <div class="lg:col-span-6 grid grid-cols-1 sm:grid-cols-3 lg:grid-cols-1 gap-4">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-1">
        <h2 class="font-title text-title-md text-on-surface">Legislar</h2>
        <p class="font-body text-body-md text-on-surface-variant">Propor, debater e votar leis municipais de interesse coletivo.</p>
      </div>
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-1">
        <h2 class="font-title text-title-md text-on-surface">Fiscalizar</h2>
        <p class="font-body text-body-md text-on-surface-variant">Acompanhar o orçamento, a execução financeira, os contratos e os serviços públicos.</p>
      </div>
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-1">
        <h2 class="font-title text-title-md text-on-surface">Ouvir a população</h2>
        <p class="font-body text-body-md text-on-surface-variant">Receber demandas em sessões plenárias, audiências públicas e canais de atendimento.</p>
      </div>
    </div>

    <figure class="lg:col-span-6 bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
      <img src="@@BASE@@assets/img/plenario-sessao-ampla.jpg" alt="Plenário Dr. João Marcolino de Vasconcelos no Palácio Ulisses Olegário Lins Caldas, sede da Câmara Municipal de Assú/RN" class="w-full aspect-[16/10] object-cover border-b border-outline-variant">
      <figcaption class="px-5 py-3.5 font-body text-body-sm text-on-surface font-medium flex flex-wrap items-center justify-between gap-2">
        <span>{escape(data.SEDE_NAME)} · {escape(data.PLENARIO_NAME)}</span>
        <span class="text-on-surface-variant font-normal">Assú/RN</span>
      </figcaption>
    </figure>
  </div>
</section>

<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-8">
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
      <article class="lg:col-span-6 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
        <h2 class="font-headline text-headline-md text-on-surface">História — {escape(data.SEDE_NAME)}</h2>
        <p class="font-body text-body-md text-on-surface-variant">
          A sede do Legislativo assuense homenageia o potiguar Ulisses Olegário Lins Caldas (nascido em Assú em 5 de maio de 1846 e falecido em 7 de novembro de 1866), voluntário do 29º Corpo Voluntário da Pátria que lutou na Guerra do Paraguai aos 18 anos e tornou-se símbolo histórico de coragem da cidade.
        </p>
        <p class="font-body text-body-sm text-on-surface-variant">
          Fonte histórica oficial: {ext_link("A História da Câmara de Assú (acu.rn.leg.br)", "https://www.acu.rn.leg.br/historia", "text-primary font-label hover:underline inline-flex items-center gap-1")}.
        </p>
      </article>

      <article class="lg:col-span-6 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
        <h2 class="font-headline text-headline-md text-on-surface">Estrutura organizacional</h2>
        <p class="font-body text-body-md text-on-surface-variant">
          Conforme registro institucional da Casa, a estrutura reúne o <strong>Departamento Administrativo e Financeiro</strong> (Contabilidade, RH, Protocolo, Patrimônio e Licitações), o <strong>Gabinete do Presidente</strong> (Secretaria Geral, Procuradoria, Controladoria e Ouvidoria), a <strong>Mesa Diretora</strong> (Plenário e Divisão Parlamentar) e os <strong>15 Gabinetes dos Vereadores</strong>.
        </p>
        <p class="font-body text-body-sm text-on-surface-variant">
          Consulte o quadro completo em {ext_link("Estrutura Organizacional (acu.rn.leg.br)", "https://www.acu.rn.leg.br/estrutura-organizacional", "text-primary font-label hover:underline inline-flex items-center gap-1")}.
        </p>
      </article>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <a href="{url('mesa-diretora')}" class="portal-card bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col justify-between gap-4">
        <div class="flex flex-col gap-1.5">
          <span class="material-symbols-outlined text-[24px] text-primary" aria-hidden="true">account_balance</span>
          <h3 class="font-headline text-headline-sm text-on-surface">Mesa Diretora</h3>
          <p class="font-body text-body-sm text-on-surface-variant">Presidência, Vice-presidência e Secretarias (2025–2026).</p>
        </div>
        <span class="font-label text-label-lg text-primary inline-flex items-center gap-1">Acessar Mesa Diretora →</span>
      </a>
      <a href="{url('comissoes')}" class="portal-card bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col justify-between gap-4">
        <div class="flex flex-col gap-1.5">
          <span class="material-symbols-outlined text-[24px] text-primary" aria-hidden="true">fact_check</span>
          <h3 class="font-headline text-headline-sm text-on-surface">Comissões</h3>
          <p class="font-body text-body-sm text-on-surface-variant">Comissões permanentes, membros e pareceres.</p>
        </div>
        <span class="font-label text-label-lg text-primary inline-flex items-center gap-1">Acessar Comissões →</span>
      </a>
      <a href="{url('vereadores')}" class="portal-card bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col justify-between gap-4">
        <div class="flex flex-col gap-1.5">
          <span class="material-symbols-outlined text-[24px] text-primary" aria-hidden="true">groups</span>
          <h3 class="font-headline text-headline-sm text-on-surface">Vereadores</h3>
          <p class="font-body text-body-sm text-on-surface-variant">Os 15 parlamentares eleitos para 2025–2028.</p>
        </div>
        <span class="font-label text-label-lg text-primary inline-flex items-center gap-1">Ver Vereadores →</span>
      </a>
      <a href="{url('agenda')}" class="portal-card bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col justify-between gap-4">
        <div class="flex flex-col gap-1.5">
          <span class="material-symbols-outlined text-[24px] text-primary" aria-hidden="true">calendar_today</span>
          <h3 class="font-headline text-headline-sm text-on-surface">Agenda Legislativa</h3>
          <p class="font-body text-body-sm text-on-surface-variant">Sessões, audiências públicas e Agenda da Presidência.</p>
        </div>
        <span class="font-label text-label-lg text-primary inline-flex items-center gap-1">Ver agenda →</span>
      </a>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <section id="documentos-institucionais" class="lg:col-span-5 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-4">
        <h2 class="font-headline text-headline-md text-on-surface">Documentos institucionais</h2>
        <p class="font-body text-body-sm text-on-surface-variant">Normas fundamentais publicadas diretamente no portal oficial da Câmara.</p>
        <div class="flex flex-col gap-3">
          {ext_link("Lei Orgânica do Município (PDF oficial)", data.LINKS["lom_pdf"], "min-h-[44px] inline-flex items-center justify-between gap-3 px-4 py-3 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-on-surface hover:bg-surface-container")}
          {ext_link("Regimento Interno da Câmara (PDF oficial)", data.LINKS["ri_pdf"], "min-h-[44px] inline-flex items-center justify-between gap-3 px-4 py-3 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-on-surface hover:bg-surface-container")}
          {ext_link("Calendário Legislativo 2026 (PDF oficial)", data.LINKS["cal_pdf"], "min-h-[44px] inline-flex items-center justify-between gap-3 px-4 py-3 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-on-surface hover:bg-surface-container")}
        </div>
      </section>

      <section id="titulo-visite-camara" class="lg:col-span-7 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-4">
        <h2 class="font-headline text-headline-md text-on-surface">Visite a Câmara</h2>
        <p class="font-body text-body-sm text-on-surface-variant">As sessões e audiências públicas no <strong>{escape(data.PLENARIO_NAME)}</strong> são abertas à população.</p>
        <dl class="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2 border-t border-outline-variant">
          <div>
            <dt class="font-label text-label-md text-on-surface-variant">Plenário e acesso</dt>
            <dd class="font-body text-body-sm text-on-surface mt-0.5">{escape(data.PLENARIO_NAME)} · Entrada aberta ao público pela recepção principal.</dd>
          </div>
          <div>
            <dt class="font-label text-label-md text-on-surface-variant">Endereço da sede</dt>
            <dd class="font-body text-body-sm text-on-surface mt-0.5">{escape(data.SEDE_NAME)} · {escape(data.ADDRESS)}</dd>
          </div>
          <div>
            <dt class="font-label text-label-md text-on-surface-variant">Horários de atendimento</dt>
            <dd class="font-body text-body-sm text-on-surface mt-0.5">{escape(data.HOURS)}</dd>
          </div>
          <div>
            <dt class="font-label text-label-md text-on-surface-variant">Contato institucional</dt>
            <dd class="font-mono text-mono-md text-on-surface mt-0.5">Tel.: {escape(data.PHONE)} · {escape(data.EMAIL)}</dd>
          </div>
        </dl>
      </section>
    </div>
  </div>
</section>'''
    register(
        "a-camara", "Conheça a Câmara", body,
        description="Estrutura institucional, Palácio Ulisses Olegário Lins Caldas, história e documentos da Câmara Municipal de Assú.",
        group="A Câmara", scope="todos", date="2026", iso="2026-03-01",
        keywords="palacio ulisses plenario joao marcolino historia estrutura regimento lei organica",
        parent="",
    )


def build_mesa_diretora():
    header = page_header_band(
        "mesa-diretora", "a-camara", "Mesa Diretora",
        "Composição oficial do Biênio 2025–2026 responsável pela direção dos trabalhos legislativos e administrativos.",
        badge_text="Biênio 2025–2026 · Dados oficiais",
    )
    rows = []
    for cargo, slug, atrib in data.MESA_DIRETORA:
        v = data.VEREADOR_BY_SLUG[slug]
        rows.append(f'''<article class="bg-surface-container-lowest border border-outline-variant rounded-md p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4 min-h-[120px]">
  <div class="flex items-center gap-4 min-w-0">
    <img src="@@BASE@@{v['foto']}" alt="Retrato oficial de {escape(v['nome'])}" class="w-16 h-20 rounded-sm border border-outline-variant portrait-photo shrink-0">
    <div class="flex flex-col gap-1 min-w-0">
      <span class="font-label text-label-md text-primary uppercase">{escape(cargo)}</span>
      <h2 class="font-headline text-headline-sm text-on-surface">{escape(v['nome'])} <span class="font-mono text-mono-md text-on-surface-variant font-normal">({escape(v['partido'])})</span></h2>
      <p class="font-body text-body-sm text-on-surface-variant">{escape(v['nome_completo'])} · {escape(atrib)}</p>
    </div>
  </div>
  <a href="{url('vereadores/' + slug)}" class="min-h-[44px] inline-flex items-center justify-center gap-1.5 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container shrink-0">
    <span>Ver perfil</span>
    <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
  </a>
</article>''')

    body = f'''{header}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
    <div class="lg:col-span-8 flex flex-col gap-4">
      {"".join(rows)}
      <figure class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden mt-2">
        <img src="@@BASE@@assets/img/mesa-diretora-plenario.jpg" alt="Mesa Diretora 2025-2026 reunida no Plenário da Câmara Municipal de Assú" class="w-full aspect-[16/9] object-cover border-b border-outline-variant">
        <figcaption class="px-5 py-3 font-body text-body-sm text-on-surface-variant">Mesa Diretora em sessão solene no Plenário Dr. João Marcolino de Vasconcelos (Biênio 2025–2026).</figcaption>
      </figure>
    </div>

    <aside class="lg:col-span-4 flex flex-col gap-6">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
        <img src="@@BASE@@assets/img/mesa-diretora-bienio-2025-2026.jpg" alt="Composição oficial da Mesa Diretora Biênio 2025-2026" class="w-full object-contain bg-white border-b border-outline-variant">
        <div class="p-4 font-body text-body-sm text-on-surface-variant">
          Arte institucional publicada em {ext_link("acu.rn.leg.br/mesa-diretora", "https://www.acu.rn.leg.br/mesa-diretora", "text-primary font-label hover:underline")}.
        </div>
      </div>
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
        <h2 class="font-headline text-headline-sm text-on-surface">Normas e atribuições</h2>
        <p class="font-body text-body-sm text-on-surface-variant">As competências da Presidência, da Vice-presidência e das Secretarias seguem o Regimento Interno da Casa.</p>
        {ext_link("Consultar Regimento Interno (PDF)", data.LINKS["ri_pdf"], "min-h-[44px] inline-flex items-center justify-between gap-2 px-4 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg")}
        <a href="{url('agenda', '#agenda-presidencia')}" class="min-h-[44px] inline-flex items-center justify-between gap-2 px-4 py-2.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container">
          <span>Agenda da Presidência</span>
          <span class="material-symbols-outlined text-[18px]" aria-hidden="true">calendar_today</span>
        </a>
      </div>
    </aside>
  </div>
</section>'''
    register(
        "mesa-diretora", "Mesa Diretora", body,
        description="Mesa Diretora Biênio 2025–2026: Presidente Júnior do Trapiá, Vice-Presidenta Gigi da Saúde, 1º Secretário Wedson e 2º Secretário Tê.",
        group="A Câmara", scope="vereadores", date="2025–2026", iso="2025-01-01",
        keywords="mesa diretora junior do trapia gigi wedson te presidencia",
        parent="a-camara",
    )


def build_vereadores():
    header = page_header_band(
        "vereadores", "", "Vereadores",
        "Diretório oficial dos 15 parlamentares da Legislatura 2025–2028 da Câmara Municipal de Assú/RN.",
        badge_text="Legislatura 2025–2028 · Fotos reais",
        action_html=f'''<div class="flex flex-wrap items-center gap-2">
  <a href="{url('mesa-diretora')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-lg text-on-surface hover:bg-surface-container">
    <span class="material-symbols-outlined text-[18px] text-primary" aria-hidden="true">account_balance</span>
    <span>Mesa Diretora</span>
  </a>
  <a href="{url('comissoes')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-lg text-on-surface hover:bg-surface-container">
    <span class="material-symbols-outlined text-[18px] text-primary" aria-hidden="true">groups</span>
    <span>Comissões</span>
  </a>
</div>''',
    )

    parties = sorted({v["partido"] for v in data.VEREADORES})
    party_opts = "\n".join(f'<option value="{escape(p)}">{escape(p)}</option>' for p in parties)

    cards_html = []
    for v in data.VEREADORES:
        comms_attr = ",".join(v["comissoes"])
        cargo_badge = f'<span class="px-2 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-sm self-start">{escape(v["cargo_mesa"])}</span>' if v["cargo_mesa"] else ""
        cards_html.append(f'''<article data-vereador-card data-nome="{escape(v['nome'])}" data-fullname="{escape(v['nome_completo'])}" data-partido="{escape(v['partido'])}" data-comissoes="{escape(comms_attr)}" class="portal-card bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden flex flex-col h-full">
  <img src="@@BASE@@{v['foto']}" alt="Retrato oficial de {escape(v['nome'])}" class="aspect-[4/5] w-full portrait-photo border-b border-outline-variant bg-surface-container">
  <div class="p-4 flex-1 flex flex-col justify-between gap-3">
    <div class="flex flex-col gap-1.5">
      {cargo_badge}
      <h2 class="font-headline text-headline-sm text-on-surface">{escape(v['nome'])}</h2>
      <p class="font-body text-body-sm text-on-surface-variant">{escape(v['nome_completo'])}</p>
      <p class="font-mono text-mono-md text-primary">Partido: {escape(v['partido'])}</p>
    </div>
    <a href="{url('vereadores/' + v['slug'])}" class="min-h-[44px] w-full inline-flex items-center justify-between gap-2 px-3.5 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container">
      <span>Ver perfil</span>
      <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
    </a>
  </div>
</article>''')

    body = f'''{header}
<section class="bg-surface-container-low py-8">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <form class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-4" onsubmit="return false;">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-3 items-end">
        <div class="lg:col-span-4 flex flex-col gap-1">
          <label for="input-buscar-nome" class="font-label text-label-md text-on-surface-variant">Buscar por nome</label>
          <input id="input-buscar-nome" type="search" placeholder="Ex.: Júnior, Priscila, Clebson..." class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
        </div>
        <div class="lg:col-span-2 flex flex-col gap-1">
          <label for="select-partido" class="font-label text-label-md text-on-surface-variant">Partido</label>
          <select id="select-partido" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="todos" selected>Todos</option>
            {party_opts}
          </select>
        </div>
        <div class="lg:col-span-3 flex flex-col gap-1">
          <label for="select-comissao" class="font-label text-label-md text-on-surface-variant">Comissão</label>
          <select id="select-comissao" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="todas" selected>Todas as comissões</option>
            <option value="ccjr">Constituição, Justiça e Redação</option>
            <option value="financas">Finanças e Orçamento</option>
            <option value="educacao">Educação, Saúde e Meio Ambiente</option>
          </select>
        </div>
        <div class="lg:col-span-3 flex flex-col gap-1">
          <label for="select-ordenacao" class="font-label text-label-md text-on-surface-variant">Ordenação</label>
          <select id="select-ordenacao" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="az" selected>Alfabética (A–Z)</option>
            <option value="za">Alfabética (Z–A)</option>
          </select>
        </div>
      </div>

      <div class="pt-3 border-t border-outline-variant flex flex-wrap items-center justify-between gap-3">
        <div class="flex flex-wrap items-center gap-2">
          <span class="font-body text-body-sm text-on-surface-variant">Filtros ativos:</span>
          <div id="vereadores-chips" class="flex flex-wrap items-center gap-2"></div>
        </div>
        <div class="flex flex-wrap items-center gap-2 sm:gap-3">
          <span id="vereadores-count" class="font-mono text-mono-md text-on-surface-variant tabular-nums">Exibindo 15 de 15 parlamentares</span>
          <button type="button" id="btn-limpar-vereadores" class="min-h-[44px] px-3 py-1.5 rounded-sm border border-outline-variant bg-surface-container-low font-label text-label-md text-on-surface">Limpar</button>
        </div>
      </div>
    </form>

    <div id="vereadores-empty" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-8 text-center">
      <p class="font-headline text-headline-sm text-on-surface">Nenhum vereador encontrado com os filtros selecionados</p>
      <p class="font-body text-body-md text-on-surface-variant mt-1">Limpe os filtros para visualizar todos os 15 parlamentares da legislatura.</p>
    </div>

    <div id="vereadores-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
      {"".join(cards_html)}
    </div>
  </div>
</section>'''
    register("vereadores", "Vereadores", body, parent="")

    # Individual profiles
    for v in data.VEREADORES:
        slug = v["slug"]
        authored = [m for m in data.MATERIAS_DEMO if m["autoria_slug"] == slug]
        if not authored:
            authored = [data.MATERIAS_DEMO[0]] if slug == "priscila-de-terceiro" else []

        authored_html = "".join(
            f'''<article data-atuacao-item data-ano="{m['ano']}" data-tipo="{m['tipo']}" class="p-5 flex flex-col lg:flex-row lg:items-center justify-between gap-4 bg-surface-container-lowest">
  <div class="flex-1 min-w-0 flex flex-col gap-1.5">
    <div class="flex flex-wrap items-center gap-2.5">
      <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">Apresentação: {escape(m['data_apresentacao'])}</span>
      <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">{escape(m['situacao_label'])}</span>
    </div>
    <h3 class="font-headline text-headline-sm text-on-surface">{escape(m['id'])} — {escape(m['titulo'])}</h3>
    <p class="font-body text-body-md text-on-surface-variant">{escape(m['ementa'])}</p>
  </div>
  <a href="{url(m['route'])}" class="min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container shrink-0">
    <span>Ver matéria</span>
    <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
  </a>
</article>'''
            for m in authored
        )
        if not authored_html:
            authored_html = f'''<div class="p-6 font-body text-body-md text-on-surface-variant">
  Proposições de autoria parlamentar podem ser consultadas diretamente no portal oficial em {ext_link("acu.rn.leg.br/projetos-de-lei", data.LINKS["projetos_reais"], "text-primary font-label hover:underline")}.
</div>'''

        comms_list = "".join(
            f'<li class="p-4 border border-outline-variant rounded-md bg-surface-container-low font-body text-body-md text-on-surface">{escape(lbl)}</li>'
            for lbl in v["comissoes_labels"]
        )

        back = f'<a href="{url("vereadores")}" class="min-h-[44px] inline-flex items-center gap-1.5 font-label text-label-lg text-primary hover:underline"><span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_back</span><span>Todos os vereadores</span></a>'
        p_header = page_header_band(
            f"vereadores/{slug}", "vereadores", v["nome"],
            f"{v['nome_completo']} · Legislatura 2025–2028 ({v['partido']})",
            badge_text=v["cargo_mesa"] or "Vereador(a) em exercício",
            back_html=back,
        )
        p_body = f'''{p_header}
<section class="bg-surface py-8 border-b border-outline-variant">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
    <div class="lg:col-span-8 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col sm:flex-row items-start gap-6">
      <img src="@@BASE@@{v['foto']}" alt="Retrato oficial de {escape(v['nome'])}" class="w-36 aspect-[4/5] rounded-md border border-outline-variant portrait-photo shrink-0 bg-surface-container">
      <div class="flex-1 min-w-0 flex flex-col gap-3">
        <div class="flex flex-wrap items-center gap-2.5">
          <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">{escape(v['partido'])}</span>
          <span class="font-mono text-mono-md text-on-surface-variant">Legislatura 2025–2028</span>
        </div>
        <h2 class="font-headline text-headline-md text-on-surface">{escape(v['nome_completo'])}</h2>
        <p class="font-body text-body-md text-on-surface-variant">{escape(v['resumo'])}</p>
        <div class="pt-1 flex flex-wrap items-center gap-3">
          <a href="#contato-gabinete" class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg">
            <span class="material-symbols-outlined text-[18px]" aria-hidden="true">mail</span>
            <span>Contato do gabinete</span>
          </a>
        </div>
      </div>
    </div>

    <aside id="contato-gabinete" class="lg:col-span-4 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col justify-between gap-4">
      <div class="flex flex-col gap-3">
        <h2 class="font-headline text-headline-sm text-on-surface">Dados institucionais do gabinete</h2>
        <dl class="flex flex-col gap-2.5 text-body-sm">
          <div><dt class="font-label text-label-md text-on-surface-variant">Sede</dt><dd class="font-body text-on-surface">{escape(data.SEDE_NAME)}</dd></div>
          <div><dt class="font-label text-label-md text-on-surface-variant">Telefone institucional da Câmara</dt><dd class="font-mono text-mono-md text-on-surface">{escape(data.PHONE)}</dd></div>
          <div><dt class="font-label text-label-md text-on-surface-variant">E-mail institucional</dt><dd class="font-mono text-mono-md text-on-surface">{escape(data.EMAIL)}</dd></div>
        </dl>
      </div>
      {ext_link("Formulário de contato oficial", data.LINKS["contato"], "min-h-[44px] inline-flex items-center justify-center gap-2 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container")}
    </aside>
  </div>
</section>

<section class="bg-surface-container-low py-8">
  <div class="portal-container px-4 sm:px-6 lg:px-8">
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
      <div role="tablist" aria-label="Seções do perfil parlamentar" class="px-6 border-b border-outline-variant flex items-center gap-6 overflow-x-auto">
        <button type="button" role="tab" id="tab-atuacao" data-perfil-tab="atuacao" aria-selected="true" class="min-h-[48px] inline-flex items-center font-label text-label-lg text-primary border-b-2 border-primary whitespace-nowrap">Atuação</button>
        <button type="button" role="tab" id="tab-comissoes" data-perfil-tab="comissoes" aria-selected="false" class="min-h-[48px] inline-flex items-center font-label text-label-lg text-on-surface-variant hover:text-primary border-b-2 border-transparent whitespace-nowrap">Comissões</button>
        <button type="button" role="tab" id="tab-biografia" data-perfil-tab="biografia" aria-selected="false" class="min-h-[48px] inline-flex items-center font-label text-label-lg text-on-surface-variant hover:text-primary border-b-2 border-transparent whitespace-nowrap">Biografia</button>
      </div>

      <div data-perfil-panel="atuacao" class="p-6 flex flex-col gap-6">
        <div class="flex flex-wrap items-end justify-between gap-4">
          <div>
            <h2 class="font-headline text-headline-md text-on-surface">Atividade legislativa</h2>
            <p class="font-body text-body-md text-on-surface-variant">Matérias associadas no protótipo e consulta oficial.</p>
          </div>
          <div class="flex flex-wrap items-end gap-3">
            <div class="flex flex-col gap-1">
              <label for="filtro-ano" class="font-label text-label-md text-on-surface-variant">Ano</label>
              <select id="filtro-ano" class="min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-lowest pl-3 pr-8 font-mono text-mono-md text-on-surface">
                <option value="todos" selected>Todos</option>
                <option value="2026">2026</option>
                <option value="2025">2025</option>
              </select>
            </div>
            <div class="flex flex-col gap-1">
              <label for="filtro-tipo" class="font-label text-label-md text-on-surface-variant">Tipo</label>
              <select id="filtro-tipo" class="min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-lowest pl-3 pr-8 font-body text-body-md text-on-surface">
                <option value="todos" selected>Todos os tipos</option>
                <option value="pl">Projeto de Lei</option>
                <option value="req">Requerimento</option>
                <option value="ind">Indicação</option>
              </select>
            </div>
          </div>
        </div>
        <div id="atuacao-empty" hidden class="p-6 border border-outline-variant rounded-md font-body text-body-md text-on-surface-variant">Nenhuma matéria encontrada para os filtros selecionados.</div>
        <div class="border border-outline-variant rounded-md divide-y divide-outline-variant">{authored_html}</div>
      </div>

      <div data-perfil-panel="comissoes" hidden class="p-6 flex flex-col gap-4">
        <h2 class="font-headline text-headline-md text-on-surface">Participação em comissões e Mesa Diretora</h2>
        <ul class="flex flex-col gap-3">{comms_list}</ul>
        <a href="{url('comissoes')}" class="self-start font-label text-label-lg text-primary hover:underline">Ver todas as comissões →</a>
      </div>

      <div data-perfil-panel="biografia" hidden class="p-6 flex flex-col gap-3">
        <h2 class="font-headline text-headline-md text-on-surface">Registro parlamentar</h2>
        <p class="font-body text-body-md text-on-surface-variant">{escape(v['nome_completo'])} ({escape(v['nome'])}) foi eleito(a) para a Legislatura 2025–2028 da Câmara Municipal de Assú/RN pelo partido {escape(v['partido'])}.</p>
        <p class="font-body text-body-sm text-on-surface-variant">{escape(v['resumo'])}</p>
      </div>
    </div>
  </div>
</section>'''
        register(
            f"vereadores/{slug}", v["nome"], p_body,
            description=f"{v['nome_completo']} ({v['partido']}) — {v['resumo']}",
            group="Vereadores", scope="vereadores", date="2025–2028", iso="2025-01-01",
            badge=v["partido"], cta="Ver perfil",
            keywords=f"{v['nome']} {v['nome_completo']} {v['partido']} {v['cargo_mesa']}",
            parent="vereadores",
        )


def build_comissoes():
    header = page_header_band(
        "comissoes", "a-camara", "Comissões",
        "Órgãos técnicos permanentes responsáveis pela análise de proposições e emissão de pareceres.",
        badge_text="Composição oficial · acu.rn.leg.br/comissoes",
    )

    def member_row(slug, role_lbl):
        v = data.VEREADOR_BY_SLUG[slug]
        return f'''<div class="p-4 flex flex-wrap items-center justify-between gap-3">
  <div class="flex items-center gap-3">
    <img src="@@BASE@@{v['foto']}" alt="Retrato de {escape(v['nome'])}" class="w-10 h-12 rounded-sm border border-outline-variant portrait-photo shrink-0">
    <div>
      <p class="font-title text-title-md text-on-surface">{escape(v['nome'])} <span class="font-mono text-mono-md text-on-surface-variant font-normal">({escape(v['partido'])})</span></p>
      <p class="font-body text-body-sm text-on-surface-variant">{escape(v['nome_completo'])} · {escape(role_lbl)}</p>
    </div>
  </div>
  <a href="{url('vereadores/' + slug)}" class="min-h-[44px] inline-flex items-center gap-1 font-label text-label-lg text-primary hover:underline rounded-sm">Ver perfil →</a>
</div>'''

    list_buttons = []
    detail_panels = []
    for idx, c in enumerate(data.COMISSOES):
        active = idx == 0
        list_buttons.append(
            f'''<button type="button" data-comissao="{c['id']}" aria-selected="{'true' if active else 'false'}" class="comissao-item w-full min-h-[44px] p-4 text-left flex items-start justify-between gap-3 {'bg-surface-container-low border-l-4 border-primary' if active else 'bg-surface-container-lowest border-l-4 border-transparent hover:bg-surface-container-low'}">
  <span class="font-title text-title-md text-on-surface leading-snug">{escape(c['nome'])}</span>
  <span class="material-symbols-outlined text-[18px] text-primary shrink-0 mt-0.5" aria-hidden="true">chevron_right</span>
</button>'''
        )

        pres_html = member_row(c["presidente"], "Presidente da comissão")
        tit_html = "".join(member_row(s, "Membro titular") for s in c["titulares"])
        sup_html = "".join(member_row(s, "Suplente") for s in c["suplentes"])

        parecer_html = ""
        if c["parecer_destaque"]:
            par = c["parecer_destaque"]
            parecer_html = f'''<div class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
  <div class="px-6 py-4 bg-surface-container-low border-b border-outline-variant flex items-center justify-between gap-2">
    <h3 class="font-headline text-headline-sm text-on-surface">Pareceres</h3>
    <span class="font-body text-body-sm text-on-surface-variant">Manifestações técnicas emitidas</span>
  </div>
  <div class="p-6 flex flex-col gap-3">
    <div class="flex flex-wrap items-center gap-2.5">
      <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">{escape(par['data'])}</span>
      <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">{escape(par['status'])}</span>
    </div>
    <h4 class="font-headline text-headline-sm text-on-surface">{escape(par['titulo'])}</h4>
    <p class="font-body text-body-sm text-on-surface-variant">{escape(par['resumo'])}</p>
    <div class="flex flex-wrap items-center gap-3 pt-2">
      <a href="@@BASE@@{par['pdf']}" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg">
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">picture_as_pdf</span>
        <span>Baixar parecer (PDF)</span>
      </a>
      <a href="{url(par['materia_route'])}" class="min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container">
        <span>Ver matéria PL 012/2026</span>
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
      </a>
    </div>
  </div>
</div>'''

        detail_panels.append(f'''<div data-comissao-panel="{c['id']}" {'hidden' if not active else ''} class="comissao-detalhe flex flex-col gap-6">
  <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-4">
    <div class="flex flex-wrap items-center justify-between gap-2">
      <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Composição oficial</span>
      <span data-comissao-bienio class="font-mono text-mono-md text-on-surface-variant">Biênio 2025–2026</span>
    </div>
    <h2 class="font-headline text-headline-lg text-on-surface leading-snug">{escape(c['nome'])}</h2>
    <div>
      <span class="font-label text-label-md text-on-surface-variant uppercase">Área de atuação</span>
      <p class="font-body text-body-md text-on-surface mt-1">{escape(c['area'])}</p>
    </div>
    <div class="pt-4 border-t border-outline-variant flex flex-wrap items-center justify-between gap-4">
      <div class="flex items-start gap-2.5">
        <span class="material-symbols-outlined text-[20px] text-primary mt-0.5 shrink-0" aria-hidden="true">event</span>
        <div>
          <span class="font-label text-label-md text-on-surface-variant block">Próxima reunião (exemplo)</span>
          <span class="font-mono text-mono-md text-on-surface tabular-nums">{escape(c['proxima_reuniao'])}</span>
        </div>
      </div>
      <a href="{url('agenda')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container">Ver agenda →</a>
    </div>
  </div>

  <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-5">
    <h3 class="font-headline text-headline-md text-on-surface">Membros</h3>
    <div>
      <h4 class="font-label text-label-md text-on-surface-variant uppercase mb-2">Presidência</h4>
      <div class="border border-outline-variant rounded-md bg-surface-container-low/50">{pres_html}</div>
    </div>
    <div>
      <h4 class="font-label text-label-md text-on-surface-variant uppercase mb-2">Titulares</h4>
      <div class="border border-outline-variant rounded-md divide-y divide-outline-variant">{tit_html}</div>
    </div>
    <div>
      <h4 class="font-label text-label-md text-on-surface-variant uppercase mb-2">Suplentes</h4>
      <div class="border border-outline-variant rounded-md divide-y divide-outline-variant">{sup_html}</div>
    </div>
  </div>
  {parecer_html}
</div>''')

    body = f'''{header}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <form class="bg-surface-container-lowest border border-outline-variant rounded-md p-4 flex flex-wrap items-end justify-between gap-4" onsubmit="return false;">
      <div class="flex flex-col gap-1">
        <label for="select-periodo" class="font-label text-label-md text-on-surface-variant">Período</label>
        <select id="select-periodo" class="min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-lowest pl-3 pr-8 font-mono text-mono-md text-on-surface">
          <option value="2025-2026" selected>Biênio 2025–2026</option>
          <option value="2023-2024">Biênio 2023–2024</option>
        </select>
      </div>
      <div class="flex flex-col gap-1 flex-1 max-w-md">
        <label for="input-buscar-comissao" class="font-label text-label-md text-on-surface-variant">Buscar comissão por nome</label>
        <input id="input-buscar-comissao" type="search" placeholder="Ex.: Justiça, Finanças, Educação..." class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
      </div>
    </form>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <aside class="lg:col-span-4 bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden" aria-label="Lista de comissões permanentes">
        <div class="px-5 py-4 bg-surface-container-low border-b border-outline-variant flex items-center justify-between gap-2">
          <h2 class="font-headline text-headline-sm text-on-surface">Comissões permanentes</h2>
          <span class="font-mono text-mono-md text-on-surface-variant">3</span>
        </div>
        <div class="divide-y divide-outline-variant" role="listbox" aria-label="Selecionar comissão">{"".join(list_buttons)}</div>
      </aside>
      <div class="lg:col-span-8">{"".join(detail_panels)}</div>
    </div>
  </div>
</section>'''
    register(
        "comissoes", "Comissões", body,
        description="Comissões permanentes da Câmara de Assú: Constituição, Justiça e Redação; Finanças e Orçamento; Educação, Saúde e Meio Ambiente.",
        group="A Câmara", scope="todos", date="2025–2026", iso="2025-01-01",
        keywords="ccjr constituicao justica redacao financas educacao saude meio ambiente parecer",
        parent="a-camara",
    )


def build_agenda():
    header = page_header_band(
        "agenda", "", "Agenda legislativa",
        "Sessões plenárias, audiências públicas e reuniões de comissão previstas para março de 2026.",
        subtitle_id="agenda-subtitle",
        action_html=f'''<div class="flex flex-wrap items-center gap-3">
  <div class="inline-flex items-center bg-surface-container-lowest border border-outline-variant rounded-md p-1 gap-1" role="group" aria-label="Seletor de mês">
    <button type="button" id="month-prev-btn" aria-label="Mês anterior" disabled class="min-h-[44px] min-w-[44px] inline-flex items-center justify-center rounded-sm text-on-surface hover:bg-surface-container">
      <span class="material-symbols-outlined text-[20px]" aria-hidden="true">chevron_left</span>
    </button>
    <span id="current-month-label" class="px-2 sm:px-3 font-headline text-headline-sm text-on-surface whitespace-nowrap">Março de 2026</span>
    <button type="button" id="month-next-btn" aria-label="Próximo mês" class="min-h-[44px] min-w-[44px] inline-flex items-center justify-center rounded-sm text-on-surface hover:bg-surface-container">
      <span class="material-symbols-outlined text-[20px]" aria-hidden="true">chevron_right</span>
    </button>
  </div>
  <div class="inline-flex items-center bg-surface-container-lowest border border-outline-variant rounded-md p-1 gap-1" role="group" aria-label="Modo de visualização">
    <button type="button" id="view-list-btn" aria-pressed="true" class="agenda-view-btn min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-md">Lista</button>
    <button type="button" id="view-cal-btn" aria-pressed="false" class="agenda-view-btn min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-transparent text-on-surface-variant hover:bg-surface-container hover:text-on-surface font-label text-label-md">Calendário</button>
  </div>
</div>''',
    )

    # Calendar March 2026 starts on Sunday (day 1)
    cal_cells = []
    marked = {
        4: ("bg-surface-container text-on-surface", "04/03: 10ª Sessão Ordinária"),
        11: ("bg-surface-container text-on-surface", "11/03: 11ª Sessão Ordinária"),
        18: ("bg-primary text-on-primary font-semibold", "18/03: 12ª Sessão Ordinária"),
        20: ("bg-secondary-container text-on-secondary-container font-medium", "20/03: Audiência pública"),
        23: ("bg-secondary-container text-on-secondary-container font-medium", "23/03: Reunião de comissão"),
    }
    for d in range(1, 32):
        if d in marked:
            cls, title = marked[d]
            cal_cells.append(f'<button type="button" data-cal-year="2026" data-cal-month="3" data-cal-day="{d}" aria-pressed="false" class="h-9 flex items-center justify-center rounded-sm {cls}" title="{title}">{d}</button>')
        elif d == 25:
            cal_cells.append('<span class="h-9 flex items-center justify-center text-on-surface-variant line-through" title="25/03: Remarcada para 20/03">25</span>')
        else:
            cal_cells.append(f'<span class="h-9 flex items-center justify-center text-on-surface">{d}</span>')

    body = f'''{header}
<section class="bg-surface-container-low py-8">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <div role="tablist" aria-label="Filtrar compromissos legislativos" class="flex flex-wrap items-center gap-2">
      <button type="button" role="tab" aria-selected="true" data-cat="todos" class="agenda-filter-btn min-h-[44px] px-4 py-2 rounded-full bg-primary text-on-primary hover:bg-primary-container font-label text-label-md">Todos</button>
      <button type="button" role="tab" aria-selected="false" data-cat="sessoes" class="agenda-filter-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Sessões</button>
      <button type="button" role="tab" aria-selected="false" data-cat="audiencias" class="agenda-filter-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Audiências públicas</button>
      <button type="button" role="tab" aria-selected="false" data-cat="comissoes" class="agenda-filter-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface-variant hover:bg-surface-container font-label text-label-md">Reuniões de comissão</button>
      <button type="button" id="btn-limpar-dia-agenda" hidden class="min-h-[44px] px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-md text-primary">Mostrar todo o mês</button>
    </div>

    <div id="agenda-layout" data-view="list" class="agenda-layout grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <aside id="agenda-calendario-col" class="agenda-cal-col lg:col-span-4 flex flex-col gap-6 order-2 lg:order-1">
        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-4 sm:p-6 flex flex-col gap-4">
          <div class="flex items-center justify-between gap-2">
            <h2 id="agenda-cal-title" class="font-headline text-headline-sm text-on-surface">Calendário — Março 2026</h2>
            <span class="font-mono text-mono-md text-on-surface-variant">Dom–Sáb</span>
          </div>
          <div class="grid grid-cols-7 gap-0.5 sm:gap-1 text-center font-label text-label-sm text-on-surface-variant pb-1 border-b border-outline-variant">
            <span>Dom</span><span>Seg</span><span>Ter</span><span>Qua</span><span>Qui</span><span>Sex</span><span>Sáb</span>
          </div>
          <div id="agenda-cal-grid" class="grid grid-cols-7 gap-0.5 sm:gap-1 text-center font-mono text-mono-md tabular-nums">
            {"".join(cal_cells)}
          </div>
          <div id="agenda-cal-legend" class="pt-3 border-t border-outline-variant flex flex-col gap-1.5 font-body text-body-sm text-on-surface-variant">
            <p id="agenda-cal-note">Exibindo programação legislativa de março de 2026.</p>
            <p><strong>Dia 18:</strong> 12ª Sessão Ordinária agendada.</p>
            <p><strong>Dias 20 e 23:</strong> audiência pública (remarcada de 25/03) e comissão.</p>
          </div>
        </div>
      </aside>

      <div id="agenda-eventos-col" class="agenda-events-col lg:col-span-8 flex flex-col gap-6 order-1 lg:order-2">
        <div class="flex flex-wrap items-center justify-between gap-4">
          <h2 id="agenda-events-heading" class="font-headline text-headline-lg text-on-surface">Próximos eventos — Março de 2026</h2>
          <span id="agenda-count" class="font-mono text-mono-md text-on-surface-variant tabular-nums">3 evento(s) em março de 2026</span>
        </div>

        <div id="agenda-empty" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 font-body text-body-md text-on-surface-variant">
          <p id="agenda-empty-text">Nenhum compromisso encontrado para o filtro selecionado.</p>
          <button type="button" id="btn-voltar-marco" hidden class="mt-3 min-h-[44px] px-4 py-2 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-md">Voltar para março de 2026</button>
        </div>

        <div class="flex flex-col gap-4">
          <article class="agenda-item bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4" data-year="2026" data-month="3" data-cat="sessoes" data-day="18">
            <div class="flex items-start gap-4">
              <div class="w-16 h-16 rounded-md bg-surface-container-low border border-outline-variant flex flex-col items-center justify-center shrink-0">
                <span class="font-headline text-headline-md text-on-surface font-mono tabular-nums leading-none">18</span>
                <span class="font-label text-label-md text-on-surface-variant uppercase mt-0.5">Mar</span>
              </div>
              <div class="flex flex-col gap-1">
                <div class="flex flex-wrap items-center gap-2">
                  <span class="font-label text-label-md text-on-surface-variant">Sessão Ordinária</span>
                  <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-sm">Agendada</span>
                </div>
                <h3 class="font-headline text-headline-sm text-on-surface">12ª Sessão Ordinária</h3>
                <p class="font-mono text-mono-md text-on-surface-variant">18/03/2026 às 10h00 · {escape(data.PLENARIO_NAME)}</p>
              </div>
            </div>
            <a href="{url('sessoes/12-2026')}" class="min-h-[44px] inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg shrink-0">Ver pauta</a>
          </article>

          <article class="agenda-item bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-3" data-year="2026" data-month="3" data-cat="audiencias" data-day="20">
            <div class="flex items-start gap-4">
              <div class="w-16 h-16 rounded-md bg-surface-container-low border border-outline-variant flex flex-col items-center justify-center shrink-0">
                <span class="font-headline text-headline-md text-on-surface font-mono tabular-nums leading-none">20</span>
                <span class="font-label text-label-md text-on-surface-variant uppercase mt-0.5">Mar</span>
              </div>
              <div class="flex-1 min-w-0 flex flex-col gap-1">
                <div class="flex flex-wrap items-center gap-2">
                  <span class="font-label text-label-md text-on-surface-variant">Audiência pública</span>
                  <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-sm">Agendada</span>
                  <span class="px-2.5 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-label text-label-sm text-on-surface">Remarcada</span>
                </div>
                <h3 class="font-headline text-headline-sm text-on-surface">Audiência Pública — Mobilidade e Acessibilidade Urbana</h3>
                <p class="font-mono text-mono-md text-on-surface-variant">20/03/2026 às 15h00 · {escape(data.PLENARIO_NAME)}</p>
              </div>
            </div>
            <div class="px-3.5 py-2.5 rounded-sm bg-surface-container-low border border-outline-variant font-body text-body-sm text-on-surface">
              <strong>Remarcação:</strong> inicialmente prevista para <span class="font-mono">25/03/2026</span>, transferida para <span class="font-mono">20/03/2026 às 15h00</span>.
            </div>
          </article>

          <article class="agenda-item bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex items-start gap-4" data-year="2026" data-month="3" data-cat="comissoes" data-day="23">
            <div class="w-16 h-16 rounded-md bg-surface-container-low border border-outline-variant flex flex-col items-center justify-center shrink-0">
              <span class="font-headline text-headline-md text-on-surface font-mono tabular-nums leading-none">23</span>
              <span class="font-label text-label-md text-on-surface-variant uppercase mt-0.5">Mar</span>
            </div>
            <div class="flex-1 min-w-0 flex flex-col gap-1">
              <div class="flex flex-wrap items-center gap-2">
                <span class="font-label text-label-md text-on-surface-variant">Reunião de comissão</span>
                <span class="px-2.5 py-0.5 rounded-sm bg-surface-container text-on-surface-variant font-label text-label-sm">Agendada</span>
              </div>
              <h3 class="font-headline text-headline-sm text-on-surface">Comissão de Finanças e Orçamento — Análise de Contas</h3>
              <p class="font-mono text-mono-md text-on-surface-variant">23/03/2026 às 09h30 · Sala das Comissões</p>
            </div>
          </article>
        </div>

        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-4">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <h2 class="font-headline text-headline-sm text-on-surface">Sessões anteriores realizadas</h2>
            <a href="{url('sessoes')}" class="font-label text-label-md text-primary hover:underline">Todas as sessões →</a>
          </div>
          <div class="divide-y divide-outline-variant">
            <div class="py-3 flex flex-wrap items-center justify-between gap-2">
              <div><span class="font-mono text-mono-md text-on-surface-variant mr-2">11/03/2026</span><strong class="font-title text-title-md text-on-surface">11ª Sessão Ordinária</strong></div>
              <a href="{url('sessoes/12-2026/arquivo')}" class="font-label text-label-md text-primary hover:underline">Ver modelo de arquivo</a>
            </div>
            <div class="py-3 flex flex-wrap items-center justify-between gap-2">
              <div><span class="font-mono text-mono-md text-on-surface-variant mr-2">04/03/2026</span><strong class="font-title text-title-md text-on-surface">10ª Sessão Ordinária</strong></div>
              <a href="{url('sessoes')}" class="font-label text-label-md text-primary hover:underline">Consultar sessões</a>
            </div>
          </div>
        </div>
      </div>

      <aside id="agenda-presidencia" class="agenda-presidencia-col lg:col-span-4 order-3 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
        <span class="font-label text-label-md text-on-surface-variant uppercase">Acesso separado</span>
        <h2 class="font-headline text-headline-sm text-on-surface">Agenda da Presidência</h2>
        <p class="font-body text-body-sm text-on-surface-variant">Consulte os compromissos oficiais da Presidência da Casa diretamente no portal institucional.</p>
        {ext_link("Abrir Agenda da Presidência (acu.rn.leg.br)", "https://www.acu.rn.leg.br/agenda-presidente", "min-h-[44px] inline-flex items-center justify-between gap-2 px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container")}
        {ext_link("Calendário Legislativo 2026 (PDF oficial)", data.LINKS["cal_pdf"], "min-h-[44px] inline-flex items-center justify-between gap-2 px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container")}
      </aside>
    </div>
  </div>
</section>'''
    register(
        "agenda", "Agenda legislativa", body,
        description="Calendário de março de 2026, 12ª Sessão Ordinária (18/03/2026), audiências públicas e reuniões de comissão.",
        group="Atividade legislativa", scope="sessoes", date="Março 2026", iso="2026-03-18",
        keywords="agenda calendario marco 2026 sessoes audiencias comissoes presidencia",
        parent="",
    )


def build_sessoes():
    # /sessoes/ index
    h_index = page_header_band(
        "sessoes", "", "Sessões e gravações",
        "Consulte pautas prévias, simulações de transmissão ao vivo e registros pós-sessão do Plenário Dr. João Marcolino de Vasconcelos.",
        action_html=ext_link("Calendário Legislativo 2026 (PDF oficial)", data.LINKS["cal_pdf"], "min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-lg text-on-surface hover:bg-surface-container"),
    )
    b_index = f'''{h_index}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-3 gap-6">
    <article class="bg-surface-container-lowest border-2 border-primary rounded-md p-6 flex flex-col justify-between gap-4">
      <div class="flex flex-col gap-2">
        <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md self-start">Agendada</span>
        <h2 class="font-headline text-headline-md text-on-surface">12ª Sessão Ordinária (Pauta)</h2>
        <p class="font-mono text-mono-md text-on-surface-variant">18/03/2026 às 10h00</p>
        <p class="font-body text-body-md text-on-surface-variant">Pauta prévia com Expediente e Ordem do Dia (PL 012/2026 sobre arborização).</p>
      </div>
      <a href="{url('sessoes/12-2026')}" class="min-h-[44px] inline-flex items-center justify-between px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg">Abrir pauta →</a>
    </article>

    <article class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col justify-between gap-4">
      <div class="flex flex-col gap-2">
        <span class="px-2.5 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-label text-label-md self-start">Simulação ao vivo</span>
        <h2 class="font-headline text-headline-md text-on-surface">12ª Sessão (Transmissão)</h2>
        <p class="font-mono text-mono-md text-on-surface-variant">18/03/2026 às 10h15</p>
        <p class="font-body text-body-md text-on-surface-variant">Protótipo do reprodutor 16:9 durante a discussão do PL 012/2026.</p>
      </div>
      <a href="{url('sessoes/12-2026/ao-vivo')}" class="min-h-[44px] inline-flex items-center justify-between px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary">Abrir transmissão simulada →</a>
    </article>

    <article class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col justify-between gap-4">
      <div class="flex flex-col gap-2">
        <span class="px-2.5 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-label text-label-md self-start">Simulação pós-sessão</span>
        <h2 class="font-headline text-headline-md text-on-surface">12ª Sessão (Arquivo)</h2>
        <p class="font-mono text-mono-md text-on-surface-variant">18/03/2026 · Encerrada</p>
        <p class="font-body text-body-md text-on-surface-variant">Capa da gravação, pauta em PDF e status de ata e resultados aguardando publicação.</p>
      </div>
      <a href="{url('sessoes/12-2026/arquivo')}" class="min-h-[44px] inline-flex items-center justify-between px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary">Abrir arquivo pós-sessão →</a>
    </article>
  </div>
</section>'''
    register("sessoes", "Sessões e gravações", b_index, parent="")

    # /sessoes/12-2026/ Pauta
    back = f'<a href="{url("agenda")}" class="min-h-[44px] inline-flex items-center gap-1.5 font-label text-label-lg text-primary hover:underline"><span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_back</span><span>Voltar à agenda</span></a>'
    h_pauta = page_header_band(
        "sessoes/12-2026", "agenda", "12ª Sessão Ordinária",
        f"Sessão Ordinária · 18/03/2026 às 10h00 · {data.PLENARIO_NAME}",
        badge_text="Agendada · Protótipo",
        back_html=back,
        action_html=f'''<div class="flex flex-wrap items-center gap-3 shrink-0">
  <a href="@@BASE@@assets/docs/pauta-12-sessao-ordinaria-2026.pdf" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg">
    <span class="material-symbols-outlined text-[18px]" aria-hidden="true">picture_as_pdf</span>
    <span>Baixar pauta (PDF)</span>
  </a>
  <a href="{url('agenda')}" class="min-h-[44px] inline-flex items-center gap-1 px-2 font-label text-label-lg text-primary hover:underline">Ver agenda →</a>
</div>''',
    )
    b_pauta = f'''{h_pauta}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
    <div class="lg:col-span-8 flex flex-col gap-6">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <h2 class="font-headline text-headline-lg text-on-surface">Pauta da sessão</h2>
        <div class="flex flex-wrap items-center gap-2">
          <a href="{url('sessoes/12-2026/ao-vivo')}" class="px-3 py-1.5 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-md text-primary hover:bg-surface-container">Ver estado: Ao vivo (simulação)</a>
          <a href="{url('sessoes/12-2026/arquivo')}" class="px-3 py-1.5 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-md text-primary hover:bg-surface-container">Ver estado: Pós-sessão</a>
        </div>
      </div>

      <!-- Ordem do Dia aberta por padrão -->
      <div id="ordem-do-dia" class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
        <button type="button" data-accordion-toggle aria-expanded="true" aria-controls="panel-ordem-dia" class="w-full min-h-[44px] px-6 py-4 bg-surface-container-low border-b border-outline-variant flex items-center justify-between gap-4 text-left">
          <div>
            <h3 class="font-headline text-headline-sm text-on-surface">Ordem do Dia (2)</h3>
            <span class="font-body text-body-sm text-on-surface-variant">Matérias para discussão e votação</span>
          </div>
          <span class="material-symbols-outlined text-[20px] text-on-surface-variant" data-acc-icon aria-hidden="true">expand_less</span>
        </button>
        <div id="panel-ordem-dia" class="divide-y divide-outline-variant">
          <article id="pl-012-2026" class="px-6 py-5 flex items-start gap-4">
            <span class="w-8 pt-0.5 font-mono text-mono-md text-on-surface tabular-nums shrink-0">01</span>
            <div class="flex-1 min-w-0 flex flex-col gap-2">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">PL 012/2026</span>
                <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Em pauta</span>
              </div>
              <h4 class="font-headline text-headline-sm text-on-surface">Arborização de praças públicas</h4>
              <p class="font-body text-body-md text-on-surface-variant">Autoria de <a href="{url('vereadores/priscila-de-terceiro')}" class="text-primary hover:underline font-medium">Priscila de Terceiro</a> (MDB)</p>
              <div class="pt-1 flex flex-wrap items-center justify-between gap-4">
                <span class="font-body text-body-sm text-on-surface-variant">Discussão única · Parecer favorável da Comissão de Justiça</span>
                <a href="{url('materias/pl-012-2026')}" class="min-h-[44px] inline-flex items-center gap-1 font-label text-label-lg text-primary hover:underline rounded-sm shrink-0">
                  <span>Ver matéria</span>
                  <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
                </a>
              </div>
            </div>
          </article>

          <article class="px-6 py-5 flex items-start gap-4">
            <span class="w-8 pt-0.5 font-mono text-mono-md text-on-surface tabular-nums shrink-0">02</span>
            <div class="flex-1 min-w-0 flex flex-col gap-2">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">REQ 044/2026</span>
                <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Em pauta</span>
              </div>
              <h4 class="font-headline text-headline-sm text-on-surface">Sinalização viária em cruzamentos escolares</h4>
              <div class="pt-1 flex flex-wrap items-center justify-between gap-4">
                <span class="font-body text-body-md text-on-surface-variant">Autoria de <a href="{url('vereadores/clebson-corsino')}" class="text-primary hover:underline font-medium">Clebson Corsino</a> (PV)</span>
                <a href="{url('materias/req-044-2026')}" class="min-h-[44px] inline-flex items-center gap-1 font-label text-label-lg text-primary hover:underline rounded-sm shrink-0">
                  <span>Ver matéria</span>
                  <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>
                </a>
              </div>
            </div>
          </article>
        </div>
      </div>

      <!-- Expediente recolhível -->
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
        <button type="button" data-accordion-toggle aria-expanded="false" aria-controls="panel-expediente" class="w-full min-h-[44px] px-6 py-4 bg-surface-container-low border-b border-outline-variant flex items-center justify-between gap-4 text-left">
          <div>
            <h3 class="font-headline text-headline-sm text-on-surface">Expediente (2)</h3>
            <span class="font-body text-body-sm text-on-surface-variant">Abertura e comunicações iniciais</span>
          </div>
          <span class="material-symbols-outlined text-[20px] text-on-surface-variant" data-acc-icon aria-hidden="true">expand_more</span>
        </button>
        <div id="panel-expediente" hidden class="divide-y divide-outline-variant">
          <div class="px-6 py-3.5 flex items-baseline gap-4">
            <span class="w-8 font-mono text-mono-md text-on-surface-variant tabular-nums shrink-0">01</span>
            <div>
              <p class="font-title text-title-md text-on-surface">Leitura da ata da 11ª Sessão Ordinária</p>
              <p class="font-body text-body-sm text-on-surface-variant mt-0.5">Apreciação do registro da sessão anterior realizada em 11/03/2026.</p>
            </div>
          </div>
          <div class="px-6 py-3.5 flex items-baseline gap-4">
            <span class="w-8 font-mono text-mono-md text-on-surface-variant tabular-nums shrink-0">02</span>
            <div>
              <p class="font-title text-title-md text-on-surface">Leitura de ofícios, correspondências e requerimentos protocolados</p>
              <p class="font-body text-body-sm text-on-surface-variant mt-0.5">Comunicações recebidas pela Mesa Diretora e encaminhamentos às comissões.</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <aside class="lg:col-span-4 flex flex-col gap-6" aria-label="Informações da sessão">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-5">
        <h2 class="font-headline text-headline-md text-on-surface">Informações da sessão</h2>
        <div class="flex flex-col gap-4 divide-y divide-outline-variant">
          <div class="flex items-start gap-3">
            <span class="material-symbols-outlined text-[20px] text-primary mt-0.5 shrink-0" aria-hidden="true">location_on</span>
            <div>
              <span class="font-label text-label-md text-on-surface-variant uppercase block">Local</span>
              <span class="font-title text-title-md text-on-surface">{escape(data.PLENARIO_NAME)}</span>
              <span class="font-body text-body-sm text-on-surface-variant block">{escape(data.SEDE_NAME)} · {escape(data.ADDRESS)}</span>
            </div>
          </div>
          <div class="pt-4 flex items-start gap-3">
            <span class="material-symbols-outlined text-[20px] text-primary mt-0.5 shrink-0" aria-hidden="true">schedule</span>
            <div>
              <span class="font-label text-label-md text-on-surface-variant uppercase block">Horário</span>
              <span class="font-mono text-mono-md text-on-surface">18/03/2026 às 10h00</span>
              <span class="font-body text-body-sm text-on-surface-variant block">Abertura das galerias ao público 15 minutos antes do início.</span>
            </div>
          </div>
          <div class="pt-4 flex items-start gap-3">
            <span class="material-symbols-outlined text-[20px] text-primary mt-0.5 shrink-0" aria-hidden="true">accessible</span>
            <div>
              <span class="font-label text-label-md text-on-surface-variant uppercase block">Acesso ao plenário</span>
              <span class="font-body text-body-sm text-on-surface-variant">Entrada aberta ao público pela recepção principal.</span>
            </div>
          </div>
        </div>
        <div class="pt-4 border-t border-outline-variant">
          {ext_link("Consultar Regimento Interno (PDF)", data.LINKS["ri_pdf"], "min-h-[44px] inline-flex items-center justify-between w-full px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-on-surface hover:bg-surface-container")}
        </div>
      </div>
    </aside>
  </div>
</section>'''
    register(
        "sessoes/12-2026", "12ª Sessão Ordinária", b_pauta,
        description="Pauta da 12ª Sessão Ordinária (18/03/2026 às 10h00): PL 012/2026 — Arborização de praças públicas e REQ 044/2026.",
        group="Sessão plenária", scope="sessoes", date="18/03/2026", iso="2026-03-18",
        badge="Agendada", cta="Ver pauta",
        keywords="12 sessao ordinaria arborizacao pl 012/2026 ordem do dia pauta",
        parent="agenda", priority=18,
    )

    # /sessoes/12-2026/ao-vivo/
    h_live = page_header_band(
        "sessoes/12-2026/ao-vivo", "sessoes/12-2026", "12ª Sessão Ordinária — Transmissão simulada",
        f"Início às 10h00 · Agora 18/03/2026 às 10h15 · {data.PLENARIO_NAME}",
        badge_text="Ao vivo · Simulação",
    )
    b_live = f'''{h_live}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
    <div class="lg:col-span-8 flex flex-col gap-4">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
        <div class="aspect-video w-full relative overflow-hidden border-b border-outline-variant bg-black">
          <img src="@@BASE@@assets/img/plenario-sessao-ampla.jpg" alt="Plenário Dr. João Marcolino de Vasconcelos em sessão" class="w-full h-full object-cover opacity-80">
          <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-transparent flex flex-col justify-end p-6 text-white">
            <span id="player-status-badge" class="self-start px-2.5 py-1 rounded-sm bg-black/75 border border-white/30 font-mono text-mono-md mb-2">Em pausa · 10h15</span>
            <p class="font-headline text-headline-sm">Sinal simulado da 12ª Sessão Ordinária (sem reprodução automática)</p>
          </div>
        </div>
        <div class="px-4 py-2.5 bg-surface-container-lowest flex flex-wrap items-center justify-between gap-2">
          <div class="flex flex-wrap items-center gap-2">
            <button type="button" id="btn-play-pause" aria-pressed="false" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-md">
              <span class="material-symbols-outlined text-[18px]" id="icon-play-pause" aria-hidden="true">play_arrow</span>
              <span id="label-play-pause">Reproduzir</span>
            </button>
            <button type="button" id="btn-volume" aria-pressed="false" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant text-on-surface font-label text-label-md">
              <span class="material-symbols-outlined text-[18px]" id="icon-volume" aria-hidden="true">volume_up</span>
              <span>Volume</span>
            </button>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <button type="button" id="btn-captions" aria-pressed="false" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant text-on-surface font-label text-label-md">
              <span class="material-symbols-outlined text-[18px]" aria-hidden="true">closed_caption</span>
              <span>Legendas</span>
            </button>
            <button type="button" id="btn-fullscreen" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant text-on-surface font-label text-label-md">
              <span class="material-symbols-outlined text-[18px]" aria-hidden="true">fullscreen</span>
              <span>Tela cheia</span>
            </button>
          </div>
        </div>
      </div>

      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-wrap items-center justify-between gap-4">
        <div class="flex flex-wrap items-center gap-3">
          <a href="@@BASE@@assets/docs/pauta-12-sessao-ordinaria-2026.pdf" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg">Baixar pauta (PDF)</a>
          {ext_link("Abrir portal oficial (acu.rn.leg.br)", data.LINKS["oficial"], "min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2.5 rounded-sm bg-surface-container-low border border-outline-variant text-on-surface font-label text-label-lg")}
        </div>
      </div>
    </div>

    <aside class="lg:col-span-4 flex flex-col gap-6">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
        <div class="flex items-center justify-between gap-2">
          <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Em discussão</span>
          <span class="font-mono text-mono-md text-on-surface-variant">Item 01</span>
        </div>
        <h2 class="font-headline text-headline-sm text-on-surface">PL 012/2026 — Arborização de praças públicas</h2>
        <p class="font-body text-body-sm text-on-surface-variant">Propõe diretrizes para o plantio e o cuidado de árvores nas praças públicas de Assú. Autoria de Priscila de Terceiro.</p>
        <a href="{url('materias/pl-012-2026')}" class="min-h-[44px] inline-flex items-center justify-between gap-2 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary">Ver matéria →</a>
      </div>
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-3">
        <h2 class="font-headline text-headline-sm text-on-surface">Sequência da pauta</h2>
        <ol class="flex flex-col gap-2 text-body-sm">
          <li class="p-3 rounded-sm bg-surface-container-low"><strong>01 · Em discussão:</strong> PL 012/2026 — Arborização de praças públicas</li>
          <li class="p-3 rounded-sm border border-outline-variant"><strong>02 · A seguir:</strong> REQ 044/2026 — Sinalização viária em cruzamentos escolares</li>
          <li class="p-3 rounded-sm border border-outline-variant text-on-surface-variant"><strong>Concluído:</strong> Expediente e leitura da ata anterior</li>
        </ol>
        <a href="{url('sessoes/12-2026')}" class="font-label text-label-lg text-primary hover:underline">Consultar pauta completa →</a>
      </div>
    </aside>
  </div>
</section>'''
    register("sessoes/12-2026/ao-vivo", "12ª Sessão — Transmissão simulada", b_live, parent="sessoes/12-2026")

    # /sessoes/12-2026/arquivo/
    h_arch = page_header_band(
        "sessoes/12-2026/arquivo", "sessoes/12-2026", "12ª Sessão Ordinária — Arquivo pós-sessão",
        f"Encerrada · 18/03/2026 · {data.PLENARIO_NAME}",
        badge_text="Encerrada · Arquivo simulado",
    )
    b_arch = f'''{h_arch}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
    <div class="lg:col-span-8 flex flex-col gap-4">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
        <div class="aspect-video w-full relative overflow-hidden border-b border-outline-variant bg-black">
          <img src="@@BASE@@assets/img/plenario-sessao-ampla.jpg" alt="Capa da gravação da 12ª Sessão Ordinária no Plenário de Assú" class="w-full h-full object-cover opacity-75">
          <div class="absolute inset-0 bg-black/45 flex flex-col items-center justify-center text-center p-6 text-white gap-3">
            <button type="button" id="btn-assistir-gravacao" aria-pressed="false" class="min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-white text-black hover:bg-gray-100 font-label text-label-lg">
              <span class="material-symbols-outlined text-[20px]" id="icon-assistir" aria-hidden="true">play_arrow</span>
              <span id="label-assistir">Assistir à gravação</span>
            </button>
            <span id="archive-player-status" class="px-2.5 py-0.5 rounded-sm bg-black/75 border border-white/30 font-mono text-mono-md">Arquivo · 18/03/2026</span>
          </div>
        </div>
        <div class="px-4 py-2.5 bg-surface-container-lowest flex flex-wrap items-center justify-between gap-3">
          <button type="button" id="btn-legendas-arquivo" aria-pressed="false" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant text-on-surface font-label text-label-md">
            <span class="material-symbols-outlined text-[18px]" aria-hidden="true">closed_caption</span>
            <span>Legendas · Português (BR)</span>
          </button>
          <a href="{url('sessoes')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 font-label text-label-lg text-primary hover:underline">Todas as gravações →</a>
        </div>
      </div>

      <p id="archive-feedback" hidden role="status" class="px-4 py-3 rounded-md bg-surface-container-lowest border border-outline-variant font-body text-body-sm text-on-surface">
        Simulação de arquivo: no portal oficial, o vídeo da 12ª Sessão Ordinária seria reproduzido neste espaço com legendas.
      </p>
    </div>

    <aside class="lg:col-span-4 flex flex-col gap-6">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-3">
        <h2 class="font-headline text-headline-sm text-on-surface">Documentos</h2>
        <a href="@@BASE@@assets/docs/pauta-12-sessao-ordinaria-2026.pdf" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center justify-between gap-3 px-4 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg">
          <span>Pauta (PDF)</span>
          <span class="material-symbols-outlined text-[18px]" aria-hidden="true">download</span>
        </a>
        <div class="px-4 py-3 rounded-sm bg-surface-container-low border border-outline-variant">
          <span class="font-title text-title-md text-on-surface block">Ata aguardando publicação</span>
          <span class="font-body text-body-sm text-on-surface-variant">Documento em elaboração após o encerramento da sessão.</span>
        </div>
        <div class="px-4 py-3 rounded-sm bg-surface-container-low border border-outline-variant">
          <span class="font-title text-title-md text-on-surface block">Resultados ainda não publicados</span>
          <span class="font-body text-body-sm text-on-surface-variant">Os registros oficiais das deliberações serão divulgados após conferência.</span>
        </div>
      </div>

      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-3">
        <h2 class="font-headline text-headline-sm text-on-surface">Ordem do Dia</h2>
        <div class="border-t border-outline-variant pt-3">
          <span class="font-mono text-mono-md text-on-surface-variant">PL 012/2026</span>
          <p class="font-title text-title-md text-on-surface">Arborização de praças públicas</p>
          <a href="{url('materias/pl-012-2026')}" class="font-label text-label-md text-primary hover:underline">Ver matéria →</a>
        </div>
        <div class="border-t border-outline-variant pt-3">
          <span class="font-mono text-mono-md text-on-surface-variant">REQ 044/2026</span>
          <p class="font-title text-title-md text-on-surface">Sinalização viária em cruzamentos escolares</p>
          <a href="{url('materias/req-044-2026')}" class="font-label text-label-md text-primary hover:underline">Ver matéria →</a>
        </div>
      </div>
    </aside>
  </div>
</section>'''
    register("sessoes/12-2026/arquivo", "12ª Sessão — Pós-sessão (Arquivo)", b_arch, parent="sessoes/12-2026")


def build_materias_e_legislacao():
    # /materias/
    h_mat = page_header_band(
        "materias", "", "Central de consulta legislativa",
        "Matérias legislativas reúne propostas em análise ou deliberação; Legislação reúne normas municipais já publicadas.",
        action_html=f'''<div role="tablist" aria-label="Tipo de acervo" class="flex flex-wrap items-center gap-3">
  <a href="{url('materias')}" role="tab" aria-selected="true" class="min-h-[44px] inline-flex items-center px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg">Matérias legislativas</a>
  <a href="{url('legislacao')}" role="tab" aria-selected="false" class="min-h-[44px] inline-flex items-center px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant text-on-surface font-label text-label-lg">Legislação</a>
</div>''',
    )

    mat_rows = "\n".join(
        f'''<article data-materia-row data-num="{m['num']}" data-ano="{m['ano']}" data-tipo="{m['tipo']}" data-autoria="{m['autoria_slug']}" data-situacao="{m['situacao']}" data-comissao="{m['comissao']}" class="p-6 flex flex-col lg:flex-row lg:items-center justify-between gap-4">
  <div class="flex-1 min-w-0 flex flex-col gap-2">
    <div class="flex flex-wrap items-center gap-2.5">
      <span class="font-mono text-mono-md text-on-surface font-medium tabular-nums">{escape(m['id'])}</span>
      <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">{escape(m['situacao_label'])}</span>
      <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">Atualização: {escape(m['data_atualizacao'])}</span>
    </div>
    <h2 class="font-headline text-headline-sm text-on-surface">{escape(m['titulo'])}</h2>
    <p class="font-body text-body-md text-on-surface-variant">{escape(m['ementa'])}</p>
    <p class="font-body text-body-sm text-on-surface-variant">Autoria: <a href="{url('vereadores/' + m['autoria_slug'])}" class="font-medium text-primary hover:underline">{escape(m['autoria_nome'])}</a></p>
  </div>
  <a href="{url(m['route'])}" class="min-h-[44px] inline-flex items-center gap-1.5 px-4 py-2 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg shrink-0">Ver matéria →</a>
</article>'''
        for m in data.MATERIAS_DEMO
    )

    reais_rows = "\n".join(
        f'''<li class="py-3 flex flex-wrap items-center justify-between gap-3">
  <div>
    <span class="font-mono text-mono-md text-on-surface font-semibold mr-2">{escape(cod)}</span>
    <span class="font-mono text-mono-md text-on-surface-variant mr-2">{escape(dt)}</span>
    <span class="font-body text-body-md text-on-surface">{escape(desc)}</span>
  </div>
  {ext_link("Ver em acu.rn.leg.br", link, "font-label text-label-md text-primary hover:underline inline-flex items-center gap-1 shrink-0")}
</li>'''
        for cod, dt, desc, link in data.PROPOSICOES_REAIS
    )

    b_mat = f'''{h_mat}
<section class="bg-surface-container-low py-8">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <form id="materias-filtros-form" class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-4">
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-12 gap-3 items-end">
        <div class="lg:col-span-5 flex flex-col gap-1">
          <label for="filtro-ementa" class="font-label text-label-md text-on-surface-variant">Palavra da ementa</label>
          <input id="filtro-ementa" type="search" placeholder="Ex.: arborização, praças, sinalização" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
        </div>
        <div class="lg:col-span-2 flex flex-col gap-1">
          <label for="filtro-numero" class="font-label text-label-md text-on-surface-variant">Número</label>
          <input id="filtro-numero" type="text" placeholder="Ex.: 012" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-mono text-mono-md text-on-surface">
        </div>
        <div class="lg:col-span-2 flex flex-col gap-1">
          <label for="filtro-ano-mat" class="font-label text-label-md text-on-surface-variant">Ano</label>
          <select id="filtro-ano-mat" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-mono text-mono-md text-on-surface">
            <option value="todos" selected>Todos</option>
            <option value="2026">2026</option>
          </select>
        </div>
        <div class="lg:col-span-3 flex flex-col gap-1">
          <label for="filtro-tipo-mat" class="font-label text-label-md text-on-surface-variant">Tipo</label>
          <select id="filtro-tipo-mat" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="todos" selected>Todos os tipos</option>
            <option value="pl">Projeto de Lei</option>
            <option value="req">Requerimento</option>
            <option value="ind">Indicação</option>
          </select>
        </div>
      </div>

      <div id="mais-filtros-box" hidden class="pt-3 border-t border-outline-variant grid grid-cols-1 sm:grid-cols-3 gap-3">
        <div class="flex flex-col gap-1">
          <label for="filtro-autoria" class="font-label text-label-md text-on-surface-variant">Autoria</label>
          <select id="filtro-autoria" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="todos" selected>Todos os autores</option>
            <option value="priscila-de-terceiro">Priscila de Terceiro</option>
            <option value="clebson-corsino">Clebson Corsino</option>
            <option value="wedson">Wedson</option>
            <option value="gigi-da-saude">Gigi da Saúde</option>
          </select>
        </div>
        <div class="flex flex-col gap-1">
          <label for="filtro-situacao" class="font-label text-label-md text-on-surface-variant">Situação</label>
          <select id="filtro-situacao" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="todas" selected>Todas as situações</option>
            <option value="em-pauta">Em pauta</option>
            <option value="em-tramitacao">Em comissão</option>
            <option value="apresentada">Apresentada</option>
          </select>
        </div>
        <div class="flex flex-col gap-1">
          <label for="filtro-comissao-mat" class="font-label text-label-md text-on-surface-variant">Comissão</label>
          <select id="filtro-comissao-mat" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="todas" selected>Todas as comissões</option>
            <option value="ccjr">Constituição, Justiça e Redação</option>
            <option value="educacao">Educação, Saúde e Meio Ambiente</option>
          </select>
        </div>
      </div>

      <div class="pt-3 border-t border-outline-variant flex flex-wrap items-center justify-between gap-3">
        <button type="button" id="btn-mais-filtros" aria-expanded="false" aria-controls="mais-filtros-box" class="min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface">Mais filtros (autoria, situação, comissão)</button>
        <div class="flex flex-wrap items-center gap-2.5">
          <button type="reset" id="btn-limpar-filtros" class="min-h-[44px] px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-lg text-on-surface">Limpar filtros</button>
          <button type="submit" class="min-h-[44px] px-5 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg">Pesquisar</button>
        </div>
      </div>
    </form>

    <p id="materias-count" class="font-body text-body-md text-on-surface font-medium">4 matéria(s) legislativa(s) encontrada(s)</p>
    <div id="materias-empty" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 font-body text-body-md text-on-surface-variant">Nenhuma matéria encontrada para os filtros aplicados.</div>
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md divide-y divide-outline-variant">{mat_rows}</div>

    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
      <div class="flex flex-wrap items-center justify-between gap-2">
        <h2 class="font-headline text-headline-sm text-on-surface">Proposições reais publicadas em acu.rn.leg.br</h2>
        {ext_link("Abrir acervo oficial completo", data.LINKS["projetos_reais"], "font-label text-label-md text-primary hover:underline inline-flex items-center gap-1")}
      </div>
      <ul class="divide-y divide-outline-variant">{reais_rows}</ul>
    </div>
  </div>
</section>'''
    register("materias", "Matérias legislativas", b_mat, parent="")

    # Individual matéria pages
    for m in data.MATERIAS_DEMO[:3]:
        slug = m["route"].split("/")[-1]
        is_pl012 = slug == "pl-012-2026"
        back = f'<a href="{url("sessoes/12-2026", "#pl-012-2026")}" class="min-h-[44px] inline-flex items-center gap-1.5 font-label text-label-lg text-primary hover:underline"><span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_back</span><span>Voltar à pauta</span></a>'
        h_m = page_header_band(
            m["route"], "materias", m["titulo"],
            f"{m['id']} · {m['ementa']}",
            badge_text=f"{m['situacao_label']} · Protótipo",
            back_html=back,
            action_html=f'''<div class="flex flex-wrap items-center gap-2 shrink-0">
  <a href="@@BASE@@{m['pdf']}" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg">
    <span class="material-symbols-outlined text-[18px]" aria-hidden="true">picture_as_pdf</span>
    <span>Baixar texto original (PDF)</span>
  </a>
  {"<button type='button' data-simulate-pdf-error class='min-h-[44px] px-3 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container'>Simular falha no PDF</button>" if is_pl012 else ""}
</div>''',
        )

        err_block = f'''<div id="pdf-error-box" hidden role="alert" class="bg-surface-container-lowest border-2 border-[#BA1A1A] rounded-md p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
  <div class="flex items-start gap-3">
    <span class="material-symbols-outlined text-[24px] text-[#BA1A1A] mt-0.5 shrink-0" aria-hidden="true">error</span>
    <div>
      <h2 class="font-headline text-headline-sm text-on-surface">Não foi possível abrir o documento</h2>
      <p class="font-body text-body-sm text-on-surface-variant mt-0.5">Tente novamente ou peça uma cópia pelo e-SIC.</p>
    </div>
  </div>
  <div class="flex flex-wrap items-center gap-2.5 shrink-0">
    <button type="button" data-retry-pdf data-pdf-url="@@BASE@@{m['pdf']}" class="min-h-[44px] px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-md">Tentar novamente</button>
    <a href="{url('atendimento')}" class="min-h-[44px] inline-flex items-center px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface">Pedir uma cópia</a>
  </div>
</div>
<p id="texto-pdf-feedback" hidden role="status" class="px-4 py-3 rounded-md bg-surface-container-lowest border border-outline-variant font-body text-body-sm text-on-surface">
  Documento verificado: o arquivo PDF demonstrativo de {escape(m['id'])} está disponível para leitura.
</p>'''

        timeline = f'''<ol class="flex flex-col gap-5">
  <li class="flex items-start gap-4">
    <span class="w-3.5 h-3.5 rounded-full bg-surface-container-lowest border-2 border-primary mt-1.5 shrink-0" aria-hidden="true"></span>
    <div>
      <span class="font-mono text-mono-md text-on-surface-variant block">{escape(m['data_apresentacao'])}</span>
      <h3 class="font-headline text-headline-sm text-on-surface">Apresentação</h3>
      <p class="font-body text-body-md text-on-surface-variant">{escape(m['id'])} protocolado por {escape(m['autoria_nome'])} e lido no Expediente.</p>
    </div>
  </li>
  <li class="flex items-start gap-4">
    <span class="w-3.5 h-3.5 rounded-full bg-surface-container-lowest border-2 border-primary mt-1.5 shrink-0" aria-hidden="true"></span>
    <div>
      <span class="font-mono text-mono-md text-on-surface-variant block">11/03/2026</span>
      <h3 class="font-headline text-headline-sm text-on-surface">Parecer recebido</h3>
      <p class="font-body text-body-md text-on-surface-variant">Parecer técnico da Comissão de Constituição, Justiça e Redação opinando pela regularidade formal.</p>
    </div>
  </li>
  <li class="flex items-start gap-4">
    <span class="w-3.5 h-3.5 rounded-full bg-primary mt-1.5 shrink-0" aria-hidden="true"></span>
    <div>
      <div class="flex items-center gap-2"><span class="font-mono text-mono-md text-on-surface-variant">{escape(m['data_atualizacao'])}</span><span class="px-2 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-sm">Atual</span></div>
      <h3 class="font-headline text-headline-sm text-on-surface">Inclusão em pauta</h3>
      <p class="font-body text-body-md text-on-surface-variant">Matéria em tramitação — ainda não submetida à votação final nem convertida em lei.</p>
    </div>
  </li>
</ol>'''

        v = data.VEREADOR_BY_SLUG[m["autoria_slug"]]
        b_m = f'''{h_m}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    {err_block}
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <div class="lg:col-span-8 flex flex-col gap-6">
        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-2.5">
          <h2 class="font-headline text-headline-md text-on-surface">Ementa</h2>
          <p class="font-body text-body-lg text-on-surface">{escape(m['ementa'])}</p>
          <p class="font-body text-body-sm text-on-surface-variant pt-2 border-t border-outline-variant">Situação atual: {escape(m['situacao_label'])}. Proposição em análise legislativa, sem votação ou sanção concluída.</p>
        </div>
        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-4">
          <h2 class="font-headline text-headline-md text-on-surface">Tramitação</h2>
          {timeline}
        </div>
      </div>

      <aside class="lg:col-span-4 flex flex-col gap-6">
        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
          <span class="font-label text-label-md text-on-surface-variant uppercase">Autoria</span>
          <a href="{url('vereadores/' + v['slug'])}" class="min-h-[44px] flex items-center justify-between gap-3 p-3 rounded-md bg-surface-container-low border border-outline-variant hover:border-outline">
            <div class="flex items-center gap-3 min-w-0">
              <img src="@@BASE@@{v['foto']}" alt="Retrato de {escape(v['nome'])}" class="w-10 h-12 rounded-sm border border-outline-variant portrait-photo shrink-0">
              <div>
                <span class="font-title text-title-md text-on-surface block">{escape(v['nome'])}</span>
                <span class="font-body text-body-sm text-on-surface-variant">Ver perfil parlamentar ({escape(v['partido'])})</span>
              </div>
            </div>
            <span class="material-symbols-outlined text-[18px] text-on-surface-variant shrink-0" aria-hidden="true">chevron_right</span>
          </a>
        </div>

        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
          <h2 class="font-headline text-headline-sm text-on-surface">Documentos anexos</h2>
          <a href="@@BASE@@{m['pdf']}" target="_blank" rel="noopener noreferrer" class="min-h-[44px] flex items-center justify-between gap-3 p-3 rounded-md bg-surface-container-low border border-outline-variant hover:border-outline">
            <div><span class="font-label text-label-lg text-on-surface block">Texto original</span><span class="font-mono text-mono-md text-on-surface-variant">PDF · Demonstrativo</span></div>
            <span class="material-symbols-outlined text-[18px] text-primary" aria-hidden="true">download</span>
          </a>
          <a href="@@BASE@@assets/docs/pl-012-2026-parecer-ccjr.pdf" target="_blank" rel="noopener noreferrer" class="min-h-[44px] flex items-center justify-between gap-3 p-3 rounded-md bg-surface-container-low border border-outline-variant hover:border-outline">
            <div><span class="font-label text-label-lg text-on-surface block">Parecer da Comissão de Justiça</span><span class="font-mono text-mono-md text-on-surface-variant">PDF · Demonstrativo</span></div>
            <span class="material-symbols-outlined text-[18px] text-primary" aria-hidden="true">download</span>
          </a>
        </div>

        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
          <span class="font-label text-label-md text-on-surface-variant uppercase">Sessão vinculada</span>
          <h2 class="font-headline text-headline-sm text-on-surface">12ª Sessão Ordinária</h2>
          <span class="font-mono text-mono-md text-on-surface-variant">18/03/2026 às 10h00</span>
          <a href="{url('sessoes/12-2026')}" class="min-h-[44px] inline-flex items-center justify-between gap-2 px-3 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary">Abrir pauta da sessão →</a>
        </div>
      </aside>
    </div>
  </div>
</section>'''
        register(
            m["route"], f"{m['id']} — {m['titulo']}", b_m,
            description=f"{m['ementa']} Autoria de {m['autoria_nome']}.",
            group="Matéria legislativa", scope="materias", date=m["data_atualizacao"], iso="2026-03-16",
            badge=m["situacao_label"], cta="Ver matéria",
            keywords=f"{m['id']} {m['titulo']} {m['ementa']} {m['autoria_nome']}",
            parent="materias", priority=25 if is_pl012 else 12,
        )

    # /legislacao/
    h_leg = page_header_band(
        "legislacao", "", "Central de consulta legislativa — Legislação",
        "Consulte normas municipais publicadas, a Lei Orgânica do Município e o Regimento Interno da Câmara.",
        action_html=f'''<div role="tablist" aria-label="Tipo de acervo" class="flex flex-wrap items-center gap-3">
  <a href="{url('materias')}" role="tab" aria-selected="false" class="min-h-[44px] inline-flex items-center px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant text-on-surface font-label text-label-lg">Matérias legislativas</a>
  <a href="{url('legislacao')}" role="tab" aria-selected="true" class="min-h-[44px] inline-flex items-center px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg">Legislação</a>
</div>''',
    )
    b_leg = f'''{h_leg}
<section class="bg-surface-container-low py-8">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <article class="bg-surface-container-lowest border-2 border-primary rounded-md p-6 flex flex-col justify-between gap-4">
        <div class="flex flex-col gap-2">
          <span class="font-label text-label-md text-primary uppercase">Acesso prioritário · Documento oficial</span>
          <h2 class="font-headline text-headline-md text-on-surface">Lei Orgânica do Município de Assú</h2>
          <p class="font-body text-body-md text-on-surface-variant">Norma fundamental de organização do Município e das competências dos Poderes municipais (LOM.pdf em acu.rn.leg.br).</p>
        </div>
        {ext_link("Abrir Lei Orgânica (PDF oficial)", data.LINKS["lom_pdf"], "min-h-[44px] self-start inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg")}
      </article>
      <article class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col justify-between gap-4">
        <div class="flex flex-col gap-2">
          <span class="font-label text-label-md text-primary uppercase">Acesso prioritário · Documento oficial</span>
          <h2 class="font-headline text-headline-md text-on-surface">Regimento Interno da Câmara</h2>
          <p class="font-body text-body-md text-on-surface-variant">Norma que disciplina o funcionamento do Plenário, da Mesa Diretora, das comissões e do processo legislativo (RI.pdf).</p>
        </div>
        <div class="flex flex-wrap items-center gap-3">
          {ext_link("Abrir Regimento Interno (PDF oficial)", data.LINKS["ri_pdf"], "min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary")}
          {ext_link("Portal de Leis Municipais", data.LINKS["leis_mun"], "min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface")}
        </div>
      </article>
    </div>

    <form id="legislacao-filtros-form" class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col gap-4">
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-12 gap-3 items-end">
        <div class="lg:col-span-5 flex flex-col gap-1">
          <label for="filtro-assunto" class="font-label text-label-md text-on-surface-variant">Assunto</label>
          <input id="filtro-assunto" type="search" placeholder="Ex.: transparência, protocolo, administrativo" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
        </div>
        <div class="lg:col-span-3 flex flex-col gap-1">
          <label for="filtro-tipo-norma" class="font-label text-label-md text-on-surface-variant">Tipo</label>
          <select id="filtro-tipo-norma" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-body text-body-md text-on-surface">
            <option value="todos" selected>Todos os tipos</option>
            <option value="lei">Lei Ordinária</option>
            <option value="resolucao">Resolução</option>
            <option value="decreto">Decreto Legislativo</option>
          </select>
        </div>
        <div class="lg:col-span-2 flex flex-col gap-1">
          <label for="filtro-num-norma" class="font-label text-label-md text-on-surface-variant">Número</label>
          <input id="filtro-num-norma" type="text" placeholder="Ex.: 001" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-mono text-mono-md text-on-surface">
        </div>
        <div class="lg:col-span-2 flex flex-col gap-1">
          <label for="filtro-ano-norma" class="font-label text-label-md text-on-surface-variant">Ano</label>
          <select id="filtro-ano-norma" class="min-h-[44px] w-full rounded-sm border border-outline-variant bg-surface-container-lowest px-3 font-mono text-mono-md text-on-surface">
            <option value="todos" selected>Todos</option>
            <option value="2026">2026</option>
            <option value="2025">2025</option>
          </select>
        </div>
      </div>
      <div class="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-outline-variant">
        <span id="contagem-normas" class="font-body text-body-sm text-on-surface-variant">Exibindo 3 norma(s) publicada(s)</span>
        <div class="flex flex-wrap items-center gap-2 sm:gap-3">
          <button type="button" id="btn-limpar-normas" class="min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-lowest font-label text-label-lg text-on-surface">Limpar filtros</button>
          <a href="{url('materias')}" class="font-label text-label-md text-primary hover:underline">Procurar proposta em tramitação →</a>
        </div>
      </div>
    </form>

    <div id="estado-vazio-normas" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 font-body text-body-md text-on-surface-variant">Nenhuma norma encontrada para os filtros selecionados.</div>
    <div id="lista-normas" class="bg-surface-container-lowest border border-outline-variant rounded-md divide-y divide-outline-variant">
      <article class="norma-item p-6 flex flex-col gap-2" data-tipo="lei" data-ano="2026" data-num="001">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <span class="font-mono text-mono-md font-semibold text-on-surface">Lei de exemplo nº 001/2026 · Lei Ordinária</span>
          <span class="font-mono text-mono-md text-on-surface-variant">05/02/2026</span>
        </div>
        <p class="font-body text-body-md text-on-surface-variant">Institui ações educativas de caráter informativo sobre transparência pública e acesso à informação (registro demonstrativo).</p>
      </article>
      <article class="norma-item p-6 flex flex-col gap-2" data-tipo="resolucao" data-ano="2025" data-num="004">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <span class="font-mono text-mono-md font-semibold text-on-surface">Resolução de exemplo nº 004/2025 · Resolução</span>
          <span class="font-mono text-mono-md text-on-surface-variant">18/11/2025</span>
        </div>
        <p class="font-body text-body-md text-on-surface-variant">Dispõe sobre a organização administrativa do protocolo legislativo e arquivo digital (registro demonstrativo).</p>
      </article>
      <article class="norma-item p-6 flex flex-col gap-2" data-tipo="decreto" data-ano="2025" data-num="002">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <span class="font-mono text-mono-md font-semibold text-on-surface">Decreto Legislativo de exemplo nº 002/2025</span>
          <span class="font-mono text-mono-md text-on-surface-variant">10/10/2025</span>
        </div>
        <p class="font-body text-body-md text-on-surface-variant">Concede título honorífico em sessão solene no Plenário Dr. João Marcolino de Vasconcelos (registro demonstrativo).</p>
      </article>
    </div>
  </div>
</section>'''
    register(
        "legislacao", "Legislação municipal", b_leg,
        description="Lei Orgânica Municipal, Regimento Interno da Câmara de Assú e consulta a normas publicadas.",
        group="Legislação", scope="legislacao", date="2026", iso="2026-02-05",
        keywords="lei organica regimento interno legislacao normas leis municipais",
        parent="materias",
    )


def build_noticias():
    h_n = page_header_band(
        "noticias", "", "Notícias da Câmara",
        "Acompanhe comunicados oficiais, atividades do plenário, reuniões de comissões e audiências públicas.",
        action_html=f'<a href="{url("sessoes")}" class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container">Vídeos e sessões →</a>',
    )

    cards = []
    for n in data.NOTICIAS:
        target = n.get("target_route") or f"noticias/{n['slug']}"
        cards.append(f'''<article data-cat="{n['cat_key']}" data-periodo="{n['periodo']}" class="news-card portal-card flex flex-col bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden h-full">
  <img src="@@BASE@@{n['imagem']}" alt="{escape(n['alt'])}" class="w-full aspect-video object-cover border-b border-outline-variant">
  <div class="p-6 flex-1 flex flex-col justify-between gap-4">
    <div>
      <div class="flex items-center justify-between gap-2 mb-2">
        <span class="font-label text-label-md text-on-surface-variant">{escape(n['categoria'])}</span>
        <span class="font-mono text-mono-md text-on-surface-variant tabular-nums">{escape(n['data'])}</span>
      </div>
      <h2 class="font-title text-title-md text-on-surface mb-2">{escape(n['titulo'])}</h2>
      <p class="font-body text-body-sm text-on-surface-variant">{escape(n['resumo'])}</p>
    </div>
    <a href="{url(target)}" class="min-h-[44px] inline-flex items-center gap-1 font-label text-label-lg text-primary hover:underline rounded-sm self-start">Ler notícia →</a>
  </div>
</article>''')

    b_n = f'''{h_n}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-8">
    <div role="tablist" aria-label="Categorias de notícias" class="flex flex-wrap items-center gap-2">
      <button type="button" role="tab" aria-selected="true" data-tab="todas" class="news-tab min-h-[44px] px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg">Todas</button>
      <button type="button" role="tab" aria-selected="false" data-tab="plenario" class="news-tab min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-lowest text-on-surface-variant font-label text-label-lg">Plenário</button>
      <button type="button" role="tab" aria-selected="false" data-tab="comissoes" class="news-tab min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-lowest text-on-surface-variant font-label text-label-lg">Comissões</button>
      <button type="button" role="tab" aria-selected="false" data-tab="audiencias" class="news-tab min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-lowest text-on-surface-variant font-label text-label-lg">Audiências públicas</button>
      <button type="button" role="tab" aria-selected="false" data-tab="institucional" class="news-tab min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-lowest text-on-surface-variant font-label text-label-lg">Institucional</button>
    </div>

    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 grid grid-cols-1 md:grid-cols-12 gap-4 items-end">
      <div class="md:col-span-6 flex flex-col gap-1.5">
        <label for="busca-noticias" class="font-label text-label-md text-on-surface">Buscar por assunto</label>
        <input type="search" id="busca-noticias" placeholder="Ex.: arborização, sessão, comissões..." class="w-full min-h-[44px] px-3 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant text-on-surface font-body text-body-md">
      </div>
      <div class="md:col-span-4 flex flex-col gap-1.5">
        <label for="filtro-periodo" class="font-label text-label-md text-on-surface">Período</label>
        <select id="filtro-periodo" class="w-full min-h-[44px] px-3 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant text-on-surface font-body text-body-md">
          <option value="">Todos os períodos</option>
          <option value="2026-03">Março de 2026</option>
          <option value="2026-02">Fevereiro de 2026</option>
        </select>
      </div>
      <div class="md:col-span-2">
        <button type="button" id="btn-limpar-noticias" class="w-full min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low text-on-surface font-label text-label-lg">Limpar</button>
      </div>
    </div>

    <div id="estado-vazio-noticias" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-8 font-body text-body-md text-on-surface-variant">Nenhuma notícia encontrada para os filtros informados.</div>
    <div id="grade-noticias" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">{"".join(cards)}</div>
  </div>
</section>'''
    register("noticias", "Notícias da Câmara", b_n, parent="")

    # Detail pages for the 4 news articles with full copy
    for n in data.NOTICIAS[:4]:
        slug = n["slug"]
        back = f'<a href="{url("noticias")}" class="min-h-[44px] inline-flex items-center gap-1.5 font-label text-label-lg text-primary hover:underline"><span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_back</span><span>Voltar às notícias</span></a>'
        h_d = page_header_band(
            f"noticias/{slug}", "noticias", n["titulo"], n["resumo"],
            badge_text=f"{n['categoria']} · {n['data']}",
            back_html=back,
        )
        paras = "\n".join(f'<p class="font-body text-body-lg text-on-surface leading-relaxed">{escape(p)}</p>' for p in n["paragrafos"])
        b_d = f'''{h_d}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
    <article class="lg:col-span-8 bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
      <figure>
        <img src="@@BASE@@{n['imagem']}" alt="{escape(n['alt'])}" class="w-full aspect-video object-cover border-b border-outline-variant">
        <figcaption class="px-6 py-3 bg-surface-container-low border-b border-outline-variant font-body text-body-sm text-on-surface-variant flex flex-wrap justify-between gap-2">
          <span>{escape(n['alt'])}</span>
          <span class="font-mono">{escape(n['credito'])}</span>
        </figcaption>
      </figure>
      <div class="p-6 sm:p-8 max-w-[720px] flex flex-col gap-5">
        {paras}
        <div class="pt-4 border-t border-outline-variant flex flex-wrap items-center gap-3 no-print">
          <button type="button" data-copy-link class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container">
            <span class="material-symbols-outlined text-[18px]" aria-hidden="true">link</span>
            <span>Copiar link</span>
          </button>
          <button type="button" data-print-page class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container">
            <span class="material-symbols-outlined text-[18px]" aria-hidden="true">print</span>
            <span>Imprimir</span>
          </button>
        </div>
      </div>
    </article>

    <aside class="lg:col-span-4 flex flex-col gap-6">
      <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
        <h2 class="font-headline text-headline-sm text-on-surface">Documentos relacionados</h2>
        <a href="{url('materias/pl-012-2026')}" class="min-h-[44px] inline-flex items-center justify-between px-4 py-2.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container">Consultar PL 012/2026 →</a>
        <a href="{url('sessoes/12-2026')}" class="min-h-[44px] inline-flex items-center justify-between px-4 py-2.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary hover:bg-surface-container">Ver pauta de 18/03/2026 →</a>
      </div>
    </aside>
  </div>
</section>'''
        register(
            f"noticias/{slug}", n["titulo"], b_d,
            description=n["resumo"],
            group="Notícia", scope="noticias", date=n["data"], iso=n["iso"],
            badge=n["categoria"], cta="Ler notícia",
            keywords=f"{n['titulo']} {n['resumo']} {n['categoria']}",
            parent="noticias", priority=15 if slug == "arborizacao" else 10,
        )


def build_servicos_atendimento():
    h_s = page_header_band(
        "servicos", "", "Serviços ao cidadão",
        "Carta de serviços e canais públicos de atendimento da Câmara Municipal de Assú/RN, sem necessidade de login para consultas públicas.",
        action_html=f'''<form class="w-full lg:w-[400px]" role="search" onsubmit="return false;">
  <label for="input-busca-servico" class="sr-only">Qual serviço você procura?</label>
  <input id="input-busca-servico" type="search" placeholder="Qual serviço você procura?" class="min-h-[44px] w-full rounded-md border border-outline-variant bg-surface-container-lowest px-4 font-body text-body-md text-on-surface">
</form>''',
    )

    cards = [
        ("informacao", "info", "Pedir informação pelo e-SIC", "Solicite dados, documentos ou informações públicas da Câmara Municipal.", url("atendimento"), "Escolher canal do e-SIC", True),
        ("informacao", "campaign", "Enviar manifestação à Ouvidoria", "Registre elogios, sugestões, reclamações ou solicitações sobre a Casa.", url("atendimento", "?canal=ouvidoria"), "Escolher canal da Ouvidoria", True),
        ("atendimento", "groups", "Falar com um gabinete", "Consulte os contatos institucionais dos 15 vereadores.", url("vereadores"), "Ver contatos de gabinetes", False),
        ("transparencia", "calendar_today", "Consultar a agenda", "Acompanhe sessões plenárias, audiências públicas e comissões.", url("agenda"), "Abrir agenda legislativa", False),
        ("transparencia", "policy", "Acessar a transparência", "Consulte despesas, diárias, licitações, contratos e editais.", url("transparencia"), "Consultar transparência", False),
        ("atendimento", "location_on", "Planejar uma visita", f"Veja orientações de acesso ao {data.PLENARIO_NAME}.", url("a-camara", "#titulo-visite-camara"), "Ver orientações de visita", False),
    ]
    cards_html = "\n".join(
        f'''<article data-tema-card="{tema}" class="servico-card portal-card bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col justify-between gap-5">
  <div class="flex flex-col gap-3">
    <div class="w-11 h-11 rounded-md bg-surface-container-low border border-outline-variant flex items-center justify-center">
      <span class="material-symbols-outlined text-[22px] text-primary" aria-hidden="true">{ic}</span>
    </div>
    <h2 class="font-headline text-headline-sm text-on-surface">{escape(t)}</h2>
    <p class="font-body text-body-md text-on-surface-variant">{escape(d)}</p>
  </div>
  <a href="{href}" class="min-h-[44px] w-full inline-flex items-center justify-between gap-2 px-4 py-2.5 rounded-sm {'bg-primary text-on-primary' if primary else 'bg-surface-container-low border border-outline-variant text-primary'} font-label text-label-lg">{escape(cta)} →</a>
</article>'''
        for tema, ic, t, d, href, cta, primary in cards
    )

    faq_html = "\n".join(
        f'''<details class="p-5 bg-surface-container-lowest">
  <summary class="font-title text-title-md text-on-surface cursor-pointer">{escape(q)}</summary>
  <p class="font-body text-body-md text-on-surface-variant mt-2">{escape(a)}</p>
</details>'''
        for q, a in data.FAQ_CAMARA
    )

    b_s = f'''{h_s}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-8">
    <div role="tablist" aria-label="Filtrar serviços por tema" class="flex flex-wrap items-center gap-2">
      <button type="button" role="tab" aria-selected="true" data-tema="todos" class="tema-btn min-h-[44px] px-4 py-2 rounded-full bg-primary text-on-primary font-label text-label-md">Todos (6)</button>
      <button type="button" role="tab" aria-selected="false" data-tema="informacao" class="tema-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface font-label text-label-md">Informação e Ouvidoria</button>
      <button type="button" role="tab" aria-selected="false" data-tema="atendimento" class="tema-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface font-label text-label-md">Atendimento e Visitas</button>
      <button type="button" role="tab" aria-selected="false" data-tema="transparencia" class="tema-btn min-h-[44px] px-4 py-2 rounded-full bg-surface-container-lowest border border-outline-variant text-on-surface font-label text-label-md">Agenda e Transparência</button>
    </div>

    <div id="servicos-empty" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 font-body text-body-md text-on-surface-variant">Nenhum serviço encontrado para o termo informado.</div>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">{cards_html}</div>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
      <section class="lg:col-span-8 bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
        <div class="px-6 py-4 bg-surface-container-low border-b border-outline-variant">
          <h2 class="font-headline text-headline-md text-on-surface">Perguntas frequentes (acu.rn.leg.br)</h2>
        </div>
        <div class="divide-y divide-outline-variant">{faq_html}</div>
      </section>

      <aside class="lg:col-span-4 flex flex-col gap-4">
        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
          <h2 class="font-headline text-headline-sm text-on-surface">Fale conosco</h2>
          <p class="font-body text-body-sm text-on-surface-variant">{escape(data.ADDRESS)}</p>
          <p class="font-mono text-mono-md text-on-surface">Tel.: {escape(data.PHONE)} · {escape(data.EMAIL)}</p>
          {ext_link("Fale Conosco / e-SIC oficial", data.LINKS["esic"], "min-h-[44px] inline-flex items-center justify-between px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-primary")}
        </div>
        <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-2">
          <h2 class="font-headline text-headline-sm text-on-surface">Área do servidor</h2>
          <p class="font-body text-body-sm text-on-surface-variant">Acesso exclusivo de servidores ao sistema Meu Acesso (AgiliCloud).</p>
          {ext_link("Acessar Meu Acesso (AgiliCloud)", data.LINKS["servidor"], "min-h-[44px] inline-flex items-center justify-between px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface")}
        </div>
      </aside>
    </div>
  </div>
</section>'''
    register("servicos", "Serviços ao cidadão", b_s, parent="")

    # /atendimento/
    h_at = page_header_band(
        "atendimento", "servicos", "Como podemos ajudar?",
        "Escolha entre Acesso à informação (e-SIC) e Ouvidoria para consultar orientações e seguir para o canal oficial responsável.",
    )
    b_at = f'''{h_at}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-8">
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6" role="radiogroup" aria-label="Escolha entre e-SIC e Ouvidoria">
      <button type="button" id="card-esic" role="radio" aria-checked="true" class="text-left bg-surface-container-lowest border-2 border-primary rounded-md p-6 flex flex-col justify-between gap-4">
        <div class="w-full flex items-start justify-between gap-3">
          <div class="w-11 h-11 rounded-md bg-surface-container-low border border-outline-variant flex items-center justify-center"><span class="material-symbols-outlined text-[22px] text-primary" aria-hidden="true">info</span></div>
          <span id="badge-esic" class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Selecionado</span>
        </div>
        <div>
          <h2 class="font-headline text-headline-md text-on-surface">Acesso à informação (e-SIC)</h2>
          <p class="font-body text-body-md text-on-surface-variant mt-1">“Quero uma cópia de um documento”</p>
        </div>
      </button>

      <button type="button" id="card-ouvidoria" role="radio" aria-checked="false" class="text-left bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col justify-between gap-4 hover:bg-surface-container-low">
        <div class="w-full flex items-start justify-between gap-3">
          <div class="w-11 h-11 rounded-md bg-surface-container-low border border-outline-variant flex items-center justify-center"><span class="material-symbols-outlined text-[22px] text-primary" aria-hidden="true">campaign</span></div>
          <span id="badge-ouvidoria" hidden class="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Selecionado</span>
        </div>
        <div>
          <h2 class="font-headline text-headline-md text-on-surface">Ouvidoria</h2>
          <p class="font-body text-body-md text-on-surface-variant mt-1">“Quero enviar uma sugestão ou reclamação”</p>
        </div>
      </button>
    </div>

    <section id="ficha-esic" class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
      <div class="px-6 py-5 bg-surface-container-low border-b border-outline-variant flex flex-wrap items-center justify-between gap-4">
        <h2 class="font-headline text-headline-md text-on-surface">Acesso à informação (e-SIC)</h2>
        <span class="font-mono text-mono-md text-on-surface-variant">Orientação pública</span>
      </div>
      <div class="p-6 grid grid-cols-1 md:grid-cols-2 gap-6">
        <div><h3 class="font-title text-title-md text-on-surface">O que preparar</h3><p class="font-body text-body-md text-on-surface-variant mt-1">Descreva o documento, proposição ou registro público que deseja consultar.</p></div>
        <div><h3 class="font-title text-title-md text-on-surface">Como solicitar</h3><p class="font-body text-body-md text-on-surface-variant mt-1">Ao acionar o botão abaixo, você será encaminhado ao sistema oficial de e-SIC da Câmara.</p></div>
        <div><h3 class="font-title text-title-md text-on-surface">Onde acompanhar</h3><p class="font-body text-body-md text-on-surface-variant mt-1">O acompanhamento ocorre diretamente no sistema oficial de atendimento.</p></div>
        <div><h3 class="font-title text-title-md text-on-surface">Alternativa presencial</h3><p class="font-body text-body-md text-on-surface-variant mt-1">Protocolo da sede ({escape(data.SEDE_NAME)}), {escape(data.ADDRESS)} · {escape(data.HOURS)}.</p></div>
      </div>
      <div class="px-6 py-5 bg-surface-container-low border-t border-outline-variant flex flex-wrap items-center justify-between gap-4">
        <span class="font-body text-body-sm text-on-surface-variant">O atendimento continua no canal oficial responsável pelo e-SIC da Câmara.</span>
        {ext_link("Acessar o e-SIC oficial", data.LINKS["esic"], "min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg")}
      </div>
    </section>

    <section id="ficha-ouvidoria" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
      <div class="px-6 py-5 bg-surface-container-low border-b border-outline-variant flex flex-wrap items-center justify-between gap-4">
        <h2 class="font-headline text-headline-md text-on-surface">Ouvidoria da Câmara</h2>
        <span class="font-mono text-mono-md text-on-surface-variant">Orientação pública</span>
      </div>
      <div class="p-6 grid grid-cols-1 md:grid-cols-2 gap-6">
        <div><h3 class="font-title text-title-md text-on-surface">O que preparar</h3><p class="font-body text-body-md text-on-surface-variant mt-1">Organize sua sugestão, elogio, reclamação ou solicitação de atendimento.</p></div>
        <div><h3 class="font-title text-title-md text-on-surface">Como solicitar</h3><p class="font-body text-body-md text-on-surface-variant mt-1">O registro eletrônico é feito pelo canal oficial de Fale Conosco / Ouvidoria ou pelo e-mail {escape(data.EMAIL)}.</p></div>
        <div><h3 class="font-title text-title-md text-on-surface">Onde acompanhar</h3><p class="font-body text-body-md text-on-surface-variant mt-1">O retorno é realizado diretamente pelo canal institucional selecionado.</p></div>
        <div><h3 class="font-title text-title-md text-on-surface">Alternativa presencial</h3><p class="font-body text-body-md text-on-surface-variant mt-1">{escape(data.SEDE_NAME)} · {escape(data.ADDRESS)} · Tel.: {escape(data.PHONE)}.</p></div>
      </div>
      <div class="px-6 py-5 bg-surface-container-low border-t border-outline-variant flex flex-wrap items-center justify-between gap-4">
        <span class="font-body text-body-sm text-on-surface-variant">O atendimento continua no canal oficial responsável pela Ouvidoria.</span>
        {ext_link("Acessar a Ouvidoria oficial", data.LINKS["contato"], "min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg")}
      </div>
    </section>
  </div>
</section>'''
    register("atendimento", "Pedir informação (e-SIC e Ouvidoria)", b_at, parent="servicos")


def build_transparencia_editais():
    h_t = page_header_band(
        "transparencia", "", "Transparência e acesso à informação",
        "Consulte receitas, despesas, contratos, diárias, editais e documentos oficiais da Câmara Municipal de Assú.",
        action_html=ext_link("Abrir Portal da Transparência (AgiliCloud)", data.LINKS["transparencia"], "min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-lg"),
    )

    grupos = [
        ("account_balance_wallet", "Receitas e despesas", "Execução orçamentária, empenhos, liquidações, pagamentos e repasses mensais.", True, data.LINKS["despesas"], "Consultar empenhos e despesas", "receitas despesas orcamento empenhos liquidacoes pagamentos"),
        ("badge", "Pessoal e diárias", "Quadro de servidores, folha de pagamento, concessão de diárias e passagens.", True, data.LINKS["diarias"], "Consultar diárias e pessoal", "pessoal diarias servidores folha pagamento passagens"),
        ("gavel", "Licitações e contratos", "Processos licitatórios, dispensas, atas de registro de preços e contratos vigentes.", True, data.LINKS["licitacoes"], "Consultar licitações e contratos", "licitacoes contratos compras dispensas atas"),
        ("article", "Editais e publicações", "Atos oficiais, portarias, resoluções, avisos e editais publicados pela Câmara.", False, url("editais"), "Ver editais no portal", "editais publicacoes atos oficiais portarias diario oficial"),
        ("description", "Relatórios de gestão", "Relatórios da LRF (RGF), prestação de contas e documentos institucionais.", True, data.LINKS["lrf"], "Consultar publicações LRF", "relatorios gestao lrf rgf prestacao contas balanco"),
        ("account_tree", "Estrutura organizacional", "Competências administrativas, Mesa Diretora, comissões permanentes e contatos.", False, url("a-camara"), "Conhecer a estrutura", "estrutura organizacional setores mesa diretora comissoes"),
    ]
    grid_html = []
    for ic, t, desc, is_ext, href, cta, tags in grupos:
        badge = '<span class="px-2.5 py-1 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Sistema externo</span>' if is_ext else '<span class="px-2.5 py-1 rounded-sm bg-surface-container border border-outline-variant text-on-surface font-label text-label-md">Portal interno</span>'
        action = ext_link(cta, href, "min-h-[44px] inline-flex items-center justify-between gap-2 px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low hover:bg-surface-container text-primary font-label text-label-lg") if is_ext else f'<a href="{href}" class="min-h-[44px] inline-flex items-center justify-between gap-2 px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low hover:bg-surface-container text-primary font-label text-label-lg"><span>{escape(cta)}</span><span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span></a>'
        grid_html.append(f'''<article data-assunto="{tags}" class="portal-card bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col justify-between gap-5">
  <div class="flex flex-col gap-3">
    <div class="flex items-start justify-between gap-3">
      <div class="w-11 h-11 rounded-md bg-surface-container-low border border-outline-variant flex items-center justify-center"><span class="material-symbols-outlined text-[22px] text-primary" aria-hidden="true">{ic}</span></div>
      {badge}
    </div>
    <h2 class="font-headline text-headline-sm text-on-surface">{escape(t)}</h2>
    <p class="font-body text-body-md text-on-surface-variant">{escape(desc)}</p>
  </div>
  {action}
</article>''')

    b_t = f'''{h_t}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-8">
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col lg:flex-row lg:items-end justify-between gap-5">
      <div class="flex-1 max-w-[560px] flex flex-col gap-1.5">
        <label for="busca-assunto" class="font-title text-title-md text-on-surface">Buscar por assunto</label>
        <input type="search" id="busca-assunto" placeholder="Ex.: despesas, diárias, contratos, editais, relatórios..." class="w-full min-h-[44px] px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant text-on-surface font-body text-body-md">
      </div>
      {ext_link("Radar da Transparência (ATRICON)", data.LINKS["radar"], "min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface")}
    </div>

    <div id="estado-vazio-busca" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-8 flex flex-col items-start gap-3">
      <h2 class="font-headline text-headline-sm text-on-surface">Nenhum assunto encontrado para essa busca</h2>
      <button type="button" id="btn-limpar-busca" class="min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low font-label text-label-lg text-on-surface">Limpar busca</button>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">{"".join(grid_html)}</div>

    <section class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col md:flex-row md:items-center justify-between gap-6">
      <div>
        <h2 class="font-headline text-headline-md text-on-surface">Não encontrou a informação?</h2>
        <p class="font-body text-body-md text-on-surface-variant mt-1">Faça uma solicitação direta pelo Serviço de Informação ao Cidadão (e-SIC).</p>
      </div>
      <a href="{url('atendimento')}" class="min-h-[44px] inline-flex items-center gap-2 px-5 py-2.5 rounded-sm bg-primary text-on-primary font-label text-label-lg">Solicitar informação pelo e-SIC →</a>
    </section>
  </div>
</section>'''
    register("transparencia", "Transparência", b_t, parent="")

    # /editais/
    h_ed = page_header_band(
        "editais", "transparencia", "Editais e publicações",
        "Consulte editais, avisos e atos oficiais da Câmara Municipal de Assú em ordem cronológica.",
        action_html=f'<a href="{url("transparencia")}" class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-lowest font-label text-label-lg text-on-surface">← Voltar à transparência</a>',
    )
    b_ed = f'''{h_ed}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-4 items-end">
      <div class="lg:col-span-2 flex flex-col gap-1"><label for="filtro-ano" class="font-label text-label-md">Ano</label><select id="filtro-ano" class="min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-lowest px-3"><option value="">Todos</option><option value="2026">2026</option><option value="2025">2025</option></select></div>
      <div class="lg:col-span-2 flex flex-col gap-1"><label for="filtro-tipo" class="font-label text-label-md">Tipo</label><select id="filtro-tipo" class="min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-lowest px-3"><option value="">Todos</option><option value="edital">Edital</option><option value="aviso">Aviso</option><option value="portaria">Portaria</option></select></div>
      <div class="lg:col-span-3 flex flex-col gap-1"><label for="filtro-situacao" class="font-label text-label-md">Situação</label><select id="filtro-situacao" class="min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-lowest px-3"><option value="">Todas</option><option value="retificado">Retificado (exemplo)</option><option value="publicado">Publicado (exemplo)</option></select></div>
      <div class="lg:col-span-3 flex flex-col gap-1"><label for="filtro-termo" class="font-label text-label-md">Termo</label><input id="filtro-termo" type="search" placeholder="Ex.: manutenção, sede..." class="min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-lowest px-3"></div>
      <div class="lg:col-span-2"><button type="button" id="btn-limpar-filtros" class="w-full min-h-[44px] rounded-sm border border-outline-variant bg-surface-container-low font-label text-label-lg">Limpar filtros</button></div>
    </div>

    <div id="estado-vazio" hidden class="bg-surface-container-lowest border border-outline-variant rounded-md p-8 font-body text-body-md text-on-surface-variant">Nenhuma publicação encontrada para os filtros selecionados.</div>

    <div class="flex flex-col gap-4">
      <article data-ano="2026" data-tipo="edital" data-situacao="retificado" class="edital-item bg-surface-container-lowest border-2 border-primary rounded-md overflow-hidden">
        <button type="button" aria-expanded="true" aria-controls="painel-edital-01" class="edital-toggle w-full min-h-[44px] px-6 py-5 text-left flex flex-wrap items-center justify-between gap-4">
          <div>
            <div class="flex flex-wrap items-center gap-2.5 mb-1">
              <span class="font-mono text-mono-md text-on-surface-variant">12/03/2026</span>
              <span class="px-2 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-label text-label-md">Edital</span>
              <span class="px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Retificado (exemplo)</span>
            </div>
            <h2 class="font-headline text-headline-sm text-on-surface">Edital de exemplo 01/2026 · Manutenção da sede</h2>
          </div>
          <span class="inline-flex items-center gap-1.5 font-label text-label-lg text-primary"><span class="toggle-label">Recolher</span><span class="material-symbols-outlined text-[20px] toggle-icon" aria-hidden="true">expand_less</span></span>
        </button>
        <div id="painel-edital-01" class="border-t border-outline-variant bg-surface-container-low p-6 flex flex-col gap-6">
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col justify-between gap-4">
              <div><span class="font-label text-label-md text-primary uppercase">Documento original</span><h3 class="font-title text-title-md text-on-surface mt-1">Edital de exemplo 01/2026 — Texto integral</h3><p class="font-mono text-mono-md text-on-surface-variant mt-1">12/03/2026 · v1.0 · PDF</p></div>
              <a href="@@BASE@@assets/docs/edital-01-2026-original.pdf" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg self-start">Baixar PDF</a>
            </div>
            <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-5 flex flex-col justify-between gap-4">
              <div><span class="font-label text-label-md text-primary uppercase">Retificações</span><h3 class="font-title text-title-md text-on-surface mt-1">Retificação nº 01 — Ajuste redacional</h3><p class="font-mono text-mono-md text-on-surface-variant mt-1">16/03/2026 · v1.1 · PDF</p></div>
              <a href="@@BASE@@assets/docs/edital-01-2026-retificacao-01.pdf" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low font-label text-label-lg text-primary self-start">Baixar PDF</a>
            </div>
          </div>
          <div class="pt-4 border-t border-outline-variant flex flex-wrap items-center justify-between gap-4">
            <span class="font-body text-body-sm text-on-surface-variant">Licitações e contratos oficiais em sistema externo da Câmara.</span>
            {ext_link("Consultar licitações oficiais (AgiliCloud)", data.LINKS["licitacoes"], "min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-surface-container-lowest border border-outline-variant font-label text-label-md text-primary")}
          </div>
        </div>
      </article>

      <article data-ano="2026" data-tipo="aviso" data-situacao="publicado" class="edital-item bg-surface-container-lowest border border-outline-variant rounded-md overflow-hidden">
        <button type="button" aria-expanded="false" aria-controls="painel-aviso-04" class="edital-toggle w-full min-h-[44px] px-6 py-5 text-left flex flex-wrap items-center justify-between gap-4">
          <div>
            <div class="flex flex-wrap items-center gap-2.5 mb-1">
              <span class="font-mono text-mono-md text-on-surface-variant">04/03/2026</span>
              <span class="px-2 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-label text-label-md">Aviso</span>
              <span class="px-2.5 py-0.5 rounded-sm bg-surface-container font-label text-label-md">Publicado (exemplo)</span>
            </div>
            <h2 class="font-headline text-headline-sm text-on-surface">Aviso de exemplo 04/2026 · Convocação de audiência pública</h2>
          </div>
          <span class="inline-flex items-center gap-1.5 font-label text-label-lg text-primary"><span class="toggle-label">Ver documentos</span><span class="material-symbols-outlined text-[20px] toggle-icon" aria-hidden="true">expand_more</span></span>
        </button>
        <div id="painel-aviso-04" hidden class="border-t border-outline-variant bg-surface-container-low p-6">
          <a href="@@BASE@@assets/docs/pauta-12-sessao-ordinaria-2026.pdf" target="_blank" rel="noopener noreferrer" class="min-h-[44px] inline-flex items-center gap-2 px-4 py-2 rounded-sm bg-primary text-on-primary font-label text-label-lg">Baixar PDF demonstrativo</a>
        </div>
      </article>
    </div>
  </div>
</section>'''
    register("editais", "Editais e publicações", b_ed, parent="transparencia")


def build_acessibilidade_e_mapa():
    h_ac = page_header_band(
        "acessibilidade", "", "Acessibilidade",
        "Recursos de contraste, ampliação de texto e navegação por teclado disponíveis em todas as páginas do portal.",
    )
    b_ac = f'''{h_ac}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
    <div class="lg:col-span-7 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-5">
      <h2 class="font-headline text-headline-md text-on-surface">Controles visuais imediatos</h2>
      <p class="font-body text-body-md text-on-surface-variant">As opções selecionadas ficam salvas no navegador e podem ser desativadas a qualquer momento.</p>
      <div class="flex flex-wrap items-center gap-3">
        <button type="button" data-contrast-toggle aria-pressed="false" class="min-h-[44px] px-5 py-2.5 rounded-sm bg-primary text-on-primary font-label text-label-lg">
          <span data-contrast-label>Alto contraste</span>
        </button>
        <button type="button" data-theme-toggle aria-pressed="false" class="min-h-[44px] px-4 py-2.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-lg text-on-surface">
          <span data-theme-label>Modo escuro</span>
        </button>
      </div>
      <div class="flex flex-wrap items-center gap-2 pt-3 border-t border-outline-variant">
        <span class="font-label text-label-md text-on-surface-variant mr-2">Tamanho da fonte:</span>
        <button type="button" data-font-size="md" data-font-size-card aria-pressed="true" class="min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low text-on-surface font-label text-label-md">Padrão (A)</button>
        <button type="button" data-font-size="lg" data-font-size-card aria-pressed="false" class="min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low text-on-surface font-label text-label-md">Grande (A+)</button>
        <button type="button" data-font-size="xl" data-font-size-card aria-pressed="false" class="min-h-[44px] px-4 py-2 rounded-sm border border-outline-variant bg-surface-container-low text-on-surface font-label text-label-md">Ampliado (A++)</button>
      </div>
      <div class="pt-3 border-t border-outline-variant">
        <p id="acessibilidade-status" data-inline-status role="status" aria-live="polite" aria-atomic="true" class="min-h-[2.75rem] px-3.5 py-2.5 rounded-sm bg-surface-container-low border border-outline-variant font-body text-body-sm text-on-surface flex items-center">
          Preferências atuais: tema claro, texto padrão (A).
        </p>
      </div>
    </div>

    <div class="lg:col-span-5 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-3">
      <h2 class="font-headline text-headline-sm text-on-surface">Navegação por teclado e atalhos</h2>
      <ul class="flex flex-col gap-2 font-body text-body-sm text-on-surface-variant">
        <li><strong>Tab / Shift + Tab:</strong> percorre links, campos e botões com foco visível de 3 px.</li>
        <li><strong>Pular para o conteúdo:</strong> primeiro link focalizável no topo de cada página.</li>
        <li><strong>Esc:</strong> fecha menus abertos e o painel de navegação móvel, restaurando o foco.</li>
      </ul>
    </div>
  </div>
</section>'''
    register("acessibilidade", "Acessibilidade", b_ac, parent="")

    h_mp = page_header_band(
        "mapa-do-prototipo", "", "Mapa do site e percursos",
        "Acesso direto a todas as telas geradas para este protótipo visual da Câmara Municipal de Assú/RN.",
    )
    public_items = "\n".join(
        f'<li class="py-2.5 flex flex-wrap items-center justify-between gap-2"><a href="{url(p)}" class="font-label text-label-lg text-primary hover:underline">{escape(t)}</a><span class="font-mono text-mono-md text-on-surface-variant break-all">/{escape(p)}</span></li>'
        for p, (t, _, _, layout) in PAGES.items() if layout == "public"
    )
    panel_items = "\n".join(
        f'<li class="py-2.5 flex flex-wrap items-center justify-between gap-2"><a href="{url(p)}" class="font-label text-label-lg text-primary hover:underline">{escape(t)}</a><span class="font-mono text-mono-md text-on-surface-variant break-all">/{escape(p)}</span></li>'
        for p, (t, _, _, layout) in PAGES.items() if layout != "public"
    )
    public_count = sum(1 for _, (_, _, _, layout) in PAGES.items() if layout == "public") + 1
    panel_count = sum(1 for _, (_, _, _, layout) in PAGES.items() if layout != "public")
    b_mp = f'''{h_mp}
<section class="bg-surface-container-low py-10">
  <div class="portal-container px-4 sm:px-6 lg:px-8 flex flex-col gap-6">
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6">
      <h2 class="font-headline text-headline-md text-on-surface mb-4">Portal público ({public_count} rotas)</h2>
      <ul class="divide-y divide-outline-variant">{public_items}</ul>
    </div>
    <div class="bg-surface-container-lowest border border-outline-variant rounded-md p-6">
      <h2 class="font-headline text-headline-md text-on-surface mb-4">Painel de controle da equipe ({panel_count} telas)</h2>
      <ul class="divide-y divide-outline-variant">{panel_items}</ul>
    </div>
  </div>
</section>'''
    register("mapa-do-prototipo", "Mapa do site", b_mp, parent="")


def document(title, inner_html, base, noindex=False):
    rendered = inner_html.replace("@@BASE@@", base)
    robots = '\n  <meta name="robots" content="noindex,nofollow">' if noindex else ""
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">{robots}
  <title>{escape(title)} · Câmara Municipal de Assú/RN</title>
  <link rel="icon" type="image/png" href="{base}assets/img/brasao-assu.png">
  {TAILWIND_BLOCK}
  <link href="https://fonts.googleapis.com/css2?family=Google+Sans:wght@400;500;600;700&amp;family=Source+Code+Pro:wght@500&amp;display=swap" rel="stylesheet">
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=block" rel="stylesheet">
  <link rel="stylesheet" href="{base}assets/portal.css">
</head>
<body data-base="{base}" class="bg-surface text-on-surface font-body antialiased min-h-screen flex flex-col">
  <a href="#conteudo-principal" class="skip-link">Pular para o conteúdo principal</a>
  {rendered}
  <div class="toast" role="status" aria-live="polite"></div>
  <script src="{base}assets/search-index.js"></script>
  <script src="{base}assets/portal.js"></script>
</body>
</html>'''


def build():
    build_home()
    build_busca()
    build_a_camara()
    build_mesa_diretora()
    build_vereadores()
    build_comissoes()
    build_agenda()
    build_sessoes()
    build_materias_e_legislacao()
    build_noticias()
    build_servicos_atendimento()
    build_transparencia_editais()
    panel.register_panel_pages(register, url)
    build_acessibilidade_e_mapa()

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    (OUT / "assets" / "search-index.js").write_text(
        "window.portalIndex = " + json.dumps(PUBLIC_INDEX, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    manifest = {}
    for path, (title, body, _, layout) in PAGES.items():
        path_dir = OUT / path if path else OUT
        path_dir.mkdir(parents=True, exist_ok=True)
        base = posixpath.relpath(".", path or ".") + "/"
        if layout == "public":
            inner = f"{public_header(path)}\n<main id=\"conteudo-principal\" class=\"flex-1\">\n{body}\n</main>\n{public_footer()}"
            html_out = document(title, inner, base, noindex=False)
        else:
            html_out = document(title, body, base, noindex=True)
        (path_dir / "index.html").write_text(html_out, encoding="utf-8")
        manifest[path or "."] = title

    (OUT / "404.html").write_text(f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Página indisponível · Câmara Municipal de Assú/RN</title>
  {TAILWIND_BLOCK}
  <link href="https://fonts.googleapis.com/css2?family=Google+Sans:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="./assets/portal.css">
</head>
<body class="bg-surface text-on-surface font-body antialiased min-h-screen flex items-center justify-center p-6">
  <main class="max-w-lg w-full bg-surface-container-lowest border border-outline-variant rounded-md p-8 flex flex-col gap-4">
    <span class="self-start px-2.5 py-0.5 rounded-sm bg-secondary-container text-on-secondary-container font-label text-label-md">Erro 404</span>
    <h1 class="font-headline text-headline-lg text-on-surface">Página indisponível</h1>
    <p class="font-body text-body-md text-on-surface-variant">Confira o endereço digitado ou volte à página inicial do protótipo da Câmara Municipal de Assú/RN.</p>
    <a id="inicio" href="./" class="self-start px-5 py-2.5 rounded-md bg-primary text-on-primary font-label text-label-lg">Voltar à página inicial</a>
  </main>
  <script>
    if (location.hostname.endsWith(".github.io")) {{
      const parts = location.pathname.split("/").filter(Boolean);
      const project = parts[0];
      document.getElementById("inicio").href = project ? "/" + project + "/" : "/";
    }}
  </script>
</body>
</html>''', encoding="utf-8")
    (OUT / ".nojekyll").touch()
    (OUT / "rotas.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(PAGES)} páginas e uma tela 404 geradas em dist/.")


if __name__ == "__main__":
    build()
