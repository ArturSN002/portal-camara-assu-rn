"""Gerador e normalizador das 23 telas do Painel de Controle da Câmara Municipal de Assú/RN."""
from html import escape
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
STITCH_PAINEL_DIR = ROOT / "referencias" / "stitch-painel"

# Ordem e metadados das 23 telas (rota, pasta Stitch, título, rota pai, layout, item ativo sidebar, perfil)
PANEL_SPECS = [
    ("painel/acesso", "acesso_da_equipe_c_mara_municipal_de_ass_rn", "Acesso da equipe", "", "panel-login", "", ""),
    ("painel", "painel_da_c_mara_c_mara_municipal_de_ass_rn", "Painel da Câmara — Início", "", "panel", "inicio", "Secretaria Legislativa"),
    ("painel/agenda", "agenda_da_equipe_c_mara_municipal_de_ass_rn", "Agenda da equipe", "painel", "panel", "agenda", "Secretaria Legislativa"),
    ("painel/agenda/nova-sessao", "cadastrar_sess_o_c_mara_municipal_de_ass_rn", "Cadastrar sessão", "painel/agenda", "panel", "agenda", "Secretaria Legislativa"),
    ("painel/agenda/pauta-12-2026", "continuar_para_pauta_12_sess_o_ordin_ria_c_mara_municipal_de_ass_rn", "12ª Sessão Ordinária — Montagem da pauta", "painel/agenda", "panel", "agenda", "Secretaria Legislativa"),
    ("painel/agenda/gerenciar-12-2026", "gerenciar_sess_o_12_sess_o_ordin_ria_c_mara_municipal_de_ass_rn", "Gerenciar 12ª Sessão Ordinária", "painel/agenda", "panel", "agenda", "Secretaria Legislativa"),
    ("painel/agenda/outro-evento", "outro_evento_c_mara_municipal_de_ass_rn", "Outro evento", "painel/agenda", "panel", "agenda", "Secretaria Legislativa"),
    ("painel/agenda/remarcar-audiencia", "remarcar_evento_audi_ncia_de_mobilidade_c_mara_municipal_de_ass_rn", "Remarcar — Audiência Pública de Mobilidade", "painel/agenda", "panel", "agenda", "Secretaria Legislativa"),
    ("painel/materias", "mat_rias_legislativas_painel_c_mara_municipal_de_ass_rn", "Matérias legislativas — Painel", "painel", "panel", "materias", "Secretaria Legislativa"),
    ("painel/materias/nova", "cadastrar_mat_ria_c_mara_municipal_de_ass_rn", "Cadastrar matéria", "painel/materias", "panel", "materias", "Secretaria Legislativa"),
    ("painel/materias/pl-012-2026", "incluir_movimenta_o_pl_012_2026_c_mara_municipal_de_ass_rn", "PL 012/2026 — Movimentação", "painel/materias", "panel", "materias", "Secretaria Legislativa"),
    ("painel/noticias", "escrever_not_cia_c_mara_municipal_de_ass_rn", "Escrever notícia institucional", "painel", "panel", "noticias", "Assessoria de Comunicação"),
    ("painel/revisao", "caixa_de_revis_o_editorial_c_mara_municipal_de_ass_rn", "Caixa de revisão editorial", "painel", "panel", "revisao", "Revisão Editorial"),
    ("painel/revisao/sessao-mobile", "revis_o_de_sess_o_mobile_12_sess_o_ordin_ria_c_mara_municipal_de_ass_rn", "Revisão de sessão (Mobile) — 12ª Sessão Ordinária", "painel/revisao", "panel", "revisao", "Revisão Editorial"),
    ("painel/revisao/publicar-pl-012", "vers_o_aprovada_pl_012_2026_c_mara_municipal_de_ass_rn", "Prévia final e publicação — PL 012/2026", "painel/revisao", "panel", "revisao", "Revisão Editorial"),
    ("painel/revisao/falha-pl-012", "retorno_de_publica_o_falha_na_vers_o_2_do_pl_012_2026_c_mara_municipal_de_ass_rn", "Retorno de publicação — PL 012/2026 (Versão 2)", "painel/revisao", "panel", "revisao", "Revisão Editorial"),
    ("painel/revisao/sucesso-pl-012", "sucesso_ap_s_verifica_o_vers_o_2_publicada_c_mara_municipal_de_ass_rn", "Versão 2 publicada — PL 012/2026", "painel/revisao", "panel", "revisao", "Revisão Editorial"),
    ("painel/editais", "editais_painel_edital_01_2026_c_mara_municipal_de_ass_rn", "Editais — Edital 01/2026", "painel", "panel", "editais", "Secretaria Legislativa"),
    ("painel/arquivos", "selecionar_documento_biblioteca_de_arquivos_c_mara_municipal_de_ass_rn", "Biblioteca compartilhada de arquivos", "painel", "panel", "arquivos", "Secretaria Legislativa"),
    ("painel/a-camara", "a_c_mara_composi_o_da_c_mara_c_mara_municipal_de_ass_rn", "Composição da Câmara", "painel", "panel", "a-camara", "Secretaria Legislativa"),
    ("painel/servicos", "servi_os_e_p_ginas_pedir_informa_o_pelo_e_sic_c_mara_municipal_de_ass_rn", "Serviços e páginas institucionais", "painel", "panel", "servicos", "Secretaria Legislativa"),
    ("painel/equipe", "administra_o_equipe_e_permiss_es_c_mara_municipal_de_ass_rn", "Equipe e permissões da Câmara", "painel", "panel", "equipe", "Administração"),
    ("painel/historico", "administra_o_hist_rico_de_vers_es_c_mara_municipal_de_ass_rn", "Histórico de versões", "painel", "panel", "historico", "Administração"),
]

