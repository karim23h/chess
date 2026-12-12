# son = int(input("Uch xonali son kiriting: "))
# birlik = son % 10
# onlik =(son//10)%10
# yuzlik =son //100
#
# match yuzlik:
#     case 1:
#         print("bir yuzz" , end ='')
#     case 2:
#         print("ikki yuz" , end ='')
#     case 3:
#         print("uch yuz" , end ='')
#     case 4:
#         print("to'rt yuz" , end ='')
#     case 5:
#         print("besh yuz" , end ='')
#     case 6:
#         print("olti yuz" , end ='')
#     case 7:
#         print("yetti yuz" , end ='')
#     case 8:
#         print("sakkiz yuz" , end ='')
#     case 9:
#         print("to'qqiz yuz" , end ='')
from unittest import case

# #case1
#
# day = int(input ("KUn raqamnin kiriting (1-7): " ))
# match day:
#     case 1: print("DUSHANBA")
#     case 2: print("SESHANBA")
#     case 3: print("CHORSHANBA")
#     case 4: print("PAYSHANBA")
#     case 5: print("JUMA")
#     case 6: print("SHANBA")
#     case 7: print("YAKSHANBA")
#     case _: print("Xato: 1-7 oralig'ida son kiriting ")


# #case2
# k = int(input("Baho raqamini kiriting (1-5)z: "))
# match k:
#     case 1: print("yomon")
#     case 2: print("qoniqarsiz")
#     case 3: print("qoniqarli")
#     case 4: print("yaxshi")
#     case 5: print("a'lo")
#     case _: print("xato")

# #case3
# oy =int(input("Oy raqamini kiriting (1-12): "))
# match oy:
#     case 12 | 1 | 2: print("qish")
#     case 3 | 4 | 5: print("bahor")
#     case 6 | 7 | 8: print("yoz")
#     case 9 | 10 | 11: print("kuz")
#     case _: print("Xato: 1-12 oralig'ida son kiriting")



# #case4
# oy =int(input("Oy raqamini kiriting (1-12): "))
# match oy:
#     case 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12: print("31 kun")
#     case 4 | 6 | 9 | 11:                                   print("30 kun")
#     case 2:                                                print("28 ku (kabisa yilida 29")
#     case _: print("Xato: 1-12 oralig'ida son kiriting")
#
#
# # case5:
# a =float(input("A sonini kiriting: "))
# b =float(input("B sonini kiriting: "))
# amal =int(input("Amal (1-qo'shish, 2-ayirish, 3-bo'lish, 4-ko'paytirish):     "))
# match amal:
#     case 1: print(f"Natija: {a+b}")
#     case 2: print(f"Natija: {a-b}")
#     case 3:
#         if b != 0:
#             print(f"Natija: {a / b}")
#          else:
#             print("Xato: nolga bo'lish mumkin emas")
#     case 4: print(f"Natija: {a*b}")
#     case _: print("Xato : 1-4 oralig'ida amaml kiriting")











#
# # case11
# c =input("Lokatr yo'nalishi (s/j/q/g): ").lower()
# k1 =int(input("Birinchi buyruq (0-o'nga, 1-chapga, 2-180): "))
# k2 = int(input("Ikkinchi buyruq (0-o'nga, 1-chapga, 2-180): "))
#
# chapga ={"s": "g", "g": "j", "j": "q", "q": "s"}
# onga ={"s": "q", "q": "j", "j":"g", "g": "s"}
# teskari ={"s": "j", "j": "s", "q":"g", "g":"q"}
#
# match k1:
#     case 0:
#         c =onga[c]
#     case 1:
#         c =chapga[c]
#     case 2:
#         c=teskari[c]
#     case _:
#         pass
#
# match k2:
#     case 0:
#         c=onga[c]
#     case 1:
#         c=chapga[c]
#     case 2:
#         c=teskari[c]
#     case _:
#         pass
# print(f"Lokatr yo'nalishi: {c}")


