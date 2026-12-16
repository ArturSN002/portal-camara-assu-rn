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


def _enhance_route_html(route, main_html):
    if route == "painel/agenda/nova-sessao":
        main_html = main_html.replace(
            'focus-visible:outline-primary shrink-0">\n              <span data-design-text-token="label-lg">Continuar para pauta</span>',
            'focus-visible:outline-primary max-w-full">\n              <span data-design-text-token="label-lg">Continuar para pauta</span>',
        )
        form_alerts = '''
            <div id="erro-nova-sessao" hidden role="alert" class="p-4 rounded-md bg-error-container text-on-error-container border border-error flex items-start gap-2.5">
              <span class="material-symbols-outlined text-[20px] shrink-0 mt-0.5" aria-hidden="true">error</span>
              <div class="flex flex-col gap-1 min-w-0">
                <span class="font-title text-title-md text-on-error-container">Ajuste os campos obrigatórios antes de continuar</span>
                <span id="erro-nova-sessao-texto" class="font-body text-body-md text-on-error-container"></span>
              </div>
            </div>
            <div id="status-nova-sessao" hidden role="status" aria-live="polite" class="p-4 rounded-md bg-secondary-container border border-outline-variant text-on-surface flex items-start gap-2.5">
              <span class="material-symbols-outlined text-[20px] text-primary shrink-0 mt-0.5" aria-hidden="true">check_circle</span>
              <span id="status-nova-sessao-texto" class="font-body text-body-md text-on-surface"></span>
            </div>'''
        main_html = main_html.replace(
            '<form id="form-nova-sessao" class="xl:col-span-8 bg-surface-container-lowest border border-outline-variant rounded-md p-6 flex flex-col gap-6" novalidate>',
            '<form id="form-nova-sessao" class="xl:col-span-8 bg-surface-container-lowest border border-outline-variant rounded-md p-4 sm:p-6 flex flex-col gap-6" novalidate>' + form_alerts,
            1,
        )
        main_html = main_html.replace(
            'id="convocacao-anexo" class="p-4 rounded-md bg-surface-container-low border border-outline-variant flex items-center justify-between gap-3"',
            'id="convocacao-anexo" class="p-4 rounded-md bg-surface-container-low border border-outline-variant flex flex-wrap items-center justify-between gap-3"',
        )
        main_html = main_html.replace(
            'convocacao-12-sessao-ordinaria-2026.pdf',
            '<span class="break-all">convocacao-12-sessao-ordinaria-2026.pdf</span>',
        )

    elif route == "painel/agenda":
        main_html = main_html.replace(
            '<div class="flex flex-wrap items-center gap-3 shrink-0">',
            '<div class="flex flex-wrap items-center gap-2.5 sm:gap-3 min-w-0 max-w-full w-full sm:w-auto">',
        )
        main_html = main_html.replace(
            'focus-visible:outline-primary shrink-0">\n            <span data-design-text-token="label-md">Acessar sessões encerradas</span>',
            'focus-visible:outline-primary max-w-full">\n            <span data-design-text-token="label-md">Acessar sessões encerradas</span>',
        )
        main_html = main_html.replace(
            '<div class="grid grid-cols-7 border-t border-l border-outline-variant rounded-md overflow-hidden">',
            '<div class="overflow-x-auto rounded-md border border-outline-variant"><div class="min-w-[600px] grid grid-cols-7 border-t-0 border-l-0 border-outline-variant">',
        )
        main_html = main_html.replace(
            '          </div>\n        </section>\n\n        <!-- Acesso ao arquivo de sessões encerradas -->',
            '          </div></div>\n        </section>\n\n        <!-- Acesso ao arquivo de sessões encerradas -->',
        )
        main_html = main_html.replace(
            '''          <div class="flex flex-wrap items-center justify-between gap-3">
            <div class="flex flex-wrap items-center gap-3 flex-1 min-w-0">
              <div class="flex items-center bg-surface-container-low border border-outline-variant rounded-md px-3 min-h-[44px] w-full sm:w-64 focus-within:border-primary">
                <span class="material-symbols-outlined text-[18px] text-on-surface-variant mr-2 shrink-0" aria-hidden="true">search</span>
                <input type="search" id="agenda-search" aria-label="Pesquisar evento na agenda" placeholder="Buscar por evento ou local" class="w-full bg-transparent border-0 text-body-md text-on-surface placeholder:text-on-surface-variant focus:ring-0 py-1.5">
              </div>

              <div class="flex items-center gap-2">
                <label for="filter-tipo" data-design-text-token="label-md" class="font-label text-label-md text-on-surface-variant">Tipo</label>
                <select id="filter-tipo" class="min-h-[44px] bg-surface-container-low border border-outline-variant rounded-md px-3 py-1.5 font-label text-label-md text-on-surface focus:border-primary focus:ring-0">
                  <option value="todos" selected>Todos</option>
                  <option value="Sessão plenária">Sessão plenária</option>
                  <option value="Audiência pública">Audiência pública</option>
                  <option value="Reunião de comissão">Reunião de comissão</option>
                </select>
              </div>

              <div class="flex items-center gap-2">
                <label for="filter-situacao" data-design-text-token="label-md" class="font-label text-label-md text-on-surface-variant">Situação</label>
                <select id="filter-situacao" class="min-h-[44px] bg-surface-container-low border border-outline-variant rounded-md px-3 py-1.5 font-label text-label-md text-on-surface focus:border-primary focus:ring-0">
                  <option value="todas" selected>Todas</option>
                  <option value="Agendada">Agendada</option>
                  <option value="Rascunho">Rascunho</option>
                </select>
              </div>
            </div>

            <!-- Alternância Lista / Calendário -->
            <div role="group" aria-label="Modo de exibição" class="inline-flex rounded-md border border-outline-variant bg-surface-container-low p-1 gap-1 shrink-0">
              <button type="button" id="btn-view-lista" aria-pressed="true" class="min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm bg-primary text-on-primary font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary">
                <span class="material-symbols-outlined text-[18px]" aria-hidden="true">view_list</span>
                <span data-design-text-token="label-md">Lista</span>
              </button>
              <button type="button" id="btn-view-calendario" aria-pressed="false" class="min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm text-on-surface-variant hover:text-on-surface font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary">
                <span class="material-symbols-outlined text-[18px]" aria-hidden="true">calendar_month</span>
                <span data-design-text-token="label-md">Calendário</span>
              </button>
            </div>
          </div>''',
            '''          <div class="flex flex-col xl:flex-row xl:items-center xl:justify-between gap-3">
            <div class="flex flex-col sm:flex-row sm:flex-wrap sm:items-center gap-3 w-full xl:w-auto min-w-0">
              <div class="flex items-center bg-surface-container-low border border-outline-variant rounded-md px-3 min-h-[44px] w-full sm:w-64 min-w-0 focus-within:border-primary">
                <span class="material-symbols-outlined text-[18px] text-on-surface-variant mr-2 shrink-0" aria-hidden="true">search</span>
                <input type="search" id="agenda-search" aria-label="Pesquisar evento na agenda" placeholder="Buscar por evento ou local" class="w-full min-w-0 flex-1 bg-transparent border-0 text-body-md text-on-surface placeholder:text-on-surface-variant focus:ring-0 py-1.5 px-0">
              </div>

              <div class="flex flex-col sm:flex-row sm:items-center gap-1.5 sm:gap-2 w-full sm:w-auto min-w-0">
                <label for="filter-tipo" data-design-text-token="label-md" class="font-label text-label-md text-on-surface-variant shrink-0">Tipo</label>
                <select id="filter-tipo" class="w-full sm:w-auto min-w-0 min-h-[44px] bg-surface-container-low border border-outline-variant rounded-md pl-3 pr-8 py-1.5 font-label text-label-md text-on-surface focus:border-primary focus:ring-0">
                  <option value="todos" selected>Todos</option>
                  <option value="Sessão plenária">Sessão plenária</option>
                  <option value="Audiência pública">Audiência pública</option>
                  <option value="Reunião de comissão">Reunião de comissão</option>
                </select>
              </div>

              <div class="flex flex-col sm:flex-row sm:items-center gap-1.5 sm:gap-2 w-full sm:w-auto min-w-0">
                <label for="filter-situacao" data-design-text-token="label-md" class="font-label text-label-md text-on-surface-variant shrink-0">Situação</label>
                <select id="filter-situacao" class="w-full sm:w-auto min-w-0 min-h-[44px] bg-surface-container-low border border-outline-variant rounded-md pl-3 pr-8 py-1.5 font-label text-label-md text-on-surface focus:border-primary focus:ring-0">
                  <option value="todas" selected>Todas</option>
                  <option value="Agendada">Agendada</option>
                  <option value="Rascunho">Rascunho</option>
                </select>
              </div>
            </div>

            <!-- Alternância Lista / Calendário -->
            <div role="group" aria-label="Modo de exibição" class="inline-flex flex-wrap rounded-md border border-outline-variant bg-surface-container-low p-1 gap-1 w-full sm:w-auto xl:shrink-0">
              <button type="button" id="btn-view-lista" aria-pressed="true" class="agenda-view-btn flex-1 sm:flex-none justify-center min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm bg-primary text-on-primary font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary">
                <span class="material-symbols-outlined text-[18px]" aria-hidden="true">view_list</span>
                <span data-design-text-token="label-md">Lista</span>
              </button>
              <button type="button" id="btn-view-calendario" aria-pressed="false" class="agenda-view-btn flex-1 sm:flex-none justify-center min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm text-on-surface-variant hover:text-on-surface font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary">
                <span class="material-symbols-outlined text-[18px]" aria-hidden="true">calendar_month</span>
                <span data-design-text-token="label-md">Calendário</span>
              </button>
            </div>
          </div>''',
        )

    elif route == "painel/revisao/sucesso-pl-012":
        main_html = main_html.replace(
            'focus-visible:outline-primary shrink-0 whitespace-nowrap">',
            'focus-visible:outline-primary max-w-full">',
        )
        main_html = main_html.replace(
            '<section aria-labelledby="titulo-confirmacao-publicacao" class="p-6 rounded-md bg-surface-container-lowest border border-outline-variant flex flex-col gap-4">',
            '<section aria-labelledby="titulo-confirmacao-publicacao" class="p-4 sm:p-6 rounded-md bg-surface-container-lowest border border-outline-variant flex flex-col gap-4">',
        )
        main_html = main_html.replace(
            '<div class="flex flex-wrap items-center gap-2 shrink-0">',
            '<div class="flex flex-wrap items-center gap-2 min-w-0 max-w-full">',
        )
        main_html = main_html.replace(
            'font-label text-label-md text-primary whitespace-nowrap">',
            'font-label text-label-md text-primary break-words max-w-full">',
        )
        main_html = main_html.replace(
            'font-label text-label-md text-on-secondary-container whitespace-nowrap">',
            'font-label text-label-md text-on-secondary-container break-words max-w-full">',
        )

    elif route == "painel/arquivos":
        main_html = main_html.replace(
            '<section id="alerta-falha-envio" aria-labelledby="titulo-falha-envio" class="p-4 rounded-md bg-error-container border border-error/30 flex flex-wrap items-center justify-between gap-4">',
            '<section id="alerta-falha-envio" aria-labelledby="titulo-falha-envio" class="p-4 rounded-md bg-error-container border border-error/30 flex flex-col lg:flex-row lg:items-center justify-between gap-4">',
        )
        main_html = main_html.replace(
            '<div class="flex flex-wrap items-center gap-2.5 shrink-0">',
            '<div class="flex flex-col sm:flex-row flex-wrap items-stretch sm:items-center gap-2.5 w-full lg:w-auto min-w-0">',
        )
        main_html = main_html.replace(
            'id="btn-tentar-novamente" class="min-h-[44px] inline-flex items-center gap-1.5',
            'id="btn-tentar-novamente" class="min-h-[44px] inline-flex items-center justify-center gap-1.5',
        )
        main_html = main_html.replace(
            'id="btn-escolher-outro" class="min-h-[44px] inline-flex items-center gap-1.5',
            'id="btn-escolher-outro" class="min-h-[44px] inline-flex items-center justify-center gap-1.5',
        )
        main_html = main_html.replace(
            '<span class="font-mono">anexo-orcamento-pl012-2026.pdf</span>',
            '<span class="font-mono break-all">anexo-orcamento-pl012-2026.pdf</span>',
        )

    elif route == "painel/editais":
        main_html = main_html.replace("edital-01-2026-manutencao-sede.pdf", '<span class="break-all">edital-01-2026-manutencao-sede.pdf</span>')
        main_html = main_html.replace("anexo-i-especificacoes.pdf", '<span class="break-all">anexo-i-especificacoes.pdf</span>')

    elif route == "painel/noticias":
        notice = '''<div id="aviso-rascunho-demo" class="p-3.5 rounded-md bg-surface-container-lowest border border-outline-variant flex items-start gap-2.5">
          <span class="material-symbols-outlined text-[18px] text-primary shrink-0 mt-0.5" aria-hidden="true">info</span>
          <p class="font-body text-body-sm text-on-surface-variant">
            <strong class="text-on-surface">Ambiente de demonstração:</strong> alterações são salvas localmente neste navegador ao acionar “Salvar rascunho” e não são publicadas no portal oficial.
          </p>
        </div>\n        '''
        main_html = main_html.replace('<div class="grid grid-cols-1 xl:grid-cols-12 gap-6 items-start">', notice + '<div class="grid grid-cols-1 xl:grid-cols-12 gap-6 items-start">', 1)
        main_html = main_html.replace(
            '<button type="button" id="btn-salvar-rascunho"',
            '<button type="button" id="btn-restaurar-rascunho" class="min-h-[44px] inline-flex items-center gap-2 px-3.5 py-2 rounded-md bg-surface-container-low border border-outline-variant text-on-surface-variant hover:text-on-surface font-label text-label-md"><span>Restaurar exemplo</span></button>\n                <button type="button" id="btn-salvar-rascunho"',
        )

    return main_html