STITCH_LINK_ROUTES = {
    "../camara-assu-acesso-equipe/CamaraAssuAcessoEquipe.html": "painel/acesso",
    "../camara-assu-arquivos/CamaraAssuArquivos.html": "painel/arquivos",
    "../camara-assu-escrever-noticia/CamaraAssuEscreverNoticia.html": "painel/noticias",
    "../camara-assu-incluir-movimentacao/CamaraAssuIncluirMovimentacao.html": "painel/materias/pl-012-2026",
    "../camara-assu-materia-pl012-mobile/CamaraAssuMateriaPL012Mobile.html": "materias/pl-012-2026",
    "../camara-assu-materia-pl012/CamaraAssuMateriaPL012.html": "materias/pl-012-2026",
    "../camara-assu-noticia-arborizacao/CamaraAssuNoticiaArborizacao.html": "noticias/arborizacao",
    "../camara-assu-painel-agenda/CamaraAssuPainelAgenda.html": "painel/agenda",
    "../camara-assu-painel-camara/CamaraAssuPainelCamara.html": "painel/a-camara",
    "../camara-assu-painel-editais/CamaraAssuPainelEditais.html": "painel/editais",
    "../camara-assu-painel-equipe/CamaraAssuPainelEquipe.html": "painel/equipe",
    "../camara-assu-painel-historico/CamaraAssuPainelHistorico.html": "painel/historico",
    "../camara-assu-painel-materias/CamaraAssuPainelMaterias.html": "painel/materias",
    "../camara-assu-painel-servicos/CamaraAssuPainelServicos.html": "painel/servicos",
    "../camara-assu-painel/CamaraAssuPainel.html": "painel",
    "../camara-assu-pauta-sessao/CamaraAssuPautaSessao.html": "sessoes/12-2026",
    "../camara-assu-pedir-informacao/CamaraAssuPedirInformacao.html": "atendimento",
    "../camara-assu-portal/CamaraAssuPortal.html": "",
    "../camara-assu-revisao/CamaraAssuRevisao.html": "painel/revisao",
    "../camara-assu-sessao-encerrada/CamaraAssuSessaoEncerrada.html": "sessoes/12-2026/arquivo",
    "../camara-assu-versao-aprovada/CamaraAssuVersaoAprovada.html": "painel/revisao/publicar-pl-012",
}

SIDEBAR_PRIMARY = [
    ("inicio", "Início", "painel", "home", None),
    ("agenda", "Agenda", "painel/agenda", "event", None),
    ("materias", "Matérias", "painel/materias", "gavel", None),
    ("noticias", "Notícias", "painel/noticias", "newspaper", None),
    ("revisao", "Revisão", "painel/revisao", "fact_check", "3"),
    ("editais", "Editais", "painel/editais", "description", None),
    ("arquivos", "Arquivos", "painel/arquivos", "folder", None),
    ("a-camara", "A Câmara", "painel/a-camara", "account_balance", None),
    ("servicos", "Serviços", "painel/servicos", "grid_view", None),
]

SIDEBAR_ADMIN = [
    ("equipe", "Equipe", "painel/equipe", "group"),
    ("historico", "Histórico", "painel/historico", "history"),
]

