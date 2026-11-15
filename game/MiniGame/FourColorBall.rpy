init python:
    import random
    import math

    class Ball:
        def __init__(self, color, x, y, vx, vy, hp, team):
            self.color = color
            self.x = x
            self.y = y
            self.vx = vx
            self.vy = vy
            self.hp = hp
            self.max_hp = hp  # 最大生命值
            self.team = team
            self.size = 20    # 球的半径

            self.item = None      # 当前持有的道具
            self.item_end = 0     # 道具失效时间
            self.last_shot = 0    # 上次射击时间（控制射击冷却）
            self.id = id(self)    # 唯一ID（避免子弹自伤）

    class Arena:
        def __init__(self):
            # 竞技场基础参数
            self.cx = 400    # 中心X
            self.cy = 300    # 中心Y
            self.r = 250     # 竞技场半径

            # 游戏对象列表
            self.balls = []      # 所有球
            self.items = []      # 所有道具
            self.bullets = []    # 所有子弹

            # 游戏状态
            self.t = 0           # 游戏时间
            self.over = False    # 游戏结束标记
            self.last_spawn = 0  # 上次道具刷新时间
            self.item_spawn_interval = 5  # 道具刷新间隔（5秒）
            self.item_lifespan = 15       # 道具存活时间（15秒）

        def setup(self, rand=False):
            """初始化游戏：重置状态 + 创建球"""
            self.balls = []
            self.items = []
            self.bullets = []
            self.t = 0
            self.over = False
            self.last_spawn = 0

            colors = ["red", "blue", "green", "yellow"]

            for i, c in enumerate(colors):
                if rand:
                    # 随机参数模式
                    x = random.uniform(200, 600)
                    y = random.uniform(150, 450)
                    vx = random.uniform(-3, 3)
                    vy = random.uniform(-3, 3)
                else:
                    # 固定参数模式
                    x = self.cx + [-100, 100, -80, 80][i]
                    y = self.cy + [-80, -80, 80, 80][i]
                    vx = [-2, 2, -1, 1][i]
                    vy = [1, -1, 2, -2][i]

                self.balls.append(Ball(c, x, y, vx, vy, 10, c))

        def spawn_item(self):
            """随机生成道具（苹果/刺盾/枪）"""
            t = random.choice(["apple", "spike", "gun"])
            ang = random.random() * math.pi * 2
            d = random.uniform(50, self.r - 30)  # 道具生成范围（避免边界）

            x = self.cx + math.cos(ang) * d
            y = self.cy + math.sin(ang) * d

            self.items.append({
                "type": t, 
                "x": x, 
                "y": y, 
                "time": self.t,  # 生成时间
                "dead": False    # 是否失效（被拾取/过期）
            })

        def check_ball_collision(self):
            """检查球与球碰撞：物理反弹 + 刺盾伤害"""
            # 两两检测碰撞（避免重复检测）
            for i in range(len(self.balls)):
                b1 = self.balls[i]
                if b1.hp <= 0:
                    continue

                for j in range(i+1, len(self.balls)):
                    b2 = self.balls[j]
                    if b2.hp <= 0:
                        continue

                    # 计算两球距离
                    dx = b1.x - b2.x
                    dy = b1.y - b2.y
                    dist = math.hypot(dx, dy)

                    # 碰撞判定（距离 < 两球半径之和）
                    if dist < b1.size + b2.size:
                        # 物理反弹：交换速度（保留90%动能）
                        b1.vx, b2.vx = b2.vx * 0.9, b1.vx * 0.9
                        b1.vy, b2.vy = b2.vy * 0.9, b1.vy * 0.9

                        # 刺盾效果：碰撞时造成伤害
                        if b1.item == "spike":
                            b2.hp = max(0, b2.hp - 1)  # b2受1点伤害
                        if b2.item == "spike":
                            b1.hp = max(0, b1.hp - 1)  # b1受1点伤害

        def ai_shoot(self, dt):
            """AI自动射击：持有枪的球瞄准最近敌方射击"""
            for b in self.balls:
                if b.hp <= 0 or b.item != "gun":
                    continue  # 跳过死亡/无枪的球

                # 射击冷却（0.5秒/发）
                if self.t - b.last_shot < 0.5:
                    continue

                # 寻找最近的敌方目标
                target = None
                min_dist = float("inf")

                for enemy in self.balls:
                    # 跳过死亡/同阵营的球
                    if enemy.hp <= 0 or enemy.team in ["red", "blue"] == b.team in ["red", "blue"]:
                        continue

                    dist = math.hypot(b.x - enemy.x, b.y - enemy.y)
                    if dist < min_dist:
                        min_dist = dist
                        target = enemy

                # 生成子弹
                if target:
                    ang = math.atan2(target.y - b.y, target.x - b.x)
                    bullet_speed = 8  # 子弹速度

                    self.bullets.append({
                        "x": b.x,
                        "y": b.y,
                        "vx": math.cos(ang) * bullet_speed,
                        "vy": math.sin(ang) * bullet_speed,
                        "shooter_id": b.id,  # 发射者ID（避免自伤）
                        "color": b.color     # 子弹颜色（与发射者一致）
                    })
                    b.last_shot = self.t  # 更新射击时间

        def update_bullets(self, dt):
            """更新子弹：移动 + 碰撞检测 + 出界清理"""
            new_bullets = []

            for bullet in self.bullets:
                # 子弹移动
                bullet["x"] += bullet["vx"]
                bullet["y"] += bullet["vy"]

                # 出界检测
                dx = bullet["x"] - self.cx
                dy = bullet["y"] - self.cy
                if math.hypot(dx, dy) > self.r:
                    continue  # 子弹出界，丢弃

                # 碰撞检测（命中球）
                hit = False
                for b in self.balls:
                    if b.hp <= 0 or b.id == bullet["shooter_id"]:
                        continue

                    dist = math.hypot(bullet["x"] - b.x, bullet["y"] - b.y)
                    if dist < b.size + 3:  # 子弹半径3像素
                        b.hp = max(0, b.hp - 2)  # 命中造成2点伤害
                        hit = True
                        break

                if not hit:
                    new_bullets.append(bullet)

            self.bullets = new_bullets

        def update(self, dt):
            """游戏主更新逻辑"""
            if self.over:
                return

            self.t += dt

            # 刷新道具
            if self.t - self.last_spawn > self.item_spawn_interval:
                self.spawn_item()
                self.last_spawn = self.t

            # 更新球的状态
            for b in self.balls:
                if b.hp <= 0:
                    continue

                # 移动
                b.x += b.vx
                b.y += b.vy

                # 边界反弹
                dx = b.x - self.cx
                dy = b.y - self.cy
                d = math.hypot(dx, dy)

                if d > self.r - b.size:
                    ang = math.atan2(dy, dx)
                    b.x = self.cx + math.cos(ang) * (self.r - b.size)
                    b.y = self.cy + math.sin(ang) * (self.r - b.size)
                    b.vx *= -0.9  # 反弹衰减（保留90%速度）
                    b.vy *= -0.9

                # 苹果回血（每秒回2点）
                if b.item == "apple":
                    b.hp = min(b.max_hp, b.hp + 0.02 * dt * 100)

                # 道具过期
                if b.item and self.t > b.item_end:
                    b.item = None

            # 检查球碰撞（反弹 + 刺盾伤害）
            self.check_ball_collision()

            # AI射击
            self.ai_shoot(dt)

            # 更新子弹
            self.update_bullets(dt)

            # 拾取道具
            for it in self.items:
                if it["dead"]:
                    continue

                # 道具过期检测
                if self.t - it["time"] > self.item_lifespan:
                    it["dead"] = True
                    continue

                # 碰撞拾取
                for b in self.balls:
                    if b.hp <= 0:
                        continue
                    if math.hypot(b.x - it["x"], b.y - it["y"]) < 30:
                        b.item = it["type"]
                        b.item_end = self.t + 5  # 道具持续5秒
                        it["dead"] = True
                        break

            # 清理失效道具
            self.items = [i for i in self.items if not i.get("dead")]

            # 胜负判定
            ally = any(b.hp > 0 and b.team in ["red", "blue"] for b in self.balls)
            enemy = any(b.hp > 0 and b.team in ["green", "yellow"] for b in self.balls)

            if not ally or not enemy:
                self.over = True

    # 初始化游戏实例
    game = Arena()

    # ===== 纯RenPy绘制组件（修复Canvas.text错误） =====
    class ArenaDisplayable(renpy.Displayable):
        def render(self, width, height, st, at):
            """自定义绘制：渲染所有游戏元素"""
            # 创建800x600的渲染对象
            r = renpy.Render(800, 600)
            
            # 获取画布上下文
            canvas = r.canvas()

            # 1. 绘制背景
            canvas.rect("#222222", (0, 0, 800, 600))

            # 2. 绘制竞技场边界（白色圆形，线宽2）
            canvas.circle("#FFFFFF", (400, 300), 250, 2)

            # 3. 绘制子弹（小圆形，半径3）
            for bullet in game.bullets:
                color_map = {
                    "red": "#FF0000",
                    "blue": "#0000FF",
                    "green": "#00FF00",
                    "yellow": "#FFFF00"
                }
                color = color_map.get(bullet["color"], "#FFFFFF")
                canvas.circle(color, (int(bullet["x"]), int(bullet["y"])), 3)

            # 4. 绘制道具（圆形，半径10）
            for it in game.items:
                color_map = {"apple": "#FF0000", "spike": "#00FF00", "gun": "#0000FF"}
                color = color_map.get(it["type"], "#FFFFFF")
                canvas.circle(color, (int(it["x"]), int(it["y"])), 10)

            # 5. 绘制球
            for b in game.balls:
                if b.hp <= 0:
                    continue

                # 球主体颜色
                color_map = {
                    "red": "#FF0000",
                    "blue": "#0000FF",
                    "green": "#00FF00",
                    "yellow": "#FFFF00"
                }
                color = color_map.get(b.color, "#FFFFFF")

                # 绘制球（填充圆形）
                canvas.circle(color, (int(b.x), int(b.y)), b.size)

                # 绘制道具标记（右上角小方块，6x6）
                if b.item:
                    ic_map = {"apple": "#FF0000", "spike": "#00FF00", "gun": "#0000FF"}
                    ic = ic_map.get(b.item, "#FFFFFF")
                    canvas.rect(ic, (int(b.x)+10, int(b.y)-10, 6, 6))

            # 6. 绘制生命值（单独通过Text对象实现，避免Canvas.text错误）
            for b in game.balls:
                if b.hp <= 0:
                    continue
                # 创建文本对象
                hp_text = renpy.text.Text(
                    f"{int(b.hp)}/{b.max_hp}",
                    color="#FFFFFF",
                    size=12,
                    antialias=True
                )
                # 渲染文本并添加到画布
                hp_render = hp_text.render(0, 0)
                r.blit(hp_render, (int(b.x)-15, int(b.y)-25))

            # 强制每0.03秒刷新一次（30帧/秒）
            renpy.redraw(self, 0.03)
            return r