def _enhance_route_script(route, s_clean, url_fn):
    if route == "painel/revisao/sessao-mobile":
        return s_clean.replace(
            "btnMenu.addEventListener('click', function () {",
            "if (btnMenu && menu) {\n      btnMenu.addEventListener('click', function () {",
        ).replace(
            "btnMenu.setAttribute('aria-expanded', String(!aberto));\n      });",
            "btnMenu.setAttribute('aria-expanded', String(!aberto));\n      });\n      }",
        )
    if route == "painel/acesso":
        return s_clean.replace(
            "if (errorBox) errorBox.hidden = true;\n        });",
            f"if (errorBox) errorBox.hidden = true;\n          window.location.href = '{url_fn('painel')}';\n        }});",
        )
    if route == "painel/agenda":
        return s_clean.replace(
            "btnLista.className = isLista\n            ? 'min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm bg-primary text-on-primary font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary'\n            : 'min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm text-on-surface-variant hover:text-on-surface font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary';",
            "btnLista.className = isLista\n            ? 'agenda-view-btn flex-1 sm:flex-none justify-center min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm bg-primary text-on-primary font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary'\n            : 'agenda-view-btn flex-1 sm:flex-none justify-center min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm text-on-surface-variant hover:text-on-surface font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary';",
        ).replace(
            "btnCal.className = !isLista\n            ? 'min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm bg-primary text-on-primary font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary'\n            : 'min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm text-on-surface-variant hover:text-on-surface font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary';",
            "btnCal.className = !isLista\n            ? 'agenda-view-btn flex-1 sm:flex-none justify-center min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm bg-primary text-on-primary font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary'\n            : 'agenda-view-btn flex-1 sm:flex-none justify-center min-h-[44px] inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-sm text-on-surface-variant hover:text-on-surface font-label text-label-md focus-visible:outline focus-visible:outline-2 focus-visible:outline-primary';",
        )
    if route == "painel/agenda/nova-sessao":
        target_pauta = url_fn("painel/agenda/pauta-12-2026")
        return s_clean + f'''
(function () {{
      var formNovaSessao = document.getElementById('form-nova-sessao');
      var errBox = document.getElementById('erro-nova-sessao');
      var errText = document.getElementById('erro-nova-sessao-texto');
      var statusBox = document.getElementById('status-nova-sessao');
      var statusText = document.getElementById('status-nova-sessao-texto');
      var btnSalvar = document.getElementById('btn-salvar-rascunho');
      var numEl = document.getElementById('sessao-numero');
      var dataEl = document.getElementById('sessao-data');
      var inicioEl = document.getElementById('sessao-inicio');
      var fimEl = document.getElementById('sessao-fim');
      var localEl = document.getElementById('sessao-local');
      var streamEl = document.getElementById('sessao-transmissao');
      var msgDuplicado = document.getElementById('msg-numero-duplicado');
      var msgHorario = document.getElementById('msg-horario-incompativel');

      function parseHoraMin(val) {{
        var m = /^(\\d{{1,2}})[h:](\\d{{2}})$/i.exec((val || '').trim());
        if (!m) return null;
        var hh = Number(m[1]);
        var mm = Number(m[2]);
        if (hh > 23 || mm > 59) return null;
        return hh * 60 + mm;
      }}

      function parseDataBR(val) {{
        var m = /^(\\d{{2}})\\/(\\d{{2}})\\/(\\d{{4}})$/.exec((val || '').trim());
        if (!m) return false;
        var d = Number(m[1]), mo = Number(m[2]), y = Number(m[3]);
        return d >= 1 && d <= 31 && mo >= 1 && mo <= 12 && y >= 2025;
      }}

      function clearErrors() {{
        if (errBox) errBox.hidden = true;
        [numEl, dataEl, inicioEl, fimEl, localEl, streamEl].forEach(function (el) {{
          if (!el) return;
          el.removeAttribute('aria-invalid');
          el.classList.remove('border-error');
        }});
        if (msgDuplicado) msgDuplicado.classList.remove('text-error');
        if (msgHorario) msgHorario.classList.remove('text-error');
      }}

      if (btnSalvar && statusBox && statusText) {{
        btnSalvar.addEventListener('click', function () {{
          clearErrors();
          statusText.textContent = 'Rascunho salvo localmente para esta demonstração — a sessão ainda não foi publicada no portal.';
          statusBox.hidden = false;
        }});
      }}

      if (formNovaSessao) {{
        formNovaSessao.addEventListener('submit', function (event) {{
          event.preventDefault();
          clearErrors();
          if (statusBox) statusBox.hidden = true;

          var problems = [];
          var firstBad = null;
          function fail(el, msg) {{
            problems.push(msg);
            if (el) {{
              el.setAttribute('aria-invalid', 'true');
              el.classList.add('border-error');
              if (!firstBad) firstBad = el;
            }}
          }}

          var numVal = (numEl && numEl.value || '').trim();
          var numNorm = numVal.toLowerCase().replace(/[^0-9a-z]/g, '');
          if (!numVal) {{
            fail(numEl, 'Número da sessão');
          }} else if (numNorm === '10' || numNorm === '10a' || numNorm === '11' || numNorm === '11a') {{
            fail(numEl, 'Número já registrado em 2026 (' + numVal + ')');
            if (msgDuplicado) msgDuplicado.classList.add('text-error');
          }}

          if (!parseDataBR(dataEl && dataEl.value)) {{
            fail(dataEl, 'Data (use dd/mm/aaaa)');
          }}

          var iniMin = parseHoraMin(inicioEl && inicioEl.value);
          var fimMin = parseHoraMin(fimEl && fimEl.value);
          if (iniMin === null) {{
            fail(inicioEl, 'Horário de início (use HHhMM)');
          }}
          if (fimMin === null) {{
            fail(fimEl, 'Previsão de fim (use HHhMM)');
          }} else if (iniMin !== null && fimMin <= iniMin) {{
            fail(fimEl, 'Previsão de fim posterior ao início');
            if (msgHorario) msgHorario.classList.add('text-error');
          }}

          if (!((localEl && localEl.value || '').trim())) {{
            fail(localEl, 'Local');
          }}

          var streamVal = (streamEl && streamEl.value || '').trim();
          if (streamVal && !/^https?:\\/\\//i.test(streamVal)) {{
            fail(streamEl, 'Endereço de transmissão (http:// ou https://)');
          }}

          if (problems.length) {{
            if (errText) errText.textContent = 'Verifique: ' + problems.join('; ') + '.';
            if (errBox) errBox.hidden = false;
            if (firstBad && typeof firstBad.focus === 'function') firstBad.focus();
            return;
          }}

          try {{
            sessionStorage.setItem('camara-assu-sessao-rascunho', JSON.stringify({{
              numero: numVal,
              data: dataEl.value.trim(),
              inicio: inicioEl.value.trim(),
              fim: fimEl.value.trim(),
              local: localEl.value.trim()
            }}));
          }} catch (e) {{}}

          window.location.href = '{target_pauta}';
        }});
      }}
}})();'''
    if route == "painel/noticias":
        return s_clean.replace(
            "mostrarFeedback('Rascunho da notícia salvo com referências a PL 012/2026 e 12ª Sessão Ordinária (demonstração).');",
            """try {
            var draftData = {
              categoria: (document.getElementById('not-categoria') || {}).value || 'Plenário',
              data: (document.getElementById('not-data') || {}).value || '16/03/2026',
              titulo: (tituloInput || {}).value || '',
              resumo: (document.getElementById('not-resumo') || {}).value || '',
              corpo: (document.getElementById('not-corpo') || {}).value || ''
            };
            localStorage.setItem('camara-assu-noticia-rascunho', JSON.stringify(draftData));
            mostrarFeedback('Rascunho salvo localmente neste navegador (demonstração — recarregar mantém suas alterações até restaurar).');
          } catch (e) {
            mostrarFeedback('Não foi possível gravar o rascunho localmente. Mantenha o texto aberto e tente novamente.');
          }""",
        ) + """

      (function () {
        var STORAGE_KEY = 'camara-assu-noticia-rascunho';
        var prevTituloEl = document.getElementById('prev-titulo');
        var feedbackBoxEl = document.getElementById('feedback-noticia');
        var feedbackTextEl = document.getElementById('feedback-not-texto');
        var fields = {
          categoria: document.getElementById('not-categoria'),
          data: document.getElementById('not-data'),
          titulo: document.getElementById('not-titulo'),
          resumo: document.getElementById('not-resumo'),
          corpo: document.getElementById('not-corpo')
        };
        var defaults = {};
        Object.keys(fields).forEach(function (k) {
          defaults[k] = fields[k] ? fields[k].value : '';
        });

        try {
          var raw = localStorage.getItem(STORAGE_KEY);
          if (raw) {
            var saved = JSON.parse(raw);
            Object.keys(fields).forEach(function (k) {
              if (fields[k] && typeof saved[k] === 'string') {
                fields[k].value = saved[k];
              }
            });
            if (prevTituloEl && fields.titulo) {
              prevTituloEl.textContent = fields.titulo.value || 'Sem título';
            }
          }
        } catch (e) {}

        var btnRestaurar = document.getElementById('btn-restaurar-rascunho');
        if (btnRestaurar) {
          btnRestaurar.addEventListener('click', function () {
            try { localStorage.removeItem(STORAGE_KEY); } catch (e) {}
            Object.keys(fields).forEach(function (k) {
              if (fields[k]) fields[k].value = defaults[k];
            });
            if (prevTituloEl && fields.titulo) {
              prevTituloEl.textContent = fields.titulo.value || 'Sem título';
            }
            if (feedbackBoxEl && feedbackTextEl) {
              feedbackTextEl.textContent = 'Texto de exemplo restaurado e rascunho local removido.';
              feedbackBoxEl.hidden = false;
            }
          });
        }
      })();"""
    return s_clean


def normalize_panel_content(route, folder, url_fn):
    code_path = STITCH_PAINEL_DIR / folder / "code.html"
    raw = code_path.read_text(encoding="utf-8")

    # Ajustes de responsividade e IDs específicos
    raw = raw.replace("min-w-[240px]", "min-w-0")
    raw = raw.replace("1440 px · Demo", "Protótipo · Demo")

    m_main = re.search(r'<main\b[^>]*>(.*?)</main>', raw, re.S)
    main_html = m_main.group(1).strip() if m_main else raw
    main_html = _replace_names_and_assets(folder, main_html)
    main_html = _rewrite_links_and_anchors(main_html, url_fn)
    main_html = _enhance_route_html(route, main_html)

    scripts = re.findall(r'<script(?![^>]*src=)(?![^>]*tailwind)[^>]*>(.*?)</script>', raw, re.S)
    script_parts = []
    for s in scripts:
        s_clean = _replace_names_and_assets(folder, s.strip())
        s_clean = _enhance_route_script(route, s_clean, url_fn)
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