# Ações internas de botões que levam a outras telas do painel
BUTTON_NAV_BY_ROUTE = {
    "painel": {
        "Cadastrar sessão": "painel/agenda/nova-sessao",
        "Nova matéria legislativa": "painel/materias/nova",
        "Escrever notícia": "painel/noticias",
        "Montar pauta": "painel/agenda/pauta-12-2026",
        "Editar sessão": "painel/agenda/gerenciar-12-2026",
        "Conferir": "painel/revisao",
        "Revisar": "painel/revisao",
    },
    "painel/agenda": {
        "Outro evento": "painel/agenda/outro-evento",
        "Nova sessão": "painel/agenda/nova-sessao",
        "Remarcar": "painel/agenda/remarcar-audiencia",
        "Editar": "painel/agenda/pauta-12-2026",
    },
    "painel/agenda/nova-sessao": {
        "Continuar para pauta": "painel/agenda/pauta-12-2026",
    },
    "painel/materias": {
        "Cadastrar matéria": "painel/materias/nova",
        "Editar": "painel/materias/pl-012-2026",
        "Incluir movimentação": "painel/materias/pl-012-2026",
        "Consultar versões": "painel/historico",
    },
    "painel/agenda/pauta-12-2026": {
        "Enviar para revisão": "painel/revisao",
    },
    "painel/agenda/outro-evento": {
        "Visualizar": "painel/agenda",
    },
    "painel/revisao/publicar-pl-012": {
        "__row_shortcut__": True,
    },
}


def demo_banner(url_fn):
    return f'''<div class="demo-banner" role="region" aria-label="Barra de acessibilidade e aviso do protótipo">
  <div class="demo-banner-inner">
    <div class="flex flex-wrap items-center gap-2">
      <span class="font-mono font-semibold">Painel administrativo · Protótipo</span>
      <span class="hidden sm:inline opacity-80">· Câmara Municipal de Assú/RN</span>
      <span data-contrast-status hidden class="px-2 py-0.5 rounded-sm bg-primary text-on-primary font-label text-label-sm">Alto contraste ativo</span>
    </div>
    <div class="demo-banner-links">
      <a href="{url_fn('acessibilidade')}">Acessibilidade</a>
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
      <a href="{url_fn('mapa-do-prototipo')}">Mapa do site</a>
      <a href="{url_fn('')}">Portal público</a>
    </div>
  </div>
</div>'''


def panel_login_shell(main_html, script_html, url_fn):
    extra = f'''
      <div class="text-center">
        <a href="{url_fn('painel')}" class="min-h-[44px] inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-sm font-label text-label-md text-primary hover:underline">
          <span>Acessar painel diretamente (demonstração)</span>
          <span class="material-symbols-outlined text-[16px]" aria-hidden="true">arrow_forward</span>
        </a>
      </div>'''
    if "</form>" in main_html:
        main_html = main_html.replace("</form>", f"</form>{extra}", 1)

    return f'''{demo_banner(url_fn)}
<div class="flex-1 flex flex-col justify-between bg-surface">
  <header class="bg-surface-container-lowest border-b border-outline-variant">
    <div class="portal-container px-4 sm:px-8 py-4 flex flex-wrap items-center justify-between gap-3">
      <a href="{url_fn('')}" class="flex items-center gap-3 min-w-0">
        <div class="w-10 h-10 rounded-md bg-surface-container-low border border-outline-variant p-1 flex items-center justify-center shrink-0">
          <img src="@@BASE@@assets/img/brasao-assu.png" alt="Brasão Oficial da Câmara Municipal de Assú/RN" class="w-full h-full object-contain">
        </div>
        <div class="flex flex-col min-w-0">
          <span class="font-headline text-title-md sm:text-headline-sm text-on-surface leading-tight break-words">Câmara Municipal de Assú/RN</span>
          <span class="font-body text-body-sm text-on-surface-variant leading-tight break-words">Poder Legislativo · Área administrativa</span>
        </div>
      </a>
      <div class="flex items-center gap-2.5 flex-wrap">
        <span class="px-2.5 py-1 rounded-sm bg-surface-container border border-outline-variant font-mono text-mono-md text-on-surface-variant">Ambiente de demonstração</span>
        <a href="{url_fn('')}" class="min-h-[44px] inline-flex items-center gap-2 px-3.5 py-2 rounded-md bg-surface-container-lowest border border-outline-variant text-on-surface hover:bg-surface-container-low font-label text-label-md">
          <span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_back</span>
          <span>Voltar ao portal público</span>
        </a>
      </div>
    </div>
  </header>

  <main id="conteudo-principal" class="flex-1 flex items-center justify-center px-4 sm:px-8 py-8 sm:py-12">
    {main_html}
  </main>

  <footer class="portal-footer">
    <div class="portal-container px-4 sm:px-8 py-5 flex flex-wrap items-center justify-between gap-4 font-body text-body-sm portal-footer-muted">
      <span>© 2026 Câmara Municipal de Assú/RN · Poder Legislativo.</span>
      <span class="font-mono text-mono-md">Ambiente de demonstração · Dados de exemplo</span>
    </div>
  </footer>
</div>
{script_html}'''


