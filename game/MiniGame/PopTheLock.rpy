# ============================================================
# PopTheLock 小游戏核心逻辑类
# 功能：实现转盘锁小游戏的视觉渲染、旋转逻辑、命中判定
# 继承：renpy.Displayable - Ren'Py自定义可显示对象基类
# ============================================================
init python:
    import math  # 导入数学库，用于弧度转换、三角函数计算
    import random  # 导入随机库，用于随机生成目标位置

    class PopTheLock(renpy.Displayable):
        """
        PopTheLock小游戏核心类
        负责：
        1. 游戏状态管理（分数、目标位置、旋转速度/方向）
        2. 视觉元素渲染（目标点、旋转指示器）
        3. 命中判定逻辑（按下A键时的校验）
        """
        def __init__(self):
            # 调用父类构造函数，初始化Displayable基类
            super(PopTheLock, self).__init__()

            # ===============================
            # 游戏核心状态变量初始化
            # ===============================
            self.dot_pos = 0.0  # 旋转指示器当前角度（0-360度）
            self.target_pos = random.randint(40, 320)  # 随机生成目标点初始角度（避免边界值）
            self.speed = 180.0  # 旋转速度（度/秒）
            self.direction = 1  # 旋转方向：1=顺时针，-1=逆时针
            self.score = 0  # 当前命中次数
            self.total_needed = 20  # 获胜所需总命中次数
            self.margin = 12.0  # 命中容错范围（角度差小于此值判定命中）
            self.last_st = 0  # 上一帧的时间戳，用于计算帧间隔

        # ============================================================
        # 核心功能：命中判定处理函数（由Screen的按键事件触发）
        # 调用时机：玩家按下手柄A键/确认键时，由screen的key动作调用
        # 逻辑：
        # 1. 计算当前指示器与目标点的角度差
        # 2. 判定是否命中（角度差在容错范围内）
        # 3. 命中则加分、切换旋转方向、生成新目标点；未命中则提示失败
        # ============================================================
        def handle_hit(self):
            # 计算当前指示器与目标点的绝对角度差
            diff = abs(self.dot_pos - self.target_pos)

            # 命中判定：角度差小于容错值 或 角度差大于360-容错值（跨0度边界的情况）
            if diff < self.margin or diff > (360 - self.margin):
                self.score += 1  # 命中加分

                # 判定是否获胜（命中次数达到目标）
                if self.score >= self.total_needed:
                    renpy.notify("WIN")  # 显示胜利提示
                    return  # 终止函数执行

                # 命中后切换旋转方向（增加游戏难度）
                self.direction *= -1
                # 生成新目标点：基于当前位置 ± 随机角度（90-250度），取模360保证在0-360范围内
                self.target_pos = (
                    self.dot_pos
                    + self.direction * random.randint(90, 250)
                ) % 360

                renpy.play(impact)  # 播放命中音效（复用 script_define.rpy 中的 impact）

                # 命中成功：短促、轻微震动（手感确认）
                trigger_gamepad_vibration(
                    duration=0.08,    # 震动时间短  #############################
                    strength=0.35     # 强度较低    ###################################
                )

                renpy.restart_interaction()  # 重启交互，确保UI即时更新
            else:
                renpy.notify("LOSE")  # 未命中，显示失败提示

                # 未命中失败：明显、强烈震动（惩罚反馈）
                trigger_gamepad_vibration(
                    duration=0.30,    # 震动时间更长
                    strength=1.0      # 最大强度
                )

        # ============================================================
        # 核心功能：渲染函数（Ren'Py自动调用，每帧刷新）
        # 参数说明：
        # - width/height: 渲染区域的宽高
        # - st: 自对象创建后的累计时间（秒）
        # - at: 自上次可见后的累计时间（秒）
        # 功能：
        # 1. 更新旋转指示器的位置
        # 2. 渲染目标点（黄色圆点）
        # 3. 渲染旋转指示器（红色竖条）
        # 4. 标记重绘，保证动画流畅
        # ============================================================
        def render(self, width, height, st, at):
            # 创建渲染画布，大小与指定宽高一致
            render = renpy.Render(width, height)

            # 计算当前帧与上一帧的时间差（dt），用于平滑更新角度
            dt = st - self.last_st
            self.last_st = st  # 更新上一帧时间戳
            # 更新旋转指示器角度：速度*时间差*方向，取模360保证在0-360范围内
            self.dot_pos = (self.dot_pos + self.direction * self.speed * dt) % 360

            # ===============================
            # 渲染目标点（黄色圆点）
            # ===============================
            # 将目标角度转换为弧度（数学库需要弧度），-90是为了让0度对应正上方（屏幕坐标系调整）
            target_rad = math.radians(self.target_pos - 90)
            # 计算目标点在画布上的坐标（圆心640,360，半径180）
            tx = 640 + 180 * math.cos(target_rad)
            ty = 360 + 180 * math.sin(target_rad)
            # 创建黄色实心圆（30x30像素）
            target_dot = renpy.render(
                Solid("#FFFF00", xsize=30, ysize=30),  # 黄色方块（视觉上是圆点）
                width, height, st, at
            )
            # 将目标点绘制到画布上（居中对齐，所以减15）
            render.blit(target_dot, (int(tx - 15), int(ty - 15)))

            # ===============================
            # 渲染旋转指示器（红色竖条）
            # ===============================
            # 将指示器角度转换为弧度
            bar_rad = math.radians(self.dot_pos - 90)
            # 计算指示器在画布上的坐标
            bx = 640 + 180 * math.cos(bar_rad)
            by = 360 + 180 * math.sin(bar_rad)
            # 创建红色竖条（20x50像素）
            indicator = renpy.render(
                Solid("#FF4444", xsize=20, ysize=50),  # 红色竖条
                width, height, st, at
            )
            # 将指示器绘制到画布上（居中对齐，减10和25）
            render.blit(indicator, (int(bx - 10), int(by - 25)))

            # 标记当前对象需要立即重绘，保证动画流畅（每帧刷新）
            renpy.redraw(self, 0)
            # 返回渲染好的画布
            return render

