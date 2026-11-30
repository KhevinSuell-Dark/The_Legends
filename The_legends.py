import sys
import random
import pygame
pygame.init(); LARG, ALT = 1000, 620
TELA = pygame.display.set_mode((LARG, ALT), pygame.FULLSCREEN | pygame.SCALED); pygame.display.set_caption("The Legends of Krivernia - RPG Pixel Art")
CLK = pygame.time.Clock()
F_TIT = pygame.font.SysFont("consolas", 22, bold=True); F_MED = pygame.font.SysFont("consolas", 16, bold=True)
F_PEQ = pygame.font.SysFont("consolas", 13)
BG, CARD, BORD = (22, 25, 38), (36, 40, 58), (90, 100, 140); WHT, GRY, BLK = (240, 240, 245), (140, 145, 165), (15, 15, 22)
GRN, RED, BLU, YLW, CYN, PRP = (65, 200, 110), (225, 70, 75), (65, 150, 235), (245, 205, 65), (70, 220, 225), (185, 95, 235)
GOT_BG = (24, 27, 38); GOT_SUB = (14, 16, 24)
GOT_BORDA = (130, 140, 160); GOT_OURO = (212, 175, 55)
GOT_HP = (165, 35, 45); GOT_MP = (45, 95, 165)
GOT_ESC = (65, 155, 135); F_CAT = pygame.font.SysFont("consolas", 11)
F_INICIO = pygame.font.SysFont("consolas", 38, bold=True)
def janela_gotica(x, y, w, h, cor_borda=GOT_BORDA):
    pygame.draw.rect(TELA, (10, 10, 14), (x + 4, y + 4, w, h)); pygame.draw.rect(TELA, GOT_BG, (x, y, w, h))
    pygame.draw.rect(TELA, cor_borda, (x, y, w, h), 2); pygame.draw.rect(TELA, (45, 50, 68), (x + 3, y + 3, w - 6, h - 6), 1)
    for cx, cy in ((x, y), (x + w - 4, y), (x, y + h - 4), (x + w - 4, y + h - 4)):
        pygame.draw.rect(TELA, GOT_OURO, (cx, cy, 4, 4))