def panel_shell(route, active_nav, profile_label, main_html, script_html, url_fn):
    nav_links = []
    drawer_links = []
    for key, lbl, target, icon, badge in SIDEBAR_PRIMARY:
        active = key == active_nav
        cls = (
            "min-h-[44px] flex items-center justify-between gap-2 px-3 py-2 rounded-md bg-secondary-container text-on-secondary-container font-label text-label-lg"
            if active
            else "min-h-[44px] flex items-center justify-between gap-2 px-3 py-2 rounded-md font-label text-label-lg text-on-surface hover:bg-surface-container-low"
        )
        aria = ' aria-current="page"' if active else ""
        ic_cls = "" if active else " text-on-surface-variant"
        badge_html = f'<span class="px-1.5 py-0.5 rounded-sm bg-surface-container text-on-surface-variant font-mono text-mono-md tabular-nums">{badge}</span>' if badge else ""
        item_html = (
            f'<a href="{url_fn(target)}"{aria} class="{cls}">'
            f'<span class="flex items-center gap-2.5"><span class="material-symbols-outlined text-[18px]{ic_cls}" aria-hidden="true">{icon}</span><span>{escape(lbl)}</span></span>'
            f'{badge_html}</a>'
        )
        nav_links.append(item_html)
        drawer_links.append(item_html)

    admin_links = []
    for key, lbl, target, icon in SIDEBAR_ADMIN:
        active = key == active_nav
        cls = (
            "min-h-[44px] flex items-center gap-2.5 px-3 py-2 rounded-md bg-secondary-container text-on-secondary-container font-label text-label-lg"
            if active
            else "min-h-[44px] flex items-center gap-2.5 px-3 py-2 rounded-md font-label text-label-lg text-on-surface hover:bg-surface-container-low"
        )
        aria = ' aria-current="page"' if active else ""
        ic_cls = "" if active else " text-on-surface-variant"
        admin_links.append(
            f'<a href="{url_fn(target)}"{aria} class="{cls}"><span class="material-symbols-outlined text-[18px]{ic_cls}" aria-hidden="true">{icon}</span><span>{escape(lbl)}</span></a>'
        )

    admin_group_html = f'''<div class="pt-3 mt-2 border-t border-outline-variant flex flex-col gap-1">
  <span class="px-3 py-1 font-label text-label-md text-on-surface-variant uppercase">Administração</span>
  {"".join(admin_links)}
</div>'''

    extra_links = ""
    if route == "painel/revisao":
        extra_links = f'''<div class="bg-surface-container-lowest border border-outline-variant rounded-md p-4 flex flex-wrap items-center gap-2.5">
  <span class="font-label text-label-md text-on-surface-variant mr-1">Fluxos desta revisão:</span>
  <a href="{url_fn('painel/revisao/sessao-mobile')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-primary hover:bg-surface-container">Revisão mobile (12ª Sessão)</a>
  <a href="{url_fn('painel/revisao/publicar-pl-012')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-primary hover:bg-surface-container">Prévia e publicação (PL 012/2026)</a>
  <a href="{url_fn('painel/revisao/falha-pl-012')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container">Retorno de falha (v2)</a>
  <a href="{url_fn('painel/revisao/sucesso-pl-012')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container">Versão 2 publicada</a>
</div>'''
    elif route == "painel/revisao/publicar-pl-012":
        extra_links = f'''<div class="bg-surface-container-lowest border border-outline-variant rounded-md p-4 flex flex-wrap items-center gap-2.5">
  <span class="font-label text-label-md text-on-surface-variant mr-1">Resultados simulados da publicação:</span>
  <a href="{url_fn('painel/revisao/sucesso-pl-012')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-md">Simular confirmação (Versão 2 publicada)</a>
  <a href="{url_fn('painel/revisao/falha-pl-012')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-surface-container-low border border-outline-variant font-label text-label-md text-on-surface hover:bg-surface-container">Simular falha na verificação</a>
</div>'''
    elif route == "painel/revisao/falha-pl-012":
        extra_links = f'''<div class="bg-surface-container-lowest border border-outline-variant rounded-md p-4 flex flex-wrap items-center gap-2.5">
  <span class="font-label text-label-md text-on-surface-variant mr-1">Após nova verificação bem-sucedida:</span>
  <a href="{url_fn('painel/revisao/sucesso-pl-012')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-1.5 rounded-sm bg-primary text-on-primary hover:bg-primary-container font-label text-label-md">Abrir tela de versão 2 publicada</a>
</div>'''

    if extra_links:
        main_html = f"{main_html}\n{extra_links}"

    if route == "painel/revisao/sessao-mobile":
        main_html = f'<div class="w-full max-w-[440px] mx-auto flex flex-col gap-4">{main_html}</div>'

    return f'''{demo_banner(url_fn)}
<header class="bg-surface-container-lowest border-b border-outline-variant sticky top-0 z-30">
  <div data-header-row class="portal-header-row px-3 sm:px-6 py-3 flex items-center justify-between gap-2 sm:gap-4">
    <a href="{url_fn('painel')}" data-header-brand class="flex items-center gap-2.5 sm:gap-3 min-w-0 shrink lg:shrink-0 rounded-md">
      <img src="@@BASE@@assets/img/brasao-assu.png" alt="Brasão Oficial da Câmara Municipal de Assú/RN" class="w-9 h-9 sm:w-10 sm:h-10 object-contain shrink-0">
      <div class="flex flex-col min-w-0">
        <div class="flex items-center gap-2 flex-wrap">
          <span class="font-headline text-title-md sm:text-headline-sm text-on-surface leading-tight break-words">Painel da Câmara</span>
          <span class="hidden sm:inline-block px-2 py-0.5 rounded-sm bg-surface-container border border-outline-variant font-mono text-mono-md text-on-surface-variant">Demonstração</span>
        </div>
        <span class="font-body text-body-sm text-on-surface-variant leading-tight break-words">Câmara Municipal de Assú/RN · Poder Legislativo</span>
      </div>
    </a>

    <div class="portal-desktop-nav hidden lg:flex items-center gap-2.5 shrink-0">
      <div class="min-h-[44px] inline-flex items-center gap-2 px-3 py-1.5 rounded-md bg-surface-container-low border border-outline-variant">
        <span class="material-symbols-outlined text-[18px] text-primary" aria-hidden="true">badge</span>
        <div class="flex flex-col">
          <span class="font-label text-label-sm text-on-surface-variant leading-none">Perfil ativo</span>
          <span class="font-label text-label-md text-on-surface leading-tight">{escape(profile_label)}</span>
        </div>
      </div>
      <a href="{url_fn('painel/acesso')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 rounded-md bg-surface-container-lowest border border-outline-variant text-on-surface hover:bg-surface-container-low font-label text-label-md whitespace-nowrap">
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">swap_horiz</span>
        <span>Trocar conta</span>
      </a>
      <a href="{url_fn('')}" class="min-h-[44px] inline-flex items-center gap-1.5 px-3 py-2 rounded-md bg-surface-container-low border border-outline-variant text-on-surface hover:bg-surface-container font-label text-label-md whitespace-nowrap">
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">public</span>
        <span>Ver portal</span>
      </a>
    </div>

    <div class="portal-mobile-trigger flex lg:hidden items-center gap-2 shrink-0">
      <button type="button" id="btn-panel-menu" aria-expanded="false" aria-controls="panel-sidebar-drawer" aria-label="Abrir menu do painel" class="min-h-[44px] inline-flex items-center gap-1.5 px-2.5 sm:px-3 py-2 rounded-md bg-surface-container-lowest border border-outline-variant text-on-surface font-label text-label-md shrink-0 whitespace-nowrap">
        <span class="material-symbols-outlined text-[20px]" aria-hidden="true">menu</span>
        <span>Menu</span>
      </button>
    </div>
  </div>

  <div id="panel-sidebar-backdrop" hidden class="fixed inset-0 z-40 bg-inverse-surface/50"></div>
  <nav id="panel-sidebar-drawer" aria-label="Menu do painel" hidden class="fixed top-0 right-0 z-50 w-[320px] max-w-full h-screen bg-surface-container-lowest border-l border-outline-variant px-4 py-5 flex flex-col gap-2 overflow-y-auto shadow-xl">
    <div class="flex items-center justify-between pb-3 border-b border-outline-variant">
      <div class="flex flex-col">
        <span class="font-headline text-headline-sm text-on-surface">Painel da Câmara</span>
        <span class="font-label text-label-sm text-on-surface-variant">Perfil: {escape(profile_label)}</span>
      </div>
      <button type="button" id="btn-close-panel-menu" class="min-h-[44px] inline-flex items-center gap-1 px-3 py-1.5 rounded-sm border border-outline-variant bg-surface-container-low text-on-surface font-label text-label-md">
        <span>Fechar</span>
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">close</span>
      </button>
    </div>
    {"".join(drawer_links)}
    {admin_group_html}
    <div class="pt-3 mt-2 border-t border-outline-variant flex flex-col gap-2">
      <a href="{url_fn('painel/acesso')}" class="min-h-[44px] flex items-center gap-2 px-3 py-2 rounded-md border border-outline-variant bg-surface-container-low font-label text-label-md text-on-surface">
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">swap_horiz</span>
        <span>Trocar conta</span>
      </a>
      <a href="{url_fn('')}" class="min-h-[44px] flex items-center gap-2 px-3 py-2 rounded-md bg-primary text-on-primary font-label text-label-md">
        <span class="material-symbols-outlined text-[18px]" aria-hidden="true">public</span>
        <span>Ver portal público</span>
      </a>
    </div>
  </nav>
</header>

<div class="flex-1 flex flex-col lg:flex-row">
  <aside class="portal-desktop-nav hidden lg:block lg:w-[232px] bg-surface-container-lowest border-r border-outline-variant p-3 shrink-0">
    <nav aria-label="Navegação do painel" class="flex flex-col gap-1">
      {"".join(nav_links)}
      {admin_group_html}
    </nav>
  </aside>

  <main id="conteudo-principal" class="flex-1 p-4 sm:p-6 lg:p-8 flex flex-col gap-6 min-w-0">
    {main_html}
  </main>
</div>

<footer class="portal-footer">
  <div class="px-4 sm:px-6 py-4 flex flex-wrap items-center justify-between gap-4 font-body text-body-sm portal-footer-muted">
    <span>© 2026 Câmara Municipal de Assú/RN · Painel Administrativo (Protótipo).</span>
    <span class="font-mono text-mono-md">Sem autenticação real · Dados de exemplo</span>
  </div>
</footer>
{script_html}'''