#
# #case12
# pi = 3.14
# element =int(input("Element raqamini kiriting:(1-raduis, 2-diametr, 3-uzunlik, 4-yuza):"))
# qiymat = float(input("Qiymatini kiriting: "))
#
# match element:
#     case 1:
#         R = qiymat
#         print(f"Diametr D ={2*R}, Uzunlik L={2*pi*R:.4f}, Yuza S = {pi*R**2:.4f}")
#     case 2:
#         R =qiymat / 2
#         print(f"Raduis R ={R}, Uzunlik L ={2*pi*R:.4f}, Yuza S = {pi*R**2:.4f}")
#     case 3:
#         R =qiymat / (2*pi)
#         print(f"Radius R ={R:.4f}, Diametr D ={2*R:.4f}, Yuza S = {pi*R**2:.4f}")
#     case 4:
#         R =(qiymat /pi) **0.5
#         print(f"Raduis R ={R:.4f}, Diametr D ={2*R:4f}, Yuza S = {2*pi*R:.4f} ")
#     case _:
#         print("Xato: 1-4 oralig'ida element kiriting: ")
#


#
# kichik =list("abcdefghijklmnopqrstuvwxyz")
# katta =list("ABCDEFGHUJKLMNOPQRSTUVWXYZ")
# print("\nNima qilmoqchisiz?")
# print("1 - shifrlash (matnni yashirish)")
# print("2- deshifrlash (matnni ochish)")
#
#
#
# tanlov =input("\ntanlovingiz (1 yoki 2):")
# matn =input("Matningizni kiriting:")
# kalit =int(input("Kalitni kiriting(0_25):"))
#
#
#
# match tanlov:
#
#
#     case "1":
#         kichik_shifr = {kichik[i] : kichik[(i + kalit) % 26] for i in range(26)}
#         katta_shifr = {katta[i]: katta [(i + kalit) % 26] for i in range(26)}
#
#     case "2":
#         kichik_shifr = { kichik[i] : kichik[(i - kalit) % 26] for i in range(26) }
#         katta_shifr = {katta[i]: katta [(i - kalit) % 26] for i in range(26)}
#
#     case _:
#         print("\n❌ Notog'ri tanlov! Faqat  1 yoki 2 kiriting.")
#         kichik_shifr ={}
#         katta_shifr ={}
#
#
#
#
# natija_list=[
#     kichik_shifr[harf] if harf in kichik_shifr else
#     katta_shifr [harf] if harf in katta_shifr else
#     harf
#     for harf in matn
# ]
#
# natija ="".join(natija_list)
#
# match tanlov:
#     case "1":
#         print("\n✅ Shifrlangan matn :", natija)
#     case "2":
#         print("\n✅ Deshifrlangan matn :", natija)
#
# print("       Dastur tugadi!")


#code 3
# i =1
# while i<6:
#     print(i)
#     if i ==3:
#         break
#     i +=1

#code4
# i =0
# while i < 6:
#     i=i+1
#     if i ==3:
#         continue
#     print(i)

#CODE 5
# i =1
# while i>7:
#     print(i)
#     i=i+1
# else:
#     print(f"{i} endi 6 dan kichik emas")


#code 6
# i =1
# while i <= 10:
#     if i % 2 == 0:
#         print(i)
#     i +=1


#code 7
# i =1
# yigindi =0
# while i <= 5:
#     yigindi +=1
#     i+=1
# print("Yig'indi", yigindi)

#code 8
# javob =""
# while javob != "ha":
#     javob = input("Davom etasizmi? (ha/yoq): ")
# print("Yaxshi, davom etamiz!")


#code 9
# i =1
# while i < 6:
#     if i ==3:
#         print("3 topildi,to'xtatildi!")
#         break
#     i +=1
# else:
#     print("3 topilmadi")

#code 10
# i =1
# while i <= 3:
#     j =1
#     while j <= 3:
#         print(f"{i} * {j} = {i * j}")
#         j +=1
#     i+=1


# -*- coding: utf-8 -*-
"""
MOSHINA O'YINI  (PyCharm uchun)

O'rnatish:   pip install pygame
Ishga tushirish: oyin.py ni ochib, Run tugmasini bosing.

Boshqaruv:  <- -> ^ v  yoki  A D W S
            ESC - o'yinni tugatib menyuga qaytish
            R   - o'yin tugagach qayta boshlash

Daraxtga tegsangiz - yutqazasiz!
Tangalarni yig'ing, vazifalarni bajaring, yangi moshina (skin) va xaritalar oching.
"""
import json
import os
import random
import sys

import pygame

W, H = 480, 720
FPS = 60
ROAD_L, ROAD_R = 80, 400
SAVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "oyin_data.json")