def desenhar_botao(texto, rect, cor):
    pygame.draw.rect(TELA, GOT_SUB, rect); pygame.draw.rect(TELA, (55, 62, 82), rect, 1)
    lbl = F_PEQ.render(texto, True, cor); TELA.blit(lbl, (rect.x + (rect.w - lbl.get_width()) // 2, rect.y + 10))
HEROIS_BASE = [
    {"nome": "Kael", "cls": "Guerreiro", "cor": RED, "hp": 150, "mhp": 150, "mp": 60, "mmp": 60, "esc": 40, "mesc": 40, "atq": 26},
    {"nome": "Soren", "cls": "Arqueira", "cor": GRN, "hp": 110, "mhp": 110, "mp": 80, "mmp": 80, "esc": 22, "mesc": 22, "atq": 28},
    {"nome": "Eldrin", "cls": "Mago", "cor": BLU, "hp": 100, "mhp": 100, "mp": 125, "mmp": 125, "esc": 18, "mesc": 18, "atq": 30},
    {"nome": "Thorne", "cls": "Druida", "cor": (135, 195, 75), "hp": 120, "mhp": 120, "mp": 100, "mmp": 100, "esc": 25, "mesc": 25, "atq": 23},
    {"nome": "Darius", "cls": "Paladino", "cor": YLW, "hp": 135, "mhp": 135, "mp": 90, "mmp": 90, "esc": 35, "mesc": 35, "atq": 22},
    {"nome": "Vespera", "cls": "Assassina", "cor": PRP, "hp": 100, "mhp": 100, "mp": 75, "mmp": 75, "esc": 18, "mesc": 18, "atq": 34},
    {"nome": "Morgana", "cls": "Feiticeira", "cor": (215, 80, 165), "hp": 105, "mhp": 105, "mp": 120, "mmp": 120, "esc": 20, "mesc": 20, "atq": 31}
]
def sprite_pixel(x, y, cor, heroi=True, boss=False):
    s = 6 if boss else 4; pygame.draw.rect(TELA, cor, (x + 2*s, y + 3*s, 6*s, 7*s))
    pygame.draw.rect(TELA, (245, 210, 180) if heroi else cor, (x + 3*s, y, 4*s, 3*s)); pygame.draw.rect(TELA, BLK if heroi else YLW, (x + 5*s, y + s, s, s))
    if heroi:
        pygame.draw.rect(TELA, CYN, (x + 8*s, y + 2*s, s, 6*s))
    else:
        pygame.draw.rect(TELA, RED, (x + 2*s, y - s, s, s)); pygame.draw.rect(TELA, RED, (x + 6*s, y - s, s, s))
def barra(x, y, w, h, atual, maximo, cor):
    pygame.draw.rect(TELA, BLK, (x, y, w, h)); pygame.draw.rect(TELA, cor, (x, y, int(w * max(0, min(1, atual / max(1, maximo)))), h))
    pygame.draw.rect(TELA, BORD, (x, y, w, h), 1)
def gerar_horda(etapa):
        bosses = {
    5: [("Goblin Guarda", GRN, 220, 25, 22, 100, False), ("ELYTCH JAVALI", (250, 95, 55), 420, 70, 34, 800, True), ("Bruxa", PRP, 190, 25, 28, 150, False)],
    10: [("Bruxa Sombria", PRP, 380, 40, 32, 250, False), ("DRAGÃO KRIVERN", RED, 1200, 100, 44, 1500, True), ("Troll Ancestral", (95, 140, 80), 340, 45, 30, 200, False)],
    15: [("Vampiro Lorde", (160, 45, 75), 320, 50, 38, 400, False), ("HALLORUX DEUS", (255, 35, 150), 1600, 140, 55, 3000, True), ("Demônio Elite", (215, 85, 45), 350, 55, 40, 400, False)]
        }
        if etapa in bosses:
         return [{"nome": n, "cor": c, "hp": hp, "mhp": hp, "esc": es, "mesc": es, "atq": at, "pts": pt, "est": None, "boss": bs} for n, c, hp, es, at, pt, bs in bosses[etapa]]
        pool = [
            ("Slime", GRN, 155, 15, 19, 60),
            ("Goblin", (110, 170, 65), 180, 20, 23, 80),
            ("Esqueleto", WHT, 195, 25, 26, 95),
            ("Troll", (95, 140, 80), 290, 35, 29, 130),
            ("Bruxa", PRP, 175, 30, 35, 150),
            ("Vampiro", (200, 50, 75), 205, 30, 33, 165),
            ("Demônio", (230, 75, 50), 240, 40, 39, 260)
        ]
        esc = 1.0 + (etapa - 1) * 0.12; horda = []
        for _ in range(3):
            n, c, hp, es, at, pt = random.choice(pool); horda.append({"nome": n, "cor": c, "hp": int(hp*esc), "mhp": int(hp*esc), "esc": int(es*esc), "mesc": int(es*esc), "atq": int(at*esc), "pts": int(pt*esc), "est": None, "boss": False})
        return horda
def bater(grupo, idx, dano, logs, perfura=False, est=None):
    alvo = grupo[idx]
    if alvo["est"] == "MALDICAO":
        dano = int(dano * 1.3)
    if perfura or alvo["esc"] <= 0:
        alvo["hp"] -= dano
    else:
        ab = min(alvo["esc"], dano); alvo["esc"] -= ab
        alvo["hp"] -= (dano - ab)
    if est and alvo["hp"] > 0:
        alvo["est"] = est
    logs.append(f"Atingiu {alvo['nome']} (-{dano} dano)!")
    if alvo["hp"] <= 0:
        logs.append(f"*** {alvo['nome']} DERROTADO! (+{alvo['pts']} pts) ***"); pts = alvo["pts"]
        grupo.pop(idx)
        return pts
    return 0
def animar_acao(ativos, grupo, idx_ator, idx_alvo, eh_heroi=True, distancia=False, cor_proj=YLW, dano=0, perfura=False):
    for passo in range(36):
        prog = passo / 14.0 if passo < 14 else (1.0 if passo < 22 else (35 - passo) / 13.0); ox = random.randint(-6, 6) if 14 <= passo <= 21 and dano > 0 else 0
        oy = random.randint(-6, 6) if 14 <= passo <= 21 and dano > 0 else 0
        TELA.fill((58, 49, 44))
        for y_t in range(48, 215, 34):
            pygame.draw.line(TELA, (32, 26, 24), (0, y_t + oy), (LARG, y_t + oy), 2)
        pygame.draw.rect(TELA, (35, 30, 32), (0, 215 + oy, LARG, 240))
        for i, h in enumerate(ativos):
            hx_fila, hy_fila = 195 + (i % 2) * 70 + ox, 225 + i * 42 + oy
            if eh_heroi and i == idx_ator:
                if passo < 22:
                    hx, hy = 380 + ox, 260 + oy
                    if not distancia:
                        tx, ty = 720 + (idx_alvo % 2) * 75, 210 + idx_alvo * 48; hx += int((tx - hx - 60) * prog)
                        hy += int((ty - hy) * prog)
                else:
                    if distancia:
                        if passo < 28:
                            hx, hy = 380 + ox, 260 + oy
                        else:
                            p_volta = (35 - passo) / 7.0; hx = int(hx_fila + (380 + ox - hx_fila) * p_volta)
                            hy = int(hy_fila + (260 + oy - hy_fila) * p_volta)
                    else:
                        p_volta = (35 - passo) / 13.0; tx, ty = 720 + (idx_alvo % 2) * 75, 210 + idx_alvo * 48
                        sx, sy = tx - 60, ty; hx = int(hx_fila + (sx - hx_fila) * p_volta)
                        hy = int(hy_fila + (sy - hy_fila) * p_volta)
            else:
                hx, hy = hx_fila, hy_fila
            sprite_pixel(hx, hy, h["cor"], True)
        for i, ini in enumerate(grupo):
            ix, iy = 720 + (i % 2) * 75 + ox, 210 + i * 48 + oy
            if not eh_heroi and not distancia and i == idx_ator:
                tx, ty = 195 + (idx_alvo % 2) * 70, 225 + idx_alvo * 42; ix += int((tx - ix + 60) * prog)
                iy += int((ty - iy) * prog)
            sprite_pixel(ix, iy, ini["cor"], False, ini["boss"])
        sx, sy = (380, 260) if eh_heroi else (735 + (idx_alvo % 2) * 75, 225 + idx_alvo * 48); ex, ey = (735 + (idx_alvo % 2) * 75, 225 + idx_alvo * 48) if eh_heroi else (190 + (idx_alvo % 2) * 70, 225 + idx_alvo * 42)
        if distancia and passo <= 14:
            t = passo / 14.0; pygame.draw.circle(TELA, cor_proj, (int(sx + (ex - sx) * t), int(sy + (ey - sy) * t)), 9)
        if passo >= 14 and dano > 0:
            ty = int(ey - 25 - (passo - 14) * 1.5); TELA.blit(F_TIT.render(f"-{dano}", True, BLK), (ex + 2, ty + 2))
            TELA.blit(F_TIT.render(f"-{dano}", True, YLW if eh_heroi else RED), (ex, ty))
        pygame.display.flip(); pygame.event.pump()
        CLK.tick(30)
def animar_cura(ativos, grupo, alvos_idx, eh_heroi=True, valor=0):
    for passo in range(25):
        TELA.fill((58, 49, 44)); pygame.draw.rect(TELA, (35, 30, 32), (0, 215, LARG, 240))
        for i, h in enumerate(ativos):
            sprite_pixel(170 + (i % 2) * 70, 210 + i * 42, h["cor"], True)
        for i, ini in enumerate(grupo):
            sprite_pixel(720 + (i % 2) * 75, 210 + i * 48, ini["cor"], False, ini["boss"])
        if valor > 0:
            for idx in alvos_idx:
                bx, by = (180 + (idx % 2) * 70, 200 + idx * 42) if eh_heroi else (725 + (idx % 2) * 75, 200 + idx * 48); ty = int(by - passo * 1.3)
                TELA.blit(F_TIT.render(f"+{valor}", True, BLK), (bx + 2, ty + 2)); TELA.blit(F_TIT.render(f"+{valor}", True, GRN), (bx, ty))
        pygame.display.flip(); pygame.event.pump()
        CLK.tick(30)
def batalhar(ativos, pot, etapa):
    grupo, pts, alvo_idx, turno = gerar_horda(etapa), 0, 0, 0; rodada, MAX_RODADAS = 1, 15
    acoes_max, acoes_rest = 3, 3; pot_mag = 2
    avanco_turno = 0.0; turno_anterior = -1
    categoria_ativa = 0
    logs = ["Clique em um inimigo à direita para mirar e escolha sua ação!"]
    for h in ativos:
        if h["hp"] > 0:
            h["esc"] = h["mesc"]
        h["buff"], h["def"], h["carga"] = 0, False, h.get("carga", 0)
    while True:
        if not grupo:
            return pot, pts, "VENCEU"
        if not any(h["hp"] > 0 for h in ativos):
            return pot, 0, "MORREU"
        if rodada > MAX_RODADAS:
            return pot, 0, "TEMPO ESGOTADO"
        alvo_idx = min(alvo_idx, len(grupo) - 1)
        if acoes_rest <= 0:
            for i in range(len(grupo) - 1, -1, -1):
                ini = grupo[i]
                if ini["est"] in ["FOGO", "VENENO"]:
                    ef = ini["est"]; dano_ef = max(15, int(ini["mhp"] * 0.06))
                    ini["hp"] -= dano_ef; logs.append(f"{ini['nome']} sofreu {dano_ef} de {ef}!")
                    if ini["hp"] <= 0:
                        pts += ini["pts"]; logs.append(f"{ini['nome']} foi derrotado pelo efeito!")
                        grupo.pop(i)
            total_acoes = (2 if any(ini["boss"] for ini in grupo) else 3) if grupo else 0; fila_inimigos = [grupo[i % len(grupo)] for i in range(total_acoes)] if grupo else []
            for ini in fila_inimigos:
                    if ini not in grupo:
                        continue
                    vivos = [h for h in ativos if h["hp"] > 0]
                    if not vivos:
                        break
                    if ini["est"] == "GELO":
                        ini["est"] = None; logs.append(f"{ini['nome']} descongelou e gastou 1 ação!")
                        continue
                    vida = ini["hp"] / ini["mhp"]
                    if vida <= 0.35 and random.random() < 0.25:
                        cura = max(15, int(ini["mhp"] * 0.18)); ini["hp"] = min(ini["mhp"], ini["hp"] + cura)
                        animar_cura(ativos, grupo, [grupo.index(ini)], False, cura); logs.append(f"{ini['nome']} se curou! (+{cura} HP)")
                    elif ini.get("buff", 0) < ini["atq"] // 2 and random.random() < 0.15:
                        bonus = max(3, ini["atq"] // 3); ini["buff"] = ini.get("buff", 0) + bonus
                        logs.append(f"{ini['nome']} aumentou seu ataque! (+{bonus})")
                    else:
                        ah = random.choice(vivos); especial = random.random() < 0.30
                        multiplicador = 1.6 if especial else 1.0; di = max(1, int(random.randint(max(1, ini["atq"] - 2), ini["atq"] + 3) * multiplicador + ini.get("buff", 0)))
                        if ah.get("def", False):
                            di = max(1, di // 2)
                        idx_ini = grupo.index(ini); idx_ah = ativos.index(ah)
                        eh_dist_ini = any(x in ini["nome"] for x in ["Bruxa", "DRAGÃO", "HALLORUX", "Vampiro"]); animar_acao(ativos, grupo, idx_ini, idx_ah, False, eh_dist_ini, ini["cor"], di)
                        ab = min(ah["esc"], di); ah["esc"] -= ab
                        dano_hp = di - ab; ah["hp"] = max(0, ah["hp"] - dano_hp)
                        if especial:
                            logs.append(f"{ini['nome']} usou ESPECIAL em {ah['nome']} (-{di})!")
                        else:
                            logs.append(f"{ini['nome']} atacou {ah['nome']} (-{di})!")
                        if ah["hp"] <= 0:
                            logs.append(f"{ah['nome']} foi derrotado!")
            for h in ativos:
                h["def"] = False
            rodada += 1; acoes_max = 3
            acoes_rest = 3; turno += 1
            continue
        turno = turno % len(ativos)
        while ativos[turno]["hp"] <= 0:
            turno = (turno + 1) % len(ativos)
        heroi = ativos[turno]
        TELA.fill((46, 39, 36))
        for y_t in range(40, 215, 35):
            pygame.draw.line(TELA, (28, 23, 22), (0, y_t), (LARG, y_t), 2); desloc = 35 if (y_t // 35) % 2 == 0 else 0
            for x_t in range(desloc, LARG, 70):
                pygame.draw.line(TELA, (28, 23, 22), (x_t, y_t), (x_t, y_t + 35), 2)
        pygame.draw.rect(TELA, (32, 28, 30), (0, 215, LARG, 220)); pygame.draw.line(TELA, (20, 18, 20), (0, 215), (LARG, 215), 3)
        cabecalho = F_PEQ.render(f"ETAPA {etapa}/15  |  RODADA {rodada}  |  AÇÕES: {acoes_rest}/{acoes_max}", True, GOT_OURO); TELA.blit(cabecalho, (LARG - cabecalho.get_width() - 20, 15))
        hy_hud = 15
        if turno != turno_anterior:
            avanco_turno = 0.0; turno_anterior = turno
        if avanco_turno < 1.0:
            avanco_turno = min(1.0, avanco_turno + 0.08) # 0.08 é a velocidade de ida
        for i, h in enumerate(ativos):
            hx_base = 195 + (i % 2) * 70; hy_base = 235 + i * 42
            if i == turno:
                hx = int(hx_base + (380 - hx_base) * avanco_turno); hy = int(hy_base + (260 - hy_base) * avanco_turno)
                pygame.draw.ellipse(TELA, (0, 255, 200), (hx - 2, hy + 36, 48, 12), 2)
            else:
                hx, hy = hx_base, hy_base
            sprite_pixel(hx, hy, h["cor"], True)
            if i == turno:
                pygame.draw.polygon(TELA, GOT_OURO, [(hx+14, hy-14), (hx+22, hy-14), (hx+18, hy-7)])
            if i == turno:
                janela_gotica(15, hy_hud, 245, 64, GOT_OURO)
                pygame.draw.circle(TELA, GOT_SUB, (32, hy_hud + 18), 11); pygame.draw.circle(TELA, GOT_OURO, (32, hy_hud + 18), 11, 1)
                TELA.blit(F_PEQ.render(f"{h.get('carga',0)}", True, GOT_OURO), (28, hy_hud + 11))
                TELA.blit(F_MED.render(f"{h['nome'].upper()}", True, WHT), (50, hy_hud + 8))
                TELA.blit(F_PEQ.render("HP", True, GOT_BORDA), (24, hy_hud + 31)); barra(46, hy_hud + 34, 100, 6, h["hp"], h["mhp"], GOT_HP)
                TELA.blit(F_PEQ.render("MP", True, GOT_BORDA), (154, hy_hud + 31)); barra(176, hy_hud + 34, 72, 6, h["mp"], h["mmp"], GOT_MP)
                barra(24, hy_hud + 48, 224, 5, h["esc"], h["mesc"], GOT_ESC); hy_hud += 72
            else:
                janela_gotica(15, hy_hud, 195, 34, GOT_BORDA); TELA.blit(F_PEQ.render(f"{h['nome'].upper()}", True, GOT_BORDA), (24, hy_hud + 4))
                barra(24, hy_hud + 21, 118, 5, h["hp"], h["mhp"], GOT_HP); barra(148, hy_hud + 21, 52, 5, h["mp"], h["mmp"], GOT_MP)
                hy_hud += 41
        rects_ini = []
        for i, ini in enumerate(grupo):
            ix = 720 + (i % 2) * 75; iy = 225 + i * 42
            ri = pygame.Rect(ix - 5, iy - 5, 65, 75); rects_ini.append(ri)
            if i == alvo_idx:
                pygame.draw.ellipse(TELA, GOT_HP, (ix - 2, iy + 36, 48, 12), 2)
            sprite_pixel(ix, iy, ini["cor"], False, ini["boss"]); TELA.blit(F_PEQ.render(ini["nome"], True, GOT_OURO if i == alvo_idx else GRY), (ix - 10, iy - 18))
            barra(ix - 5, iy + 56, 55, 4, ini["esc"], ini["mesc"], GOT_ESC); barra(ix - 5, iy + 50, 55, 5, ini["hp"], ini["mhp"], GOT_HP)
        alvo_atual = grupo[alvo_idx]; mx, my, mw, mh = 180, 460, 640, 145
        TELA.blit(F_MED.render(f"{alvo_atual['nome'].upper()}", True, WHT), (mx + 2, my - 42)); barra(mx, my - 20, mw, 9, alvo_atual["hp"], alvo_atual["mhp"], GOT_HP)
        barra(mx, my - 10, mw, 5, alvo_atual["esc"], alvo_atual["mesc"], GOT_ESC); pygame.draw.rect(TELA, GOT_BORDA, (mx, my - 20, mw, 9), 1)
        janela_gotica(mx, my, mw, mh, GOT_BORDA)
        div_x = mx + 145; pygame.draw.line(TELA, GOT_BORDA, (div_x, my + 4), (div_x, my + mh - 4), 2)
        categorias = ["Combate", "Habilidades", "Itens", "Trocar personagem"]; rects_categorias = []
        for idx_c, cat in enumerate(categorias):
            rc_cat = pygame.Rect(mx + 8, my + 8 + idx_c * 31, 130, 27); rects_categorias.append(rc_cat)
            selecionada = idx_c == categoria_ativa
            if selecionada:
                pygame.draw.rect(TELA, GOT_SUB, rc_cat); pygame.draw.rect(TELA, GOT_OURO, rc_cat, 1)
            prefixo = "▸ " if selecionada else "  "; cor_c = GOT_OURO if selecionada else GOT_BORDA
            fonte_cat = F_CAT if idx_c == 3 else F_PEQ; TELA.blit(fonte_cat.render(prefixo + cat, True, cor_c), (rc_cat.x + 5, rc_cat.y + 7))
        col_w, row_h = 152, 36; gx, gy = div_x + 15, my + 12
        b_atq = pygame.Rect(gx, gy, col_w, row_h); b_med = pygame.Rect(gx + col_w + 8, gy, col_w, row_h)
        b_ult = pygame.Rect(gx, gy + row_h + 6, col_w, row_h); b_def = pygame.Rect(gx + col_w + 8, gy + row_h + 6, col_w, row_h)
        b_sup = pygame.Rect(gx, gy, col_w, row_h); b_pot = pygame.Rect(gx, gy, col_w, row_h)
        b_pmg = pygame.Rect(gx + col_w + 8, gy, col_w, row_h); b_fug = pygame.Rect(gx, gy + (row_h + 6)*2, col_w, row_h)
        rects_selecao = []
        if categoria_ativa == 0:  # COMBATE
            cor_ult = GOT_OURO if heroi.get("carga", 0) >= 3 else GRY; desenhar_botao("1. Golpe Fraco", b_atq, WHT)
            desenhar_botao("2. Médio (15MP)", b_med, (130, 180, 235)); desenhar_botao("3. DEVASTADOR", b_ult, cor_ult)
            desenhar_botao("7. Defender", b_def, GOT_BORDA)
        elif categoria_ativa == 1:  # HABILIDADES
            desenhar_botao("4. Habilidade (20MP)", b_sup, (110, 155, 220)); TELA.blit(F_PEQ.render("Habilidade especial da classe", True, GOT_BORDA), (gx, gy + 48))
            TELA.blit(F_PEQ.render("Cura, proteção ou bônus de ataque", True, GOT_BORDA), (gx, gy + 68))
        elif categoria_ativa == 2:  # ITENS
            desenhar_botao(f"5. Poção HP ({pot})", b_pot, (115, 185, 130)); desenhar_botao(f"6. +Ação ({pot_mag})", b_pmg, (195, 125, 175))
        else:  # TROCAR PERSONAGEM
            TELA.blit(F_PEQ.render("Escolha um membro da sua equipe:", True, GOT_BORDA), (gx, gy - 2))
            for idx_h, membro in enumerate(ativos):
                col = idx_h % 2; lin = idx_h // 2
                rh = pygame.Rect(gx + col * 160, gy + 22 + lin * 32, 152, 28); rects_selecao.append((rh, idx_h))
                vivo = membro["hp"] > 0; atual = idx_h == turno
                cor_borda = GOT_OURO if atual else (GOT_BORDA if vivo else GRY); pygame.draw.rect(TELA, GOT_SUB, rh)
                pygame.draw.rect(TELA, cor_borda, rh, 2 if atual else 1); nome = membro["nome"] + (" (KO)" if not vivo else "")
                cor_nome = GOT_OURO if atual else (WHT if vivo else GRY); TELA.blit(F_PEQ.render(nome, True, cor_nome), (rh.x + 6, rh.y + 1))
                TELA.blit(F_PEQ.render(f"HP {membro['hp']}/{membro['mhp']}", True, GOT_HP if vivo else GRY), (rh.x + 6, rh.y + 14))
        desenhar_botao("0. Fugir", b_fug, GRY)
        if logs:
            ultimo_log = F_PEQ.render(logs[-1], True, GOT_BORDA); TELA.blit(ultimo_log, ((LARG - ultimo_lo