def _replace_names_and_assets(folder, html):
    # Imagens externas -> ativos locais reais
    def img_repl(match):
        tag = match.group(0)
        if "Árvores" in tag or "Prévia da imagem" in tag:
            return re.sub(r'src="https://lh3\.googleusercontent\.com/[^"]+"', 'src="@@BASE@@assets/img/arborizacao-assu.jpg"', tag)
        return re.sub(r'src="https://lh3\.googleusercontent\.com/[^"]+"', 'src="@@BASE@@assets/img/brasao-assu.png"', tag)

    html = re.sub(r'<img[^>]+https://lh3\.googleusercontent\.com/[^>]+>', img_repl, html)

    if folder == "a_c_mara_composi_o_da_c_mara_c_mara_municipal_de_ass_rn":
        repls = [
            ("(dados fictícios)", "(Legislatura oficial · demonstração)"),
            ("Partido (fictício)", "Partido"),
            ("gabinete.exemplo@camaraassu.rn.gov.br", "cmassu@hotmail.com"),
            ("Partido Exemplo A", "PSDB"),
            ("Partido Exemplo B", "PT"),
            ("Partido Exemplo C", "REPUBLICANOS"),
            ("Mandato de exemplo", "Priscila de Terceiro"),
            ("Marina Exemplo", "Júnior do Trapiá"),
            ("Carlos Exemplo", "Wedson"),
            ("Ana Exemplo", "Gigi da Saúde"),
        ]
    else:
        repls = [
            ("Marina Exemplo — Mandato de exemplo", "Priscila de Terceiro"),
            ("Marina Exemplo (Mandato de exemplo)", "Priscila de Terceiro"),
            ("Marina Exemplo (fictício)", "Priscila de Terceiro"),
            ("Marina Exemplo", "Priscila de Terceiro"),
            ("Carlos Exemplo — Mandato de exemplo", "Clebson Corsino"),
            ("Carlos Exemplo (Mandato de exemplo)", "Clebson Corsino"),
            ("Carlos Exemplo (fictício)", "Clebson Corsino"),
            ("Carlos Exemplo", "Clebson Corsino"),
            ("Lúcia Exemplo — Mandato de exemplo", "Gigi da Saúde"),
            ("Lúcia Exemplo", "Gigi da Saúde"),
            ("Ana Exemplo", "Júnior do Trapiá"),
            ("Bruno Exemplo", "Wedson"),
            ("Helena Exemplo — Revisão Editorial", "Coordenação de Revisão Editorial"),
            ("https://canal-oficial.exemplo.gov.br/camara-assu/12-sessao", "https://www.acu.rn.leg.br/"),
        ]

    for old, new in repls:
        html = html.replace(old, new)

    html = html.replace("Dados fictícios", "Dados de exemplo").replace("dados fictícios", "dados de exemplo")
    return html