# ----------------------------------------------------------------- ma'lumotlar
SKINS = [  # (nomi, rang, narxi)
    ("Qizil", (220, 40, 40), 0),
    ("Ko'k", (40, 100, 230), 30),
    ("Sariq", (240, 200, 30), 30),
    ("Yashil", (40, 190, 90), 50),
    ("Binafsha", (150, 70, 200), 50),
    ("Oq", (240, 240, 240), 80),
    ("Qora", (35, 35, 40), 100),
]

MAPS = [  # xaritalar
    {"name": "O'rmon", "grass": (40, 140, 60), "road": (60, 60, 65), "crown": (20, 100, 30),
     "trunk": (90, 60, 30), "cost": 0, "snow": False, "night": False},
    {"name": "Cho'l", "grass": (225, 195, 120), "road": (85, 75, 65), "crown": (130, 160, 60),
     "trunk": (120, 80, 40), "cost": 40, "snow": False, "night": False},
    {"name": "Qish", "grass": (230, 240, 250), "road": (90, 95, 105), "crown": (30, 110, 80),
     "trunk": (80, 55, 35), "cost": 60, "snow": True, "night": False},
    {"name": "Tun", "grass": (15, 40, 30), "road": (30, 30, 40), "crown": (10, 70, 40),
     "trunk": (50, 35, 25), "cost": 100, "snow": False, "night": True},
]

MISSIONS = [  # (matn, tur, maqsad, mukofot)
    ("Bir o'yinda 300 ball to'plang", "score", 300, 20),
    ("Bir o'yinda 10 ta tanga yig'ing", "coins", 10, 15),
    ("45 soniya daraxtga tegmay yuring", "time", 45, 25),
    ("5 marta o'ynang", "games", 5, 20),
    ("Bir o'yinda 1000 ball to'plang", "score", 1000, 60),
    ("Bir o'yinda 25 ta tanga yig'ing", "coins", 25, 40),
    ("2 daqiqa tirik qoling", "time", 120, 80),
]


def load():
    d = {"records": [], "coins": 0, "unlocked_skins": [0], "unlocked_maps": [0],
         "skin": 0, "map": 0, "done": [], "games": 0}
    try:
        with open(SAVE, encoding="utf-8") as f:
            d.update(json.load(f))
    except (OSError, ValueError):
        pass
    return d


