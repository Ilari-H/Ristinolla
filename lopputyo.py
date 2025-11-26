import os

import pygame


def clear():
    os.system("clear")


clear()  # Siivotaan pygame consoli pommitus
print("\nProjektin tehnys: Ilari Holopainen\n")

pygame.init()

# Sovelluksen caption
pygame.display.set_caption("Ristinolla | Minimax")

# Värit
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Luadaan ruutu
WINDOW_SIZE = 600
WINDOW_WIDTH = WINDOW_SIZE
WINDOW_HEIGHT = WINDOW_SIZE
BLOCK_SIZE = int(WINDOW_SIZE / 3)  # Grid koko 3x3 elikkä /3
SCREEN = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))


# Pelin visuaalinen puoli
def drawGrid():  # Luodaan grid ruutuun
    SCREEN.fill(BLACK)
    for x in range(0, WINDOW_WIDTH, BLOCK_SIZE):
        for y in range(0, WINDOW_HEIGHT, BLOCK_SIZE):
            rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(SCREEN, WHITE, rect, 1)


def drawCross(grid):
    # lasketaan gridin ylä ja ala reunat
    x = (grid[0] - 1) * BLOCK_SIZE
    y = (grid[1] - 1) * BLOCK_SIZE

    top_left = (x, y)
    bottom_right = (x + BLOCK_SIZE, y + BLOCK_SIZE)
    top_right = (x + BLOCK_SIZE, y)
    bottom_left = (x, y + BLOCK_SIZE)

    pygame.draw.line(
        SCREEN, BLUE, top_left, bottom_right, 3
    )  # canvas, color, corner top, corner bottom, line thickness
    pygame.draw.line(
        SCREEN, BLUE, top_right, bottom_left, 3
    )  # canvas, color, corner top, corner bottom, line thickness
    pygame.display.update()  # päivitetään ruutu


def drawCircle(grid):
    pygame.draw.circle(
        SCREEN,
        RED,
        (grid[0] * BLOCK_SIZE - BLOCK_SIZE / 2, grid[1] * BLOCK_SIZE - BLOCK_SIZE / 2),
        BLOCK_SIZE / 2,
        3,
    )  # canvas, color, centerpoint, size, line thickness
    pygame.display.update()


# Pelilogiikka
def checkGrid(pos):
    grid = []
    # tarkastetaan liikeen x ja y koordinaatit ja katsotaan mihin gridiin ne osuu
    for x in range(2):
        if pos[x] in range(0, BLOCK_SIZE):
            grid.append(1)
        elif pos[x] in range(BLOCK_SIZE, BLOCK_SIZE * 2):
            grid.append(2)
        elif pos[x] in range(BLOCK_SIZE * 2, WINDOW_SIZE):
            grid.append(3)
    if grid in used_grids:
        return [0, 0]
    else:
        return grid


def checkWin(p, grids):
    winning_combos = [
        # rows
        [[1, 1], [1, 2], [1, 3]],
        [[2, 1], [2, 2], [2, 3]],
        [[3, 1], [3, 2], [3, 3]],
        # columns
        [[1, 1], [2, 1], [3, 1]],
        [[1, 2], [2, 2], [3, 2]],
        [[1, 3], [2, 3], [3, 3]],
        # diagonals
        [[1, 1], [2, 2], [3, 3]],
        [[1, 3], [2, 2], [3, 1]],
    ]

    # tarkastetaan jos pelaajan liikeet on samankaltaisia kuin voitto listassa
    for combo in winning_combos:
        if all(pos in grids for pos in combo):
            if p:
                p = 1
            else:
                p = 2
            print("Player", p, "won")  # onnitellaan pelaajaa x
            return True  # palautetaan että peli on ohi
    if (
        len(used_grids) == 9
    ):  # tarkastetaan jos liikeitä on 9 jolloin pelin tilanne on tasapeli
        print("Draw")
        return True  # palautetaan että peli on ohi


def resetGame():
    global p1_grids, p2_grids, used_grids, player_turn  # haetaan tarvittavat arvot
    drawGrid()  # piiretään grid uudelleen
    pygame.display.update()  # päivitetään ruutu
    # resetoidaan listat ja arvot
    p1_grids = []
    p2_grids = []
    used_grids = []
    player_turn = False


# Minimax algorithm
def evaluateBoard(p1, p2):
    winning_combos = [
        # Rows
        [[1, 1], [1, 2], [1, 3]],
        [[2, 1], [2, 2], [2, 3]],
        [[3, 1], [3, 2], [3, 3]],
        # colums
        [[1, 1], [2, 1], [3, 1]],
        [[1, 2], [2, 2], [3, 2]],
        [[1, 3], [2, 3], [3, 3]],
        # diagonals
        [[1, 1], [2, 2], [3, 3]],
        [[1, 3], [2, 2], [3, 1]],
    ]

    for combo in winning_combos:
        if all(c in p2 for c in combo):  # tarkastetaan jos botti P2 voitti
            return +10  # palautetaan tuloksen olevan hyvä botille

        if all(c in p1 for c in combo):  # tarkastetaan jos pelaaja P1 voitti
            return -10  # palautetaan tuloksen olevan huono botille
    return 0  # palautetaan neutraali tilanne