# ===== 样式定义（规范格式） =====
init:
    style arena_info_frame:
        background "#00000080"
        padding (10, 10, 10, 10)
        xpos 20
        ypos 20

    style param_frame:
        background "#222222"
        xfill True
        yfill True

    style param_vbox:
        xalign 0.5
        yalign 0.5
        spacing 30

    style param_hbox:
        spacing 20

    style param_button:
        background "#444444"
        hover_background "#666666"
        padding (20, 10, 20, 10)
        xalign 0.5

    style param_text:
        color "#FFFFFF"

# ===== 游戏界面 =====
screen arena_screen:
    add ArenaDisplayable()
    # 信息面板：显示游戏状态（生命值也在这里显示，双重保障）
    frame style "arena_info_frame":
        vbox:
            text (_("游戏时间: {time:.1f}秒").format(time=game.t)) color "#FFFFFF" size 14
            text (_("道具数量: {count}").format(count=len(game.items))) color "#FFFFFF" size 14
            text _("阵营：红蓝联军 VS 绿黄联军") color "#FFFFFF" size 14
            for b in game.balls:
                if b.hp > 0:
                    text (_("{color}球血量: {hp}/{max_hp}").format(color=_(b.color), hp=int(b.hp), max_hp=b.max_hp)) color "#FFFFFF" size 12