# ——
# ——
# ——
# ——
# ——

    # 新增震动——————————————————————————————————————————
    # 注意：ctypes/XInput 依赖 Windows 桌面环境；Web（Emscripten）平台没有 _ctypes 模块，
    #       因此将整段实现包裹在 try/except 中，不支持时自动退化为无震动。
    try:
        from ctypes import wintypes
        import threading
        import time
        import ctypes

        # ------------------------------------------------------------
        # 尝试加载不同版本的 XInput DLL（按优先级）
        # ------------------------------------------------------------
        try:
            _xinput = ctypes.windll.xinput1_4
        except:
            try:
                _xinput = ctypes.windll.xinput1_3
            except:
                try:
                    _xinput = ctypes.windll.xinput9_1_0
                except:
                    _xinput = None  # 没有可用的 XInput

        # ------------------------------------------------------------
        # XInput 震动结构体定义
        # ------------------------------------------------------------
        class XINPUT_VIBRATION(ctypes.Structure):
            _fields_ = [
                ("wLeftMotorSpeed", wintypes.WORD),   # 左马达（低频）
                ("wRightMotorSpeed", wintypes.WORD),  # 右马达（高频）
            ]

        # ------------------------------------------------------------
        # 绑定 XInputSetState 函数
        # ------------------------------------------------------------
        if _xinput:
            _XInputSetState = _xinput.XInputSetState
            _XInputSetState.argtypes = [
                wintypes.DWORD,
                ctypes.POINTER(XINPUT_VIBRATION),
            ]
            _XInputSetState.restype = wintypes.DWORD

        # ------------------------------------------------------------
        # 对外调用的手柄震动函数
        # duration : 震动时长（秒）
        # strength : 强度（0.0 ~ 1.0）
        # ------------------------------------------------------------
        def trigger_gamepad_vibration(duration, strength=1.0):
            # 没有 XInput 时直接返回，不报错
            if _xinput is None:
                return

            # 将强度映射到 XInput 的 0~65535
            motor_power = int(max(0.0, min(1.0, strength)) * 65535)
            vibration = XINPUT_VIBRATION(motor_power, motor_power)

            # 遍历 0~3 号手柄，找到第一个已连接的
            for index in range(4):
                if _XInputSetState(index, ctypes.byref(vibration)) == 0:
                    # 使用线程在指定时间后关闭震动
                    def stop_vibration():
                        time.sleep(duration)
                        _XInputSetState(
                            index,
                            ctypes.byref(XINPUT_VIBRATION(0, 0))
                        )

                    threading.Thread(
                        target=stop_vibration,
                        daemon=True
                    ).start()
                    return

    except Exception:
        # Web（Emscripten）等没有 ctypes 的平台：震动不可用，提供空实现避免报错
        def trigger_gamepad_vibration(duration, strength=1.0):
            return

# ——
# ——
# ——
# ——
# ——

# =========================================================
# 游戏屏幕定义（核心交互层）
# 功能：
# 1. 处理手柄A键/确认键的输入
# 2. 显示游戏背景、游戏对象、分数提示
# 3. 设置模态窗口，确保输入不被其他UI拦截
# =========================================================
screen pop_game_screen():

    # =====================================================
    # 核心设置1：模态窗口（modal True）
    # 作用：
    # - 阻止其他UI（如对话、菜单）接收输入事件
    # - 确保手柄A键输入只被当前游戏屏幕捕获
    # - 没有此设置，A键会被Ren'Py默认逻辑拦截（如关闭对话框）
    # =====================================================
    modal True

    # =====================================================
    # 核心设置2：手柄A键输入处理（唯一正确的输入监听方式）
    # 关键说明：
    # - Ren'Py中，手柄A键会被映射为"button_select"语义动作（而非键盘按键）
    # - 不能在Displayable中直接监听手柄按键，必须通过screen的key语句
    # - 动作绑定：按下button_select时，调用游戏实例的handle_hit方法
    # =====================================================
    key "button_select" action Function(minigame_instance.handle_hit)

    # =====================================================
    # 游戏视觉层：背景与装饰
    # =====================================================
    # 添加黑色半透明背景（覆盖整个屏幕）
    add Solid("#1a1a1a")

    # 绘制紫色半透明圆形背景（游戏区域装饰）
    fixed:
        align (0.5, 0.5)  # 居中对齐
        add Solid("#4B0082", xsize=420, ysize=420) at transform:
            alpha 0.3  # 透明度30%

    # 添加游戏核心对象（PopTheLock实例）
    add minigame_instance

    # =====================================================
    # 游戏信息显示：剩余命中次数提示
    # =====================================================
    vbox:
        align (0.5, 0.5)  # 居中对齐（叠加在游戏区域上）
        # 计算剩余需要命中的次数
        $ remaining = minigame_instance.total_needed - minigame_instance.score
        # 显示剩余次数（大号字体）
        text "[remaining]" size 120 color "#FFFFFF" xalign 0.5
        # 显示提示文字（小号灰色字体）
        text "TO GO" size 30 color "#AAAAAA" xalign 0.5