def bestMove(p1, p2):
    best_score = -float("inf")  # Aloitetaan huonoimmalla mahdollisella tuloksella
    best_move = None  # Tänne tallennetaan paras löydetty siirto

    # Käydään koko 3x3 lauta läpi
    for x in range(1, 4):
        for y in range(1, 4):
            move = [x, y]  # Mahdollinen siirto
            # Tarkista, että ruutu on tyhjä
            if move not in p1 and move not in p2:
                # Simuloidaan siirto botille
                new_p2 = p2 + [move]
                # Lasketaan siirron arvo minimax-algoritmilla
                score = minimax(p1, new_p2, False)

                # Jos siirron tulos on parempi, päivitetään paras siirto
                if score > best_score:
                    best_score = score
                    best_move = move

    return best_move  # Palautetaan paras siirto botille


def minimax(p1, p2, maximizing):
    # Arvioidaan laudan tila
    score = evaluateBoard(p1, p2)
    # Palautetaan tulos jos joku voitti
    if score == 10 or score == -10:
        return score

    # Jos lauta on täynnä = tasapeli
    if len(p1) + len(p2) == 9:
        return 0

    # botin vuoro (maximizing = True)
    if maximizing:
        best = -float("inf")  # Haetaan maksimaalista tulosta
        for x in range(1, 4):
            for y in range(1, 4):
                move = [x, y]
                # Vain tyhjät ruudut kelpaavat
                if move not in p1 and move not in p2:
                    # Simuloidaan botin siirto
                    new_p2 = p2 + [move]
                    # Lasketaan seuraavan tilan arvo pelaajan vuorolla
                    best = max(best, minimax(p1, new_p2, False))
        return best  # Palautetaan paras mahdollinen tulos botille

    # pelaajan vuoro (maximizing = False)
    else:
        best = float("inf")  # Pelaaja yrittää minimoida botin tuloksen
        for x in range(1, 4):
            for y in range(1, 4):
                move = [x, y]
                if move not in p1 and move not in p2:
                    # Simuloidaan pelaajan siirto
                    new_p1 = p1 + [move]
                    # Lasketaan seuraavan tilan arvo botin vuorolla
                    best = min(best, minimax(new_p1, p2, True))
        return best  # Palautetaan pelaajan paras tulos (botille huonoin) tulos


# Peli
drawGrid()  # Piirretään pelialue
used_grids = []
p1_grids = []
p2_grids = []
player_turn = False  # True = p1 start | False = p2 start

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONUP:
            if player_turn:  # P1 vuoro
                pos = pygame.mouse.get_pos()  # Haetaan hiiren positio ruudusta
                grid = checkGrid(pos)  # annetaan posiitio checkGrid() functiolle
                if grid == [0, 0]:  # Jos checkGrid() palaute on 0,0 sitä ei hyväksytä
                    player_turn = True
                else:  # jos checkGrid() palaute on ok
                    # lisätään valittu ruutu listoihin ettei niitä voida valita toisten
                    used_grids.append(grid)
                    p1_grids.append(grid)
                    drawCross(grid)  # piiretään ruutuun P1 risti
                    if checkWin(player_turn, p1_grids):  # tarkastetaan jos liike voitti
                        pygame.time.delay(2000)
                        resetGame()  # resetoidaan peli
                    else:  # jos peliä ei voitettu annetaan pelivuoro P2
                        player_turn = False

        if not player_turn:  # Player2 | Minimax algoritmi
            if len(used_grids) == 0:
                print("Computer thinking...")
                grid = [1, 1]
                # makes computer play the best starting move if it gets to start
                # helps the performance with minimax algorithm

            else:  # if computer does not get to play first:
                print("Computer thinking...")
                grid = bestMove(
                    p1_grids, p2_grids
                )  # P2 tarkastaa parhaimman liikkeen laudalta

                if grid is None:  # jos parasta liikettä ei ole P2 luovuttaa
                    print("You win P1")
                    resetGame()
                    break
                    print("f")
            # lisätään liike listoihin ettei niitä käytetä uudestaan
            used_grids.append(grid)
            p2_grids.append(grid)
            drawCircle(grid)  # piiretään ruutuun P2 ympyrä

            if checkWin(player_turn, p2_grids):  # tarkastetaan jos liike voitti
                pygame.time.delay(2000)
                resetGame()  # resetoidaan peli
            else:  # jos liike ei voittanut annetaan vuoro P1
                print("computer played move", grid)
                player_turn = True

    pygame.display.update()
    pygame.time.Clock().tick(20)  # 20fps limit
