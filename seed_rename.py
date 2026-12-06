#!/usr/bin/env python3
"""Semente da Iconoteca: copia os 150 SVGs de emojis-p1/svg/ para
iconoteca/source/svg/ renomeando para nomes genéricos em inglês
kebab-case (pelo que o ícone MOSTRA, não pelo uso no Discord).
Gera rename_map.json, icons.json e catalogo.json (taxonomia).
Uso: python3 seed_rename.py
"""
import json, os, shutil

SRC = os.path.expanduser("~/workspace/emojis-p1/svg")
DST = os.path.expanduser("~/workspace/iconoteca/source/svg")
ROOT = os.path.expanduser("~/workspace/iconoteca")

RENAME = {
    # interface (ui_*)
    "ui_ok": "check-circle", "ui_erro": "x-circle", "ui_aviso": "warning-triangle",
    "ui_info": "info-circle", "ui_negado": "minus-circle", "ui_carregando": "hourglass",
    "ui_prox": "play", "ui_ant": "previous", "ui_voltar": "return-arrow",
    "ui_fechar": "close", "ui_confirmar": "check-square", "ui_cancelar": "slash-circle",
    "ui_atualizar": "refresh", "ui_buscar": "search", "ui_mais": "plus",
    "ui_linha_esq": "divider-left", "ui_linha_meio": "divider-middle",
    "ui_linha_dir": "divider-right", "ui_seta": "arrow-right", "ui_brilho": "sparkle",
    # moderação (md_*)
    "md_id": "shield-brain", "md_advertencia": "flag", "md_timeout": "speaker-clock",
    "md_destimeout": "speaker-waves", "md_expulsar": "boot", "md_banir": "hammer",
    "md_desbanir": "undo-arrow", "md_limpar": "broom", "md_trancar": "lock",
    "md_destrancar": "lock-open", "md_modolento": "turtle-clock", "md_caso": "case-file",
    "md_historico": "history-clock", "md_motivo": "question-bubble",
    "md_usuario": "user", "md_moderador": "user-shield", "md_cargo": "medal",
    "md_canal_texto": "hashtag", "md_canal_voz": "microphone", "md_categoria": "folders",
    "md_automod": "robot", "md_antiraid": "shield-slash", "md_spam": "megaphone",
    "md_convite": "envelope-plus", "md_mencao": "at-bubble", "md_palavras": "chat-lines",
    "md_escalonamento": "stairs-arrow", "md_logs": "clipboard", "md_nota": "sticky-note",
    "md_isento": "shield-check",
    # tickets (tk_*)
    "tk_id": "ticket-user", "tk_abrir": "ticket-plus", "tk_assumir": "ticket-person",
    "tk_encerrar": "ticket-x", "tk_reabrir": "ticket-refresh", "tk_excluir": "trash-can",
    "tk_transcricao": "document-chat", "tk_equipe": "users", "tk_cliente": "customer",
    "tk_prioridade": "flag-alert", "tk_painel": "dashboard", "tk_categoria": "folder-ticket",
    "tk_mensagem": "message-bubble", "tk_anexo": "paperclip", "tk_avaliacao": "clipboard-star",
    "tk_atendimento": "headset", "tk_fila": "queue", "tk_tempo": "clock",
    "tk_responsavel": "user-star", "tk_transferir": "swap-arrows", "tk_resolvido": "document-check",
    "tk_aguardando": "pause-clock", "tk_nota_interna": "document-lock",
    "tk_add_membro": "user-plus", "tk_rem_membro": "user-minus", "tk_arquivado": "archive-box",
    "tk_notificacao": "bell", "tk_logs": "document-search", "tk_ativo": "pulse-circle",
    "tk_estatisticas": "bar-chart", "tk_prioridade_alta": "chevrons-up-circle",
    "tk_prioridade_media": "equal-circle", "tk_prioridade_baixa": "chevron-down-circle",
    "tk_cat_suporte": "lifebuoy", "tk_cat_denuncia": "flag-exclamation",
    "tk_cat_sugestao": "lightbulb", "tk_cat_parceria": "partnership", "tk_cat_bug": "bug",
    "tk_cat_financeiro": "money-bag", "tk_cat_duvida": "question-circle",
    "tk_staff_online": "user-check-badge", "tk_staff_ocupado": "user-busy-badge",
    "tk_staff_ausente": "user-moon-badge", "tk_sla_ok": "stopwatch-check",
    "tk_sla_atrasado": "stopwatch-alert", "tk_favorito": "heart", "tk_fixado": "pin",
    "tk_lembrete": "bell-clock", "tk_agendado": "calendar-clock", "tk_bloqueado": "padlock",
    # vendas (sl_*)
    "sl_id": "tag-star", "sl_carrinho": "shopping-cart", "sl_produto": "product-box",
    "sl_preco": "price-tag", "sl_pix": "pix-diamond", "sl_estoque": "boxes",
    "sl_esgotado": "box-x", "sl_pedido": "clipboard-check", "sl_pendente": "pending-clock",
    "sl_aprovado": "file-check", "sl_rejeitado": "file-x", "sl_entrega": "delivery-truck",
    "sl_dm": "envelope", "sl_cupom": "coupon", "sl_carteira": "wallet",
    "sl_recibo": "receipt", "sl_grafico": "chart-up", "sl_catalogo": "catalog-book",
    "sl_categoria": "folder", "sl_desconto": "percent", "sl_reembolso": "refund",
    "sl_saldo": "coins", "sl_ranking": "podium", "sl_promocao": "megaphone-star",
    "sl_pagamento_ok": "card-check", "sl_expirado": "calendar-x", "sl_avaliacao": "star-bubble",
    "sl_presente": "gift", "sl_codigo": "code", "sl_logs": "file-search",
    "sl_cartao": "credit-card", "sl_boleto": "barcode-document", "sl_dinheiro": "banknote",
    "sl_moeda": "coin", "sl_qr_code": "qr-code", "sl_pix_copia_cola": "pix-clipboard",
    "sl_carrinho_vazio": "cart-empty", "sl_carrinho_cheio": "cart-full",
    "sl_frete": "truck-arrow", "sl_garantia": "shield-star", "sl_verificado": "verified-badge",
    "sl_estrela": "star", "sl_estrela_vazia": "star-empty",
    "sl_oferta_relampago": "lightning", "sl_novo_produto": "box-star",
    "sl_mais_vendido": "trophy", "sl_destaque": "star-circle",
    "sl_estoque_baixo": "box-low-stock", "sl_renovacao": "calendar-refresh",
    "sl_assinatura": "calendar-check",
}