def save():
    try:
        with open(SAVE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError:
        pass


data = load()

# ----------------------------------------------------------------- pygame
pygame.init()
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Moshina o'yini")
clock = pygame.time.Clock()
F_BIG = pygame.font.SysFont("arial", 46, bold=True)
F_MID = pygame.font.SysFont("arial", 26, bold=True)
F_SM = pygame.font.SysFont("arial", 19)

mouse = (0, 0)
click = False

# tun xaritasi uchun faralar nuri
LIGHT = pygame.Surface((160, 280), pygame.SRCALPHA)
pygame.draw.polygon(LIGHT, (255, 255, 160, 70), [(60, 280), (100, 280), (160, 0), (0, 0)])


def text(s, font, color, center=None, topleft=None):
    img = font.render(s, True, color)
    r = img.get_rect()
    if center:
        r.center = center
    if topleft:
        r.topleft = topleft
    screen.blit(img, r)


def button(rect, label, enabled=True):
    r = pygame.Rect(rect)
    hover = r.collidepoint(mouse)
    col = (70, 130, 220) if enabled else (90, 90, 100)
    if hover and enabled:
        col = (100, 160, 250)
    pygame.draw.rect(screen, col, r, border_radius=12)
    pygame.draw.rect(screen, (255, 255, 255), r, 2, border_radius=12)
    text(label, F_MID, (255, 255, 255), center=r.center)
    return click and hover and enabled


# ----------------------------------------------------------------- chizish
def draw_car(surf, cx, top, color, scale=1.0):
    w, h = int(40 * scale), int(70 * scale)
    x = int(cx - w / 2)
    wheel_w, wheel_h = int(7 * scale), int(16 * scale)
    for wx in (x - wheel_w + 2, x + w - 2):
        for wy in (top + int(8 * scale), top + h - int(24 * scale)):
            pygame.draw.rect(surf, (15, 15, 15), (wx, wy, wheel_w, wheel_h), border_radius=3)
    pygame.draw.rect(surf, color, (x, top, w, h), border_radius=int(10 * scale))
    dark = tuple(max(0, c - 70) for c in color)
    pygame.draw.rect(surf, dark, (x + int(5 * scale), top + int(14 * scale), w - int(10 * scale), int(14 * scale)),
                     border_radius=4)
    pygame.draw.rect(surf, dark, (x + int(5 * scale), top + int(44 * scale), w - int(10 * scale), int(10 * scale)),
                     border_radius=4)
    pygame.draw.circle(surf, (255, 255, 150), (x + int(8 * scale), top + int(3 * scale)), max(2, int(4 * scale)))
    pygame.draw.circle(surf, (255, 255, 150), (x + w - int(8 * scale), top + int(3 * scale)), max(2, int(4 * scale)))


def draw_tree(surf, cx, cy, mp, scale=1.0):
    r = int(26 * scale)
    pygame.draw.rect(surf, mp["trunk"], (cx - int(5 * scale), cy + int(8 * scale), int(10 * scale), int(20 * scale)))
    pygame.draw.circle(surf, mp["crown"], (cx, cy), r)
    lighter = tuple(min(255, c + 30) for c in mp["crown"])
    pygame.draw.circle(surf, lighter, (cx - int(8 * scale), cy - int(8 * scale)), int(12 * scale))
    if mp["snow"]:
        pygame.draw.circle(surf, (255, 255, 255), (cx, cy - int(14 * scale)), int(11 * scale))


# ----------------------------------------------------------------- o'yin holati
S = {"state": "menu"}
g = {}
result = {}


def new_game():
    global g
    mp = MAPS[data["map"]]
    g = {
        "px": W / 2, "py": 580.0, "dist": 0.0, "time": 0.0, "coins": 0,
        "trees": [], "coinlist": [], "side": [],
        "spawn": 0.6, "cspawn": 1.5, "sspawn": 0.0,
        "toast": None, "toast_t": 0.0,
        "snow": [[random.randint(0, W), random.randint(0, H), random.uniform(40, 100)] for _ in range(70)]
        if mp["snow"] else [],
        "done_now": [],
    }
    for y in range(-60, H, 90):
        add_side_tree(y)
    S["state"] = "game"


def add_side_tree(y=-60):
    x = random.randint(12, 55) if random.random() < 0.5 else random.randint(425, 468)
    g["side"].append([x, y])


def current_score():
    return int(g["dist"] / 30)


def check_missions(games_changed=False):
    stats = {"score": current_score(), "coins": g["coins"], "time": g["time"], "games": data["games"]}
    for i, (label, kind, target, reward) in enumerate(MISSIONS):
        if i in data["done"]:
            continue
        if stats[kind] >= target:
            data["done"].append(i)
            data["coins"] += reward
            g["toast"] = f"Vazifa bajarildi! +{reward} tanga"
            g["toast_t"] = 3.0
            g["done_now"].append(label)


def end_game(crashed=True):
    score = current_score()
    data["coins"] += g["coins"]
    data["games"] += 1
    check_missions()
    data["records"].append(score)
    data["records"] = sorted(data["records"], reverse=True)[:5]
    save()
    result.update(score=score, coins=g["coins"], time=g["time"],
                  best=data["records"][0], new_record=(data["records"][0] == score and score > 0),
                  done=list(g["done_now"]))
    S["state"] = "gameover" if crashed else "menu"


def update_game(dt):
    keys = pygame.key.get_pressed()
    speed = 300 + min(g["time"] * 6, 420)
    g["time"] += dt
    g["dist"] += speed * dt

    mv = 330 * dt
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        g["px"] -= mv
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        g["px"] += mv
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        g["py"] -= mv * 0.6
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        g["py"] += mv * 0.6
    g["px"] = max(ROAD_L + 22, min(ROAD_R - 22, g["px"]))
    g["py"] = max(380, min(640, g["py"]))

    # daraxtlar (to'siqlar)
    g["spawn"] -= dt
    if g["spawn"] <= 0:
        x1 = random.randint(ROAD_L + 30, ROAD_R - 30)
        g["trees"].append([x1, -60])
        if random.random() < 0.3:
            x2 = random.randint(ROAD_L + 30, ROAD_R - 30)
            if abs(x2 - x1) >= 120:
                g["trees"].append([x2, -60 - random.randint(60, 200)])
        g["spawn"] = random.uniform(0.7, 1.2) * max(0.5, 1.0 - g["time"] / 150) * (330 / speed) * 1.3

    # tangalar
    g["cspawn"] -= dt
    if g["cspawn"] <= 0:
        cx = random.randint(ROAD_L + 25, ROAD_R - 25)
        cy = -30
        if not any(abs(t[0] - cx) < 50 and abs(t[1] - cy) < 90 for t in g["trees"]):
            g["coinlist"].append([cx, cy])
        g["cspawn"] = random.uniform(1.0, 2.2)

    # yon daraxtlar (bezak)
    g["sspawn"] -= dt
    if g["sspawn"] <= 0:
        add_side_tree()
        g["sspawn"] = random.uniform(0.25, 0.55) * (300 / speed)

    for lst in (g["trees"], g["coinlist"], g["side"]):
        for it in lst:
            it[1] += speed * dt
    g["trees"] = [t for t in g["trees"] if t[1] < H + 80]
    g["coinlist"] = [c for c in g["coinlist"] if c[1] < H + 40]
    g["side"] = [s for s in g["side"] if s[1] < H + 80]

    for sn in g["snow"]:
        sn[1] += sn[2] * dt
        if sn[1] > H:
            sn[0], sn[1] = random.randint(0, W), -5

    car = pygame.Rect(int(g["px"]) - 17, int(g["py"]) - 30, 34, 60)

    # tanga yig'ish
    for c in g["coinlist"][:]:
        if car.colliderect(pygame.Rect(c[0] - 12, c[1] - 12, 24, 24)):
            g["coinlist"].remove(c)
            g["coins"] += 1

    check_missions()
    if g["toast_t"] > 0:
        g["toast_t"] -= dt

    # daraxtga tegdimi?
    for t in g["trees"]:
        if car.colliderect(pygame.Rect(t[0] - 22, t[1] - 22, 44, 44)):
            end_game(True)
            return


def draw_game():
    mp = MAPS[data["map"]]
    screen.fill(mp["grass"])
    pygame.draw.rect(screen, mp["road"], (ROAD_L, 0, ROAD_R - ROAD_L, H))
    pygame.draw.rect(screen, (240, 240, 240), (ROAD_L, 0, 5, H))
    pygame.draw.rect(screen, (240, 240, 240), (ROAD_R - 5, 0, 5, H))
    off = int(g["dist"]) % 70
    for y in range(-70, H, 70):
        pygame.draw.rect(screen, (230, 230, 120), (W // 2 - 3, y + off, 6, 36))

    for s in g["side"]:
        draw_tree(screen, int(s[0]), int(s[1]), mp, 0.9)
    for c in g["coinlist"]:
        pygame.draw.circle(screen, (255, 200, 0), (int(c[0]), int(c[1])), 12)
        pygame.draw.circle(screen, (255, 235, 120), (int(c[0]), int(c[1])), 7)
    for t in g["trees"]:
        draw_tree(screen, int(t[0]), int(t[1]), mp)

    if mp["night"]:
        screen.blit(LIGHT, (int(g["px"]) - 80, int(g["py"]) - 270))
    draw_car(screen, g["px"], g["py"] - 35, SKINS[data["skin"]][1])

    for sn in g["snow"]:
        pygame.draw.circle(screen, (255, 255, 255), (int(sn[0]), int(sn[1])), 2)

    if mp["night"]:
        dark = pygame.Surface((W, H), pygame.SRCALPHA)
        dark.fill((0, 0, 20, 90))
        screen.blit(dark, (0, 0))

    # ko'rsatkichlar
    pygame.draw.rect(screen, (0, 0, 0, 120), (0, 0, W, 40))
    text(f"Ball: {current_score()}", F_SM, (255, 255, 255), topleft=(10, 9))
    text(f"Tanga: {g['coins']}", F_SM, (255, 220, 60), topleft=(150, 9))
    text(f"Vaqt: {int(g['time'])}s", F_SM, (255, 255, 255), topleft=(270, 9))
    best = data["records"][0] if data["records"] else 0
    text(f"Rekord: {best}", F_SM, (160, 255, 160), topleft=(375, 9))
    if g["toast_t"] > 0 and g["toast"]:
        pygame.draw.rect(screen, (30, 30, 30), (50, 60, W - 100, 36), border_radius=10)
        text(g["toast"], F_SM, (120, 255, 120), center=(W // 2, 78))


# ----------------------------------------------------------------- ekranlar
def bg():
    screen.fill((25, 30, 45))
    for i in range(0, H, 60):
        pygame.draw.rect(screen, (30, 36, 54), (0, i, W, 30))


def screen_menu():
    bg()
    text("MOSHINA", F_BIG, (255, 220, 60), center=(W // 2, 90))
    text("O'YINI", F_BIG, (255, 255, 255), center=(W // 2, 140))
    draw_car(screen, W // 2, 180, SKINS[data["skin"]][1], 1.4)
    text(f"Tanga: {data['coins']}", F_MID, (255, 220, 60), center=(W // 2, 300))
    if button((140, 340, 200, 50), "O'ynash"):
        new_game()
    if button((140, 400, 200, 50), "Moshinalar"):
        S["state"] = "skins"
    if button((140, 460, 200, 50), "Xaritalar"):
        S["state"] = "maps"
    if button((140, 520, 200, 50), "Vazifalar"):
        S["state"] = "missions"
    if button((140, 580, 200, 50), "Rekordlar"):
        S["state"] = "records"
    if button((140, 640, 200, 50), "Chiqish"):
        pygame.quit()
        sys.exit()


def screen_gameover():
    draw_game()
    ov = pygame.Surface((W, H), pygame.SRCALPHA)
    ov.fill((0, 0, 0, 170))
    screen.blit(ov, (0, 0))
    text("O'YIN TUGADI!", F_BIG, (255, 80, 80), center=(W // 2, 130))
    text("Siz daraxtga urildingiz", F_SM, (230, 230, 230), center=(W // 2, 175))
    text(f"Ball: {result['score']}", F_MID, (255, 255, 255), center=(W // 2, 230))
    text(f"Tanga: +{result['coins']}", F_MID, (255, 220, 60), center=(W // 2, 270))
    text(f"Vaqt: {int(result['time'])} soniya", F_MID, (255, 255, 255), center=(W // 2, 310))
    text(f"Eng yaxshi: {result['best']}", F_MID, (160, 255, 160), center=(W // 2, 350))
    y = 385
    if result["new_record"]:
        text("YANGI REKORD!", F_MID, (255, 200, 0), center=(W // 2, y))
        y += 35
    for d in result["done"]:
        text("Bajarildi: " + d, F_SM, (120, 255, 120), center=(W // 2, y))
        y += 26
    if button((140, 520, 200, 50), "Qayta boshlash"):
        new_game()
    if button((140, 585, 200, 50), "Menyu"):
        S["state"] = "menu"


def screen_skins():
    bg()
    text("MOSHINALAR", F_BIG, (255, 255, 255), center=(W // 2, 50))
    text(f"Tanga: {data['coins']}", F_MID, (255, 220, 60), center=(W // 2, 100))
    for i, (name, color, cost) in enumerate(SKINS):
        col, row = i % 4, i // 4
        cx = 65 + col * 117
        top = 150 + row * 200
        r = pygame.Rect(cx - 52, top - 10, 104, 180)
        pygame.draw.rect(screen, (45, 55, 80), r, border_radius=10)
        if data["skin"] == i:
            pygame.draw.rect(screen, (255, 220, 60), r, 3, border_radius=10)
        draw_car(screen, cx, top + 5, color, 1.0)
        unlocked = i in data["unlocked_skins"]
        label = "Tanlangan" if data["skin"] == i else ("Tanlash" if unlocked else f"{cost} tanga")
        text(name, F_SM, (255, 255, 255), center=(cx, top + 90))
        text(label, F_SM, (200, 200, 200) if unlocked else (255, 220, 60), center=(cx, top + 118))
        if click and r.collidepoint(mouse):
            if unlocked:
                data["skin"] = i
                save()
            elif data["coins"] >= cost:
                data["coins"] -= cost
                data["unlocked_skins"].append(i)
                data["skin"] = i
                save()
    if button((140, 640, 200, 50), "Orqaga"):
        S["state"] = "menu"


def screen_maps():
    bg()
    text("XARITALAR", F_BIG, (255, 255, 255), center=(W // 2, 50))
    text(f"Tanga: {data['coins']}", F_MID, (255, 220, 60), center=(W // 2, 100))
    for i, mp in enumerate(MAPS):
        col, row = i % 2, i // 2
        r = pygame.Rect(30 + col * 220, 140 + row * 230, 200, 210)
        pygame.draw.rect(screen, (45, 55, 80), r, border_radius=10)
        if data["map"] == i:
            pygame.draw.rect(screen, (255, 220, 60), r, 3, border_radius=10)
        prev = pygame.Rect(r.x + 10, r.y + 10, 180, 130)
        pygame.draw.rect(screen, mp["grass"], prev)
        pygame.draw.rect(screen, mp["road"], (prev.x + 55, prev.y, 70, prev.h))
        draw_tree(screen, prev.x + 25, prev.y + 40, mp, 0.7)
        draw_tree(screen, prev.x + 155, prev.y + 90, mp, 0.7)
        unlocked = i in data["unlocked_maps"]
        label = "Tanlangan" if data["map"] == i else ("Tanlash" if unlocked else f"{mp['cost']} tanga")
        text(mp["name"], F_MID, (255, 255, 255), center=(r.centerx, r.y + 158))
        text(label, F_SM, (200, 200, 200) if unlocked else (255, 220, 60), center=(r.centerx, r.y + 188))
        if click and r.collidepoint(mouse):
            if unlocked:
                data["map"] = i
                save()
            elif data["coins"] >= mp["cost"]:
                data["coins"] -= mp["cost"]
                data["unlocked_maps"].append(i)
                data["map"] = i
                save()
    if button((140, 640, 200, 50), "Orqaga"):
        S["state"] = "menu"


def screen_missions():
    bg()
    text("VAZIFALAR", F_BIG, (255, 255, 255), center=(W // 2, 50))
    for i, (label, kind, target, reward) in enumerate(MISSIONS):
        r = pygame.Rect(25, 100 + i * 70, W - 50, 60)
        done = i in data["done"]
        pygame.draw.rect(screen, (40, 90, 60) if done else (45, 55, 80), r, border_radius=10)
        text(label, F_SM, (255, 255, 255), topleft=(r.x + 12, r.y + 8))
        text("Bajarildi" if done else f"Mukofot: {reward} tanga", F_SM,
             (140, 255, 140) if done else (255, 220, 60), topleft=(r.x + 12, r.y + 33))
    if button((140, 640, 200, 50), "Orqaga"):
        S["state"] = "menu"


def screen_records():
    bg()
    text("REKORDLAR", F_BIG, (255, 255, 255), center=(W // 2, 60))
    if not data["records"]:
        text("Hali rekord yo'q. O'ynang!", F_MID, (200, 200, 200), center=(W // 2, 300))
    for i, sc in enumerate(data["records"]):
        r = pygame.Rect(60, 130 + i * 70, W - 120, 56)
        pygame.draw.rect(screen, (45, 55, 80), r, border_radius=10)
        text(f"{i + 1}-o'rin", F_MID, (255, 220, 60), topleft=(r.x + 15, r.y + 12))
        text(f"{sc} ball", F_MID, (255, 255, 255), topleft=(r.x + 190, r.y + 12))
    text(f"O'ynalgan o'yinlar: {data['games']}", F_SM, (200, 200, 200), center=(W // 2, 520))
    if button((140, 640, 200, 50), "Orqaga"):
        S["state"] = "menu"


# ----------------------------------------------------------------- asosiy sikl
def main():
    global mouse, click
    while True:
        dt = min(clock.tick(FPS) / 1000, 0.05)
        click = False
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                save()
                pygame.quit()
                sys.exit()
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                click = True
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    if S["state"] == "game":
                        end_game(False)
                    elif S["state"] != "menu":
                        S["state"] = "menu"
                if e.key == pygame.K_r and S["state"] == "gameover":
                    new_game()
        mouse = pygame.mouse.get_pos()

        st = S["state"]
        if st == "menu":
            screen_menu()
        elif st == "game":
            update_game(dt)
            if S["state"] == "game":
                draw_game()
        elif st == "gameover":
            screen_gameover()
        elif st == "skins":
            screen_skins()
        elif st == "maps":
            screen_maps()
        elif st == "missions":
            screen_missions()
        elif st == "records":
            screen_records()
        pygame.display.flip()


if __name__ == "__main__":
    main()