def _rewrite_links_and_anchors(html, url_fn):
    for stitch_ref, route in STITCH_LINK_ROUTES.items():
        html = html.replace(f'href="{stitch_ref}"', f'href="{url_fn(route)}"')

    hash_rewrites = {
        "#diario-oficial-02-03-2026": "@@BASE@@assets/docs/edital-01-2026-original.pdf",
        "#conferir-req-044": url_fn("materias/req-044-2026"),
        "#ficha-pl-009": url_fn("materias/pl-009-2026"),
        "#ficha-req-044": url_fn("materias/req-044-2026"),
        "#parecer-ccj-v2": "@@BASE@@assets/docs/pl-012-2026-parecer-ccjr.pdf",
        "#req-04-2026": url_fn("materias/req-044-2026"),
    }
    for h_ref, target in hash_rewrites.items():
        html = html.replace(f'href="{h_ref}"', f'href="{target}"')

    return html


def _button_nav_script(route, url_fn):
    mapping = BUTTON_NAV_BY_ROUTE.get(route)
    extra_panel_js = ""
    if route == "painel/a-camara":
        extra_panel_js = '''<script>
(function () {
  var tabs = document.querySelectorAll('[role="tablist"][aria-label="Seções da composição"] [role="tab"]');
  var feedbackBox = document.getElementById('feedback-camara');
  var feedbackText = document.getElementById('feedback-camara-texto');
  var legSel = document.getElementById('select-legislatura');
  var listTitle = document.getElementById('sec-lista-vereadores');
  var inputNome = document.getElementById('mandato-nome');
  var inputPartido = document.getElementById('mandato-partido');
  var inputFuncao = document.getElementById('mandato-funcao');

  function notifyCamara(msg) {
    if (!feedbackBox || !feedbackText) return;
    feedbackText.textContent = msg;
    feedbackBox.hidden = false;
  }

  tabs.forEach(function (tab) {
    tab.addEventListener('click', function () {
      var label = (tab.textContent || '').replace(/\\s+/g, ' ').trim();
      tabs.forEach(function (t) {
        var active = t === tab;
        t.setAttribute('aria-selected', active ? 'true' : 'false');
        t.classList.toggle('bg-secondary-container', active);
        t.classList.toggle('text-on-secondary-container', active);
        t.classList.toggle('bg-surface-container-lowest', !active);
        t.classList.toggle('border', !active);
        t.classList.toggle('border-outline-variant', !active);
        t.classList.toggle('text-on-surface', !active);
      });
      notifyCamara('Seção selecionada: ' + label + ' (visualização demonstrativa do painel).');
    });
  });

  if (legSel && listTitle) {
    legSel.addEventListener('change', function () {
      var val = legSel.value;
      listTitle.textContent = 'Vereadores — Legislatura ' + val.replace('-', '–') + ' (Legislatura oficial · demonstração)';
      notifyCamara('Legislatura alterada para ' + val.replace('-', '–') + '.');
    });
  }

  document.querySelectorAll('.btn-editar-mandato').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var tr = btn.closest('tr');
      if (!tr) return;
      var cells = tr.querySelectorAll('td');
      if (cells.length >= 4) {
        if (inputNome) { inputNome.value = cells[0].textContent.trim(); inputNome.dispatchEvent(new Event('input')); }
        if (inputPartido) { inputPartido.value = cells[1].textContent.trim(); inputPartido.dispatchEvent(new Event('input')); }
        if (inputFuncao) { inputFuncao.value = cells[3].textContent.trim(); inputFuncao.dispatchEvent(new Event('input')); }
        notifyCamara('Carregado no formulário: ' + cells[0].textContent.trim() + '.');
      }
    });
  });
})();
</script>'''

    if not mapping or "__row_shortcut__" in mapping:
        return extra_panel_js
    pairs = [(label, url_fn(target)) for label, target in mapping.items()]
    entries = ", ".join(f'{repr(k)}: "{v}"' for k, v in pairs)
    row_extra = ""
    if route == "painel":
        row_pairs = [
            ("PL nº 012/2026", url_fn("painel/materias/pl-012-2026")),
            ("Projeto sobre arborização", url_fn("painel/noticias")),
            ("Pauta da 12ª Sessão Ordinária", url_fn("painel/agenda/pauta-12-2026")),
            ("Edital de exemplo 01/2026", url_fn("painel/editais")),
        ]
        row_js = ", ".join(f'{repr(k)}: "{v}"' for k, v in row_pairs)
        row_extra = f'''
  var rowRoutes = {{{row_js}}};
  main.querySelectorAll('tr').forEach(function (tr) {{
    var btn = tr.querySelector('button');
    if (!btn) return;
    var rowText = tr.textContent || '';
    Object.keys(rowRoutes).forEach(function (needle) {{
      if (rowText.indexOf(needle) !== -1) {{
        btn.addEventListener('click', function () {{
          window.location.href = rowRoutes[needle];
        }});
      }}
    }});
  }});'''
    return f'''<script>
(function () {{
  var navMap = {{{entries}}};
  var main = document.getElementById('conteudo-principal');
  if (!main) return;
  main.querySelectorAll('button').forEach(function (btn) {{
    if (btn.id === 'btn-topo-aprovar' || btn.id === 'btn-rodape-aprovar') return;
    var clone = btn.cloneNode(true);
    clone.querySelectorAll('.material-symbols-outlined').forEach(function (ic) {{ ic.remove(); }});
    var text = (clone.textContent || '').replace(/\\s+/g, ' ').trim();
    Object.keys(navMap).forEach(function (label) {{
      if (text === label || text.indexOf(label) === 0 || text.endsWith(label)) {{
        btn.addEventListener('click', function () {{
          window.location.href = navMap[label];
        }});
      }}
    }});
  }});{row_extra}
}})();
</script>{extra_panel_js}'''