CATEGORY = {
    "check-circle": "interface", "x-circle": "interface", "warning-triangle": "status",
    "info-circle": "status", "minus-circle": "interface", "hourglass": "time",
    "play": "interface", "previous": "interface", "return-arrow": "interface",
    "close": "interface", "check-square": "interface", "slash-circle": "interface",
    "refresh": "interface", "search": "interface", "plus": "interface",
    "divider-left": "interface", "divider-middle": "interface", "divider-right": "interface",
    "arrow-right": "interface", "sparkle": "status",
    "shield-brain": "security", "flag": "security", "speaker-clock": "communication",
    "speaker-waves": "communication", "boot": "security", "hammer": "security",
    "undo-arrow": "interface", "broom": "security", "lock": "security",
    "lock-open": "security", "turtle-clock": "time", "case-file": "documents",
    "history-clock": "time", "question-bubble": "communication", "user": "people",
    "user-shield": "people", "medal": "status", "hashtag": "interface",
    "microphone": "communication", "folders": "documents", "robot": "security",
    "shield-slash": "security", "megaphone": "communication", "envelope-plus": "communication",
    "at-bubble": "communication", "chat-lines": "communication", "stairs-arrow": "interface",
    "clipboard": "documents", "sticky-note": "documents", "shield-check": "security",
    "ticket-user": "people", "ticket-plus": "documents", "ticket-person": "people",
    "ticket-x": "documents", "ticket-refresh": "documents", "trash-can": "interface",
    "document-chat": "communication", "users": "people", "customer": "people",
    "flag-alert": "security", "dashboard": "documents", "folder-ticket": "documents",
    "message-bubble": "communication", "paperclip": "documents", "clipboard-star": "documents",
    "headset": "communication", "queue": "people", "clock": "time", "user-star": "people",
    "swap-arrows": "interface", "document-check": "documents", "pause-clock": "time",
    "document-lock": "documents", "user-plus": "people", "user-minus": "people",
    "archive-box": "documents", "bell": "communication", "document-search": "documents",
    "pulse-circle": "status", "bar-chart": "commerce", "chevrons-up-circle": "interface",
    "equal-circle": "interface", "chevron-down-circle": "interface", "lifebuoy": "security",
    "flag-exclamation": "security", "lightbulb": "status", "partnership": "people",
    "bug": "security", "money-bag": "commerce", "question-circle": "status",
    "user-check-badge": "people", "user-busy-badge": "people", "user-moon-badge": "people",
    "stopwatch-check": "time", "stopwatch-alert": "time", "heart": "status", "pin": "status",
    "bell-clock": "time", "calendar-clock": "time", "padlock": "security",
    "tag-star": "commerce", "shopping-cart": "commerce", "product-box": "commerce",
    "price-tag": "commerce", "pix-diamond": "commerce", "boxes": "commerce",
    "box-x": "commerce", "clipboard-check": "documents", "pending-clock": "time",
    "file-check": "documents", "file-x": "documents", "delivery-truck": "commerce",
    "envelope": "communication", "coupon": "commerce", "wallet": "commerce",
    "receipt": "commerce", "chart-up": "commerce", "catalog-book": "documents",
    "folder": "documents", "percent": "commerce", "refund": "commerce",
    "coins": "commerce", "podium": "status", "megaphone-star": "communication",
    "card-check": "commerce", "calendar-x": "time", "star-bubble": "status",
    "gift": "commerce", "code": "interface", "file-search": "documents",
    "credit-card": "commerce", "barcode-document": "commerce", "banknote": "commerce",
    "coin": "commerce", "qr-code": "commerce", "pix-clipboard": "commerce",
    "cart-empty": "commerce", "cart-full": "commerce", "truck-arrow": "commerce",
    "shield-star": "security", "verified-badge": "status", "star": "status",
    "star-empty": "status", "lightning": "status", "box-star": "commerce",
    "trophy": "status", "star-circle": "status", "box-low-stock": "commerce",
    "calendar-refresh": "time", "calendar-check": "time",
}

