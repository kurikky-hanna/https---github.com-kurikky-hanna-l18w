import pyxel
import time
import random

# 画面サイズ
W = 160
H = 120
CELL = 3  # 1マスの大きさ（8x8）

# グリッドのマス数
GRID_W = W // CELL  # 20
GRID_H = H // CELL  # 15

# スネークの初期状態（マス単位で管理）
snake = [(10, 7), (9, 7), (8, 7), (6, 7), (5, 7), (4, 7), (3, 7), (2, 7), (1, 7), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6)]  # (x, y) のタプルのリスト
dx = 1  # 移動方向（x）
dy = 0  # 移動方向（y）
score=0
# エサ
food = (12, 12)
fooduso=(15, 15)
Danyaku=(5,5)
# ゲーム状態
game_over = False
HP=50
# 移動のスピード調整用
last_move_time = time.time()

def place_food():
    """スネークの体と重ならないランダムな位置にエサを置く"""
    global food
    while True:
        x = random.randrange(GRID_W)
        y = random.randrange(GRID_H)
        if (x, y) not in snake:
            food = (x, y)
            break
def place_trap():
    """スネークの体と重ならないランダムな位置にトラップを置く"""
    global fooduso
    while True:
        trapx = random.randrange(GRID_W)
        trapy = random.randrange(GRID_H)
        if (trapx, trapy) not in snake:
            fooduso = (trapx, trapy)
            break
def shootdanyaKU():
    global Danyaku
    while True:
        tamax=random.randrange(GRID_W)
        tamay=random.randrange(GRID_H)
        if (tamax,tamay) not in snake:
            Danyaku = (tamax,tamay)
            break
def update():
    global dx, dy, last_move_time, game_over,score,HP

    # 方向転換（逆走は不可にしている）
    if pyxel.btnp(pyxel.KEY_LEFT) and dx != 1:
        dx, dy = -1, 0
    if pyxel.btnp(pyxel.KEY_RIGHT) and dx != -1:
        dx, dy = 1, 0
    if pyxel.btnp(pyxel.KEY_UP) and dy != 1:
        dx, dy = 0, -1
    if pyxel.btnp(pyxel.KEY_DOWN) and dy != -1:
        dx, dy = 0, 1

    now = time.time()

    # 0.2秒毎に1マス進む
    if now - last_move_time < 0.15:
        return
    
    last_move_time = now

    # 新しい頭の位置
    head_x, head_y = snake[0]
    new_x = head_x + dx
    new_y = head_y + dy

    # 壁にぶつかったらゲームオーバー
    if new_x < 0 or new_x >= GRID_W or new_y < 0 or new_y >= GRID_H:
        game_over = False
        return

    # 自分の体にぶつかったらゲームオーバー
    if (new_x, new_y) in snake:
        game_over = True
        pyxel.quit()
        return

    # 頭を先頭に追加
    snake.insert(0, (new_x, new_y))

    # エサを食べたかどうか
    if (new_x, new_y) == food:
        # 体を伸ばす
        HP+=2
        if HP>=50:
            HP=50
        score+=10
        for i in range(5):
            snake.append((7, 6))
            place_food()
    elif (new_x,new_y) == fooduso:
        score-=5
        HP-=2
        if HP<=0:
            game_over=True
            

            return
        place_trap()
    else:
        snake.pop()


def draw():
    pyxel.cls(0)
    # エサの描画
    fx, fy = food
    pyxel.rect(fx * CELL, fy * CELL, CELL, CELL, 8)
    tx,ty=fooduso
    pyxel.rect(tx * CELL,ty*CELL,CELL,CELL,2)

    # スネークの描画
    for i, (x, y) in enumerate(snake):
        color = random.randint(1,3) if i == 0 else random.randint(1,11)  # 頭だけ色を変える
        pyxel.rect(x * CELL, y * CELL, CELL, CELL, color)
    #スコア描画 
    pyxel.text(15,5,f"Score: {score}",2)    
    pyxel.text(15,10,f"HP: {HP}",3)  
    if game_over==True:
        pyxel.text(50,50,"GAMEOVER⚠️",5)
# ゲーム開始
pyxel.init(W, H, title="Snake Sample")
pyxel.load("mypng.pyxres")
pyxel.run(update, draw)