def normalize_panel_content(route, folder, url_fn):
    code_path = STITCH_PAINEL_DIR / folder / "code.html"
    raw = code_path.read_text(encoding="utf-8")

    # Ajustes de responsividade e IDs específicos
    raw = raw.replace("min-w-[240px]", "min-w-0")
    raw = raw.replace("1440 px · Demo", "Protótipo · Demo")

    m_main = re.search(r'<main\b[^>]*>(.*?)</main>', raw, re.S)
    main_html = m_main.group(1).strip() if m_main else raw
    if route == "painel/acesso":
        # Preserva seção centralizada do formulário dentro de <main id="conteudo-principal">
        main_html = _replace_names_and_assets(folder, main_html)
    else:
        main_html = _replace_names_and_assets(folder, main_html)
    main_html = _rewrite_links_and_anchors(main_html, url_fn)

    scripts = re.findall(r'<script(?![^>]*src=)(?![^>]*tailwind)[^>]*>(.*?)</script>', raw, re.S)
    script_parts = []
    for s in scripts:
        s_clean = _replace_names_and_assets(folder, s.strip())
        if route == "painel/revisao/sessao-mobile":
            s_clean = s_clean.replace(
                "btnMenu.addEventListener('click', function () {",
                "if (btnMenu && menu) {\n      btnMenu.addEventListener('click', function () {",
            ).replace(
                "btnMenu.setAttribute('aria-expanded', String(!aberto));\n      });",
                "btnMenu.setAttribute('aria-expanded', String(!aberto));\n      });\n      }",
            )
        elif route == "painel/acesso":
            s_clean = s_clean.replace(
                "if (errorBox) errorBox.hidden = true;\n        });",
                f"if (errorBox) errorBox.hidden = true;\n          window.location.href = '{url_fn('painel')}';\n        }});",
            )
        script_parts.append(f"<script>\n{s_clean}\n</script>")

    nav_helper = _button_nav_script(route, url_fn)
    if nav_helper:
        script_parts.append(nav_helper)

    return main_html, "\n".join(script_parts)


def register_panel_pages(register_fn, url_fn):
    for route, folder, title, parent, layout, active_nav, profile_label in PANEL_SPECS:
        main_html, script_html = normalize_panel_content(route, folder, url_fn)
        if layout == "panel-login":
            rendered = panel_login_shell(main_html, script_html, url_fn)
        else:
            rendered = panel_shell(route, active_nav, profile_label, main_html, script_html, url_fn)
        register_fn(route, title, rendered, parent=parent, layout=layout)