CATEGORIES = {
    "interface": "Controls, navigation and actions",
    "people": "Users, teams and roles",
    "communication": "Messages, calls and notifications",
    "documents": "Files, records and lists",
    "commerce": "Shopping, money and sales",
    "time": "Clocks, calendars and schedules",
    "security": "Locks, shields and moderation",
    "status": "Feedback, ratings and highlights",
}

def main():
    src_files = sorted(f[:-4] for f in os.listdir(SRC) if f.endswith(".svg"))
    assert len(src_files) == 150, len(src_files)
    missing = [n for n in src_files if n not in RENAME]
    assert not missing, f"sem renomeação: {missing}"
    new_names = list(RENAME.values())
    assert len(set(new_names)) == 150, "colisão de nomes novos!"
    os.makedirs(DST, exist_ok=True)
    for old in src_files:
        new = RENAME[old]
        shutil.copy(os.path.join(SRC, old + ".svg"), os.path.join(DST, new + ".svg"))
    # <title> dentro do SVG passa a ser o nome novo
    import xml.etree.ElementTree as ET
    for new in new_names:
        p = os.path.join(DST, new + ".svg")
        root = ET.parse(p).getroot()
        for el in root.iter():
            if el.tag.split("}")[-1] == "title":
                el.text = new
        ET.ElementTree(root).write(p, encoding="unicode", xml_declaration=False)
    json.dump(RENAME, open(os.path.join(ROOT, "rename_map.json"), "w"),
              ensure_ascii=False, indent=2, sort_keys=True)
    icons = [{"name": new, "legacy_name": old, "category": CATEGORY[new],
              "source": f"source/svg/{new}.svg"} for old, new in RENAME.items()]
    json.dump({"library": "iconoteca", "version": "0.1.0", "total": 150,
               "icons": icons},
              open(os.path.join(ROOT, "icons.json"), "w"), ensure_ascii=False, indent=2)
    cats = {c: {"description": d, "icons": sorted(n for n in new_names if CATEGORY[n] == c)}
            for c, d in CATEGORIES.items()}
    json.dump({"library": "iconoteca", "categories": cats},
              open(os.path.join(ROOT, "catalogo.json"), "w"), ensure_ascii=False, indent=2)
    print(f"seed ok: {len(new_names)} SVGs em source/svg/")
    print("por categoria:", {c: len(v["icons"]) for c, v in cats.items()})

if __name__ == "__main__":
    main()