# ===== 参数选择界面 =====
screen param_screen:
    frame style "param_frame":
        vbox style "param_vbox":
            text _("弹跳球竞技场") style "param_text" size 36
            text _("选择游戏参数") style "param_text" size 24

            hbox style "param_hbox":
                textbutton _("固定参数") style "param_button":
                    action [
                        Function(game.setup, False), 
                        Hide("param_screen"), 
                        Show("arena_screen"), 
                        Jump("loop")
                    ]

                textbutton _("随机参数") style "param_button":
                    action [
                        Function(game.setup, True), 
                        Hide("param_screen"), 
                        Show("arena_screen"), 
                        Jump("loop")
                    ]

# ===== 游戏流程 =====
label FourColorBall:
    "欢迎来到弹跳球竞技场！"
    "规则说明："
    "- 红蓝联军 VS 绿黄联军，任意一方全灭则游戏结束"
    "- 道具效果："
    "  🍎 苹果：每秒恢复2点生命值（持续5秒）"
    "  🛡️ 刺盾：碰撞敌方造成1点伤害（持续5秒）"
    "  🔫 枪：自动瞄准敌方射击，每发子弹造成2点伤害（持续5秒）"
    "- 道具每5秒刷新一个，15秒未拾取则消失"

    show screen param_screen
    pause

label loop:
    $ dt = 0.03
    while not game.over:
        $ game.update(dt)
        pause dt

    hide screen arena_screen
    # 判定胜利方
    $ ally_alive = any(b.hp > 0 and b.team in ["red", "blue"] for b in game.balls)
    if ally_alive:
        "红蓝联军获得胜利！"
    else:
        "绿黄联军获得胜利！"
    
    "游戏结束，感谢游玩～"
    return