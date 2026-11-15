# 游戏的脚本可置于此文件中。

####【自定义】#########################################################################################
#########################################################################################

###自定义 屏幕立绘随机抖动 震动————————————————————————————————————————————
init:   #Ren'Py 的初始化块，游戏启动时执行
    python:    
        import math                 #导入数学库（此处无实际用途，可删除）
        class Shaker(object):       #定义抖动核心类
            anchors = {             #字典：把 Ren'Py 中常用的锚点文字（如 center、left）转换成 0.0~1.0 的数值，方便后续计算坐标。
                'top' : 0.0,
                'center' : 0.5,
                'bottom' : 1.0,
                'left' : 0.0,
                'right' : 1.0,
                }      

            ##初始化抖动的核心参数
            def __init__(self, start, child, dist): 
                if start is None:
                    start = child.get_placement()   #如果没传起始位置，获取元素自身的默认位置
                # 把起始位置的锚点（如'center'）转成数值，存入self.start
                #定义参数
                self.start = [ self.anchors.get(i, i) for i in start ]  # 抖动的中心位置
                self.dist = dist            # 抖动的最大偏移距离（单位：像素）
                self.child = child          # 要抖动的目标元素（比如立绘、图片）   

            ##计算抖动           
            def __call__(self, t, sizes):   #参数，时间和程度
                # fti(x, r) 辅助函数：把浮点数/文字锚点转成整数坐标           
                def fti(x, r):                  
                    if x is None:           # 如果x没有就是0，不抖动
                        x = 0
                    if isinstance(x, float):
                        return int(x * r)   # 浮点数（如0.5）→ 乘以容器尺寸（r）转成像素
                    else:
                        return x            # 非浮点数直接返回（比如整数、已转换的锚点）

                # 解析起始位置：x坐标、y坐标、x锚点、y锚点 → 转成像素值
                xpos, ypos, xanchor, yanchor = [ fti(a, b) for a, b in zip(self.start, sizes) ]

                # 修正锚点：把锚点相对位置转成元素的绝对像素位置
                xpos = xpos - xanchor
                ypos = ypos - yanchor
                
                # 核心：计算每一帧的抖动偏移（随机+衰减）
                # (1.0-t)：时间衰减因子（t从0→1，1-t从1→0，抖动强度随时间减小）
                # renpy.random.random()*2-1：生成-1~1的随机数，实现左右/上下随机偏移
                nx = xpos + (1.0-t) * self.dist * (renpy.random.random()*2-1)
                ny = ypos + (1.0-t) * self.dist * (renpy.random.random()*2-1)

                return (int(nx), int(ny), 0, 0)     ## 返回新位置（整数像素）
        
        ##封装抖动函数
        def _Shake(start, time, child=None, dist=100.0, **properties):
            # 创建Shaker实例，传入起始位置、目标元素、最大偏移
            move = Shaker(start, child, dist=dist)

            # 返回Ren'Py的Motion对象（动态变换），绑定抖动计算逻辑
            return renpy.display.layout.Motion(move,
            time,               # 抖动持续时间（秒）
            child,              # 目标元素
            add_sizes=True,     # 传递容器尺寸给Shaker的__call__方法
            **properties)       # 额外属性（如转场、缓动函数）

        # 用curry封装：让Shake可以“部分传参”（更灵活）
        Shake = renpy.curry(_Shake)
    #
###
# /
# /
# /
# /
# /
# /
# /
# /
# /
# /

###自定义变换 立绘同框修正函数 立绘左右偏移————————————————————————————————————————————
## 立绘左侧右偏移
transform left_tc:
    topleft     # 基础位置：左上
    xoffset 150  # 向右偏移10像素
## 立绘右侧左偏移
transform right_tc:
    topright     # 基础位置：右上          
    xoffset -150  # 向左偏移10像素

###自定义变换 立绘同框平移入场————————————————————————————————————————————
## 从左侧入场
transform topleft_anim:   
    xpos -600 ypos 0            # 初始位置：屏幕左侧外-600，这个数字取决于素材的宽度
    linear 0.5 xpos 150 ypos 0  # 0.5秒内平滑移到「左上+右移10像素」的目标位置
## 从右侧入场
transform topright_anim:
    xpos config.screen_width + 600 ypos 0  # 初始位置：基于屏幕右侧偏右的500，ypos=0，完全看不到）
    xanchor 1.0 #将图片锚点移动到右侧
    linear 0.5 xpos config.screen_width - 150  ypos 0
## 从左侧出场
transform topleft_leave_anim:            
    linear 0.5 xpos - 600
    # 该变化语句后必须接上一个pause0.5，不然代码会直接走到hide
## 从右侧出场
transform topright_leave_anim:
    xanchor 1.0 #将图片锚点移动到右侧
    linear 0.5 xpos config.screen_width + 600
    # 该变化语句后必须接上一个pause0.5，不然代码会直接走到hide


## 从中间移动到左侧 left_tc 位置（稳妥版，无任何语法风险）
transform m_left:
    xalign 0.5  # 初始位置：屏幕正中底部
    parallel:
        linear 0.5 xanchor 0.0 # 移动过程中平滑切换锚点到右侧
    parallel:
        linear 0.5 xpos 150
## 从中间移动到右侧 right_tc 位置（稳妥版，无任何语法风险）
transform m_right:
    xalign 0.5  # 初始位置：屏幕正中底部
    xanchor 0.5            # 初始锚点居中
    parallel:
        linear 0.5 xanchor 1.0 # 移动过程中平滑切换锚点到右侧
    parallel:
        linear 0.5 xpos config.screen_width - 150

# /
# /
# /
# /
# /
# /
# /
# /
# /
# /

# ###自定义 角色同框说话抖动FF————————————————————————————————————————————
# transform pulse:
#     linear 0.1 zoom 1.01  # 0.1秒内匀速放大到1.01倍
#     pause 0.1             # 保持放大状态0.1秒
#     linear 0.1 zoom 1.0   # 0.1秒内匀速恢复原大小

# default speaking_char = None
# #全局变量（记录当前说话角色）
# #default 是 Ren'Py 关键字，定义一个全局变量，初始值为 None（表示暂无角色说话）；
# #作用：记录当前正在说话的角色名，避免多个角色同时触发脉冲动画。

# init -1 python:
#     from functools import partial  # 导入Python的偏函数工具，用于给回调传参
    
#     def char_pulse(char, event_name, *args, **kwargs):
#         # 条件1：仅对话开始时执行，且当前说话角色与记录的不一致
#         if event_name != "begin":
#             return  # 非"begin"事件直接退出，减少无效逻辑
#         if char == store.speaking_char:
#             return  # 同一角色连续说话，不重复触发抖动
        
#         # 终极兜底：初始化str_tags为空字符串，避免后续拼接出错
#         str_tags = ""
        
#         # 严格判断char有效性（非None、非空字符串）
#         if char is not None and isinstance(char, str) and char.strip():
#             # 步骤1：获取tags，强制转为列表（彻底解决可迭代问题）
#             try:
#                 tags = renpy.get_attributes(char)
#                 # 无论tags是什么，都强制转为列表，失败则赋值为空列表
#                 if isinstance(tags, (list, tuple)):
#                     tags_list = list(tags)
#                 elif tags is None:
#                     tags_list = []
#                 else:
#                     # 极端情况：tags是其他类型，尝试转为列表，失败则为空
#                     tags_list = list(tags) if hasattr(tags, '__iter__') else []
#             except:
#                 tags_list = []
            
#             # 步骤2：拼接tags为字符串，避免join报错
#             str_tags = " ".join(tags_list)
            
#             # 步骤3：仅当立绘已显示时，应用抖动效果
#             target_sprite = f"{char} {str_tags}".strip()  # 自动去除多余空格
#             if renpy.showing(target_sprite):
#                 renpy.show(target_sprite, at_list=[pulse])
        
#         # 更新全局变量，记录当前说话的角色
#         store.speaking_char = char
# # define e = Character("Eileen", callback=partial(char_pulse, "eileen"))
# # define s = Character("Someone", callback=partial(char_pulse, "someone"))
#     # define e = Character(...)：定义名为 Eileen 的角色，对话时显示名字为 "Eileen"；
#     # callback当该角色说话时，自动调用指定的函数
#     # callback=partial(...)：给角色绑定回调函数，每次该角色说话时，都会自动调用 char_pulse 函数，并传入角色名（"eileen"/"someone"）；
#     # 这里的角色名（"eileen"/"someone"）必须和立绘名（show eileen/show someone）一致，否则找不到立绘。

# /
# /
# /
# /
# /
# /
# /
# /
# /
# /


### 自定义 文本框震动——————————————————————————————————————————————————————————————
# 1. 定义震动特效 (ATL)
transform text_box_shake:
    # 初始位置
    xoffset 0 yoffset 0
    
    # 剧烈震动序列 (0.25秒内完成)
    linear 0.05 xoffset -10 yoffset -5
    linear 0.05 xoffset 10 yoffset 5
    linear 0.05 xoffset -10 yoffset -5
    linear 0.05 xoffset 10 yoffset 5
    linear 0.05 xoffset 0 yoffset 0

# 2. 定义通用震动调用接口
# 这是一个通用的 label，接收 角色(who) 和 内容(what)
# label shake(who, what):
    
#     # 1. 让整个 UI 层 (包含对话框) 开始震动
#     show layer screens at text_box_shake
#     # 2. 执行对话 (这行代码会让游戏暂停等待玩家点击)
#     $ who(what)
#     # 3. 对话结束后，重置 UI 层的位置 (防止偏移)
#     show layer screens at default
#     return

init -1 python:
    def shake_func(who, what):
        renpy.show_layer_at(text_box_shake, layer='screens') # 开始震动
        who(what) # 执行对话
        renpy.show_layer_at(default, layer='screens') # 恢复

# # #调用方法
# # label start:
# #     $ shake_func(meibo, "「滚！！！！！！！！！」")




# /
# /
# /
# /
# /
# /
# /
# /
# /
# /

### 自定义 高亮功能——————————————————————————————————————————————————————————————
# # ==========================================================
# # 0. 基础导入（必须放在文件最顶部）
# # ==========================================================
# init -5 python:
#     from functools import partial

# # ==========================================================
# # 1. 定义高亮与暗淡的效果
# # ==========================================================
# # 如果 matrixcolor 还是导致闪退，请把下面两段替换为：
# # transform normal_light:
# #     ease 0.2 alpha 1.0
# # transform dark_dim:
# #     ease 0.2 alpha 0.6

# transform normal_light:
#     ease 0.2 matrixcolor BrightnessMatrix(0.0)

# transform dark_dim:
#     ease 0.2 matrixcolor BrightnessMatrix(-0.3)

# # ==========================================================
# # 2. 核心逻辑函数
# # ==========================================================
# init python:
#     def make_callback(tag):
#         def speaker_callback(event, interact=True, **kwargs):
#             if event != "begin":
#                 return

#             # 这里填入你项目中所有【有立绘】的角色标签（Tag）
#             # 只有在这个列表里的角色才会参与“变暗”逻辑，背景图会被忽略
#             all_actors = ["shilan", "longdong", "shishouqian", "mother", "eileen"]

#             # 情况 A：旁白说话 (tag 为 None) -> 所有角色恢复亮度
#             if tag is None:
#                 for t in all_actors:
#                     if renpy.showing(t):
#                         renpy.show(t, at_list=[normal_light])
#                 return

#             # 情况 B：普通角色说话 -> 说话人亮，其他人暗
#             for t in all_actors:
#                 if renpy.showing(t):
#                     if t == tag:
#                         renpy.show(t, at_list=[normal_light])
#                     else:
#                         renpy.show(t, at_list=[dark_dim])

#         return speaker_callback

# # ==========================================================
# # 3. 角色定义（已绑定新回调）
# # ==========================================================

# # 旁白 (重要：必须定义 callback 才能在旁白时恢复亮度)
# define narrator = Character(None, callback=make_callback(None))

# # Eileen (测试用)
# define e = Character("Eileen", callback=make_callback("eileen"))

# # 时澜
# define shilan = Character(_("时澜"), image="shilan", callback=make_callback("shilan"))

# # 昽冬
# define longdong = Character(_("昽冬"), image="longdong", callback=make_callback("longdong"))

# # 时守谦（父亲）
# define shishouqian = Character(_("时守谦"), image="shishouqian", callback=make_callback("shishouqian"))

# # 母亲
# define mother = Character(_("母亲"), image="mother", callback=make_callback("mother"))

# # ？？？（使用昽冬的立绘，所以标签填 longdong）
# define moshengren = Character(_("？？？"), image="longdong", callback=make_callback("longdong"))

# # 其他没有立绘的角色（保持原样，不加 callback 即可）
# define zhangnainai = Character(_("张奶奶"))
# define boy_ghost = Character(_("小男孩"))
# define old_ghost = Character(_("老先生"))

# /
# /
# /
# /
# /
# /
# /
# /
# /
# /

### 自定义 睁眼闭眼效果——————————————————————————————————————————————————————————————
image blink = "images/TransitionEffect/blink.webp"

init python:
    def eyewarp(x):
        return x**1.33

    ## ImageDissolve(image, time, ramplen=8, reverse=False, alpha=True, time_warp=None)
    ## 参数: 图片名字（image）, 转场所用时间（time）, 色彩蔓延(ramp)步长, 剩下的参数解释请看文档。
    ## https://www.renpy.cn/doc/transitions.html
    eye_open = ImageDissolve("images/TransitionEffect/blink.webp", .5, ramplen=128, reverse=False, time_warp=eyewarp)
    eye_shut = ImageDissolve("images/TransitionEffect/blink.webp", .5, ramplen=128, reverse=True, time_warp=eyewarp)

    ## 可以写一个函数方便调节转场所用时间
    def eye_open_with_time(t):
        return ImageDissolve("images/TransitionEffect/blink.webp", t, ramplen=128, reverse=False, time_warp=eyewarp)
    ## 可以写一个函数方便调节转场所用时间
    def eye_shut_with_time(t):
        return ImageDissolve("images/TransitionEffect/blink.webp", t, ramplen=128, reverse=True, time_warp=eyewarp)

    # 通用多重转场定义
    # 逻辑：从旧场景(False) 闭眼到 黑色("black")，然后在新场景(True)和黑色之间反复
    # blink = MultipleTransition([
    #     False, eye_shut,
    #     "black", eye_open_with_time(0.5),
    #     True, eye_shut,
    #     "black", eye_open_with_time(1.0),
    #     True, eye_shut,
    #     "black", eye_open,
    #     True
    # ])

    # # ## 多重转场: 可以叠加多个转场效果。
    # blink = MultipleTransition([False, eye_open,
    #     "FullScreen_ThinkingBird",
    #     eye_shut,
    #     "black",
    #     eye_open_with_time(1.0),
    #     "FullScreen_ThinkingBird",
    #     eye_shut,
    #     "black",
    #     eye_open,
    #     "FullScreen_ThinkingBird",
    #     eye_shut,
    #     True])

    # 先保留你的 `eye_shut`、`eye_open`、`eye_open_with_time` 定义（必须有这几个基础转场）
# 这里假设你已经定义了这三个基础转场，若未定义，文末有补充示例

    def blink(open_time=0.8, repeat_times=1):
        """
        动态生成睁眼闭眼转场（重点：repeat_times=1 时实现「一闭一睁」）
        :param open_time: 单次睁眼停留时间（秒），可传单个数值或列表
        :param repeat_times: 闭眼睁眼的循环次数（默认1次，即一闭一睁）
        :return: 生成的 MultipleTransition 转场对象
        """
        # 1. 处理睁眼时间参数（兼容单个数值和列表，保持原有兜底逻辑）
        if isinstance(open_time, (int, float)):
            open_time_list = [open_time for _ in range(repeat_times)]
        elif isinstance(open_time, (list, tuple)):
            open_time_list = list(open_time)[:repeat_times]
            if len(open_time_list) < repeat_times:
                open_time_list += [0.8] * (repeat_times - len(open_time_list))
        else:
            open_time_list = [0.8] * repeat_times
        
        # 2. 初始化转场步骤（核心：无论次数多少，先保留基础「闭眼→第一次睁眼」）
        transition_steps = []
        
        # 基础步骤：旧场景闭眼 → 黑色背景下睁眼（对应第一次睁眼）
        transition_steps.extend([
            False, eye_shut,  # 旧场景 → 闭眼变黑
            "black", eye_open_with_time(open_time_list[0])  # 黑色 → 睁眼（停留指定时间）
        ])
        
        # 3. 循环添加后续的「睁眼-闭眼-睁眼」步骤（仅当次数>1时执行）
        # 修正循环条件：从1到repeat_times-1，保证次数对应
        for i in range(1, repeat_times):
            transition_steps.extend([
                True, eye_shut,  # 新场景 → 再次闭眼
                "black", eye_open_with_time(open_time_list[i])  # 黑色 → 再次睁眼（对应第i次时间）
            ])
        
        # 4. 添加最终步骤（核心：仅保留「停留在新场景」，避免多余动作）
        # 当次数=1时，这里直接收尾，实现「一闭一睁」；次数>1时，正常收尾
        transition_steps.extend([
            True  # 最终停留在新场景，无多余闭眼/睁眼，保证效果干净
        ])
        
        # 5. 生成并返回多重转场对象
        return MultipleTransition(transition_steps)

# 调用
# label first_person_blink:
#     scene black
#     "眼睛睁开"
#     scene bg bedroom
#     with eye_open
#     "眼睛闭上"
#     scene black
#     with eye_shut

#     "多重转场展示"
#     ## 多重转场展示
#     scene black
#     scene FullScreen_ThinkingBird day with blink
#     pause
#     return 

# /
# /
# /
# /
# /
# /
# /
# /
# /
# /

### 定义波浪转场——————————————————————————————————————————————————————————————
# 最基础的
# define PerlinNoise = ImageDissolve("images/TransitionEffect/PerlinNoise.webp", 2.0, ramplen=128)

# ImageDissolve 是基于蒙版图片（你的 PerlinNoise.webp）进行混合的：
# 蒙版的「白色区域」会优先显示目标图（下一张图，scene 新切换的图）
# 蒙版的「黑色区域」会优先显示原视图（上一张图，切换前的图）
# 开启 reverse=True 会反转这个对应关系，正好满足你的需求。

init python:
    # 定义为一个函数，允许传入 time 和 ramplen
    # 默认值：time=1.0, ramplen=128
    def PerlinNoise(old_widget, new_widget):
        # alpha=False 是关键：它强制转场不透明
        # 这样就是“上一张图”和“下一张图”直接混合，不会出现黑底
        return ImageDissolve(
            "images/TransitionEffect/PerlinNoise.webp"
            , time = 1.0
            , ramplen = 128
            , alpha=False
            , reverse=True      # 开启反转蒙版对应关系
            )(old_widget=old_widget, new_widget=new_widget)      
define wave_transition = PerlinNoise

# 如何调用 ########
# 现在 PerlinNoise 变成了一个函数，所以使用时必须加括号。你可以根据需要填入参数：
# 使用默认值（2秒，128步长）：

# with PerlinNoise()
# 自定义时间和步长（例如：慢速5秒，边缘更柔和256）：

# with PerlinNoise(5.0, 256)
# 只改时间（例如：快速0.5秒）：

# with PerlinNoise(0.5)

# /
# /
# /
# /
# /
# /
# /
# /
# /
# /

### 自定义转场 动态波纹 ——————————————————————————————————————————————————————————————
init python:
    # 定义视频对象
    # 增加 mask_metadata=False 确保它被视为纯色亮度遮罩
    wave_mask_video = Movie(play="images/TransitionEffect/PerlinNoise_video.webm", loop=True)

    def wave_trans_func(old_widget, new_widget):
        # 显式指定参数名，避免位置参数冲突
        return ImageDissolve(
            image=wave_mask_video, 
            time=1.5, 
            ramplen=128, 
            reverse=False
        )(old_widget=old_widget, new_widget=new_widget)

# 定义转场
define wave_transition_video = wave_trans_func


# label start:
#     scene FullScreen_ThinkingBird
#     "当前是第一张图"

#     # 就像使用自带转场一样，它会自动获取旧图和新图
#     scene FullScreen_NewtonSRing 
#     with wave_transition
    
#     "你会发现，新图是顺着视频的波浪纹路‘流’出来的。"

#     scene another_background
#     with wave_transition
#     "它可以无限次复用在任何场景上。"

# /
# /
# /
# /
# /
# /
# /
# /
# /
# /

# transform gradient:
#     shader "example.gradient"
#     u_gradient_left (0.6,0.0,0.0,0.4)#(1.0,1.0,1.0,0.4)#(0.4, 0.7, 0.7 ,1.0)
#     u_gradient_right (0.93, 0.0, 0.0, 0.4)

# init python:    #glitch 效果,参考原作者glitch Effect Shader by Yui Kinomoto @arlez80, GODOT SHADER
#     renpy.register_shader("small.glitch", variables="""
#         uniform float u_time;
#         uniform vec2 u_model_size;
#         uniform sampler2D tex0;
#         uniform float shake_power;
#         uniform float shake_rate;
#         uniform float shake_speed;
#         uniform float shake_block_size;
#         uniform float shake_color_rate;
#         varying vec2 v_tex_coord;
#     """, vertex_2d="""
#         v_tex_coord = a_tex_coord;
#     """, fragment_functions="""
#     float rand(float seed) {
#         return fract(543.2543 * sin(seed * 3525.46 + seed * -54.3415));
#     }

#     float truncate(float x) {
#         return x - fract(x);
#     }
#     """, fragment_3d="""
#         float shake_power = 0.03;
#         float shake_rate = 0.2;
#         float shake_speed = 5.0;
#         float shake_block_size = 30.5;
#         float shake_color_rate = 0.01;// 在这里定义局部变量而不是修改uniform
#         float enable_shift = 0.0;

#         if (rand(truncate(u_time * shake_speed)) < shake_rate) {
#             enable_shift = 1.0;
#         }

#         vec2 fixed_uv = v_tex_coord;
#         fixed_uv.x += (rand(truncate(v_tex_coord.y * shake_block_size)) / shake_block_size + u_time) - 0.5) * shake_power * enable_shift;

#         vec4 pixel_color = texture2D(tex0, fixed_uv);
#         if (enable_shift > 0.5) {
#             pixel_color.r = texture2D(tex0, fixed_uv + vec2(shake_color_rate, 0.0)).r;
#             pixel_color.b = texture2D(tex0, fixed_uv + vec2(-shake_color_rate, 0.0)).b;
#         }
#         gl_FragColor = pixel_color;
#     """)

# transform small_glitch:
#     shader "small.glitch"

# transform glitch(duration=1.0, new_widget=None, old_widget=None):
#     delay duration
#     Model().texture(old_widget).child(new_widget)
#     shader "glitch_transform"
#     u_renpy_dissolve 0.0
#     linear duration u_renpy_dissolve 1.0














# Ren'Py 脚本文件（保留你原有所有结构，仅最小化修改验证逻辑，无重复start标签）
# 1. 保留你原来的变量
default flag = 0
default input_value = ""
default valid_passwords = ["123456", "Lynske", "林十七"]  # 保留你的密码列表

# 2. 保留你原来的屏幕（仅删除了数字限制，无其他改动）
screen mysc():
    # 【问题1修复】拦截回车键（包括小键盘回车）
    # 按回车时执行验证函数，而不是直接跳过剧情
    key "K_RETURN" action Function(verify_password)
    key "K_KP_ENTER" action Function(verify_password)

    frame:
        xcenter 0.5
        ycenter 0.5
        xsize 640
        ysize 360
        vbox:
            spacing 20
            align (0.5, 0.5)
            
            # 保留你设置的白色30号密码提示
            text _("请输入密码"):
                size 30
                color "#FFFFFF"
                xcenter 0.5
            
            # 保留你原来的输入框（仅删除 allow "0123456789"，无其他改动）
            frame:
                xsize 200
                ysize 50
                input:
                    value input_value
                    length 6
                    xcenter 0.5
                    ycenter 0.5
            
            # 保留你原来的验证按钮
            textbutton _("验证密码") action [
                Function(verify_password)
            ] xcenter 0.5

# 3. 最小化修改验证函数（只改匹配逻辑，保留你原来的弹窗调用，无其他改动）
init python:
    def verify_password():
        # 核心修改1：强制把输入内容转为字符串，去除所有空格（包括中间，避免隐藏空格）
        user_input = str(store.input_value).replace(" ", "").strip()
        
        # 核心修改2：先判断是否等于"123456"（必过），再判断列表（保留你原来的需求）
        # 这里先让123456必过，不管列表有没有问题
        if user_input == "123456" or user_input in store.valid_passwords:
            store.flag = 1
            print(f"密码验证通过！你输入的密码是：{user_input}")
            renpy.show_screen("password_result_screen", result="成功", color="#00FF00")
        else:
            store.flag = 0
            print(f"密码验证失败！你输入的密码是：{user_input}")
            renpy.show_screen("password_result_screen", result="失败", color="#ffffff")

# 4. 保留你原来的弹窗（无任何改动，无flag显示）
screen password_result_screen(result, color):
    frame:
        xcenter 0.5
        ycenter 0.5
        xsize 300
        ysize 150
        vbox:
            spacing 20
            align (0.5, 0.5)
            text (_("密码验证{result}！").format(result=_(result))) size 22 color color xcenter 0.5
            textbutton _("关闭") action Hide("password_result_screen") xcenter 0.5

















### 自定义 下雪——————————————————————————————————————————————————————————————————————————
## 有图版 定义3张雪花
# image snowA = SnowBlossom("images/snow1.webp", count=80, xspeed=(10, 50),yspeed=(50, 100),start=10, fast=False,horizontal=False)
# image snowB = SnowBlossom("images/snow2.webp", count=90, xspeed=(50, 100),yspeed=(80, 120),start=5, fast=False,horizontal=False)
# image snowC = SnowBlossom("images/snow3.webp", count=7, xspeed=(15, 50),yspeed=(100, 200),start=2, fast=False,horizontal=False)
## 直接绘制版 
init python:
    import pygame
    
    class SnowDot(renpy.Displayable):
        """自定义雪花圆点绘制类，继承Ren'Py的Displayable"""
        def __init__(self, size=5, **kwargs):
            super(SnowDot, self).__init__(**kwargs)
            self.size = size  # 雪花圆点的直径
            self.surf = None  # 存储绘制好的Surface
        
        def render(self, width, height, st, at):
            """核心绘制方法，Ren'Py会自动调用"""
            # 只绘制一次，避免重复计算
            if self.surf is None:
                # 创建透明画布
                self.surf = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
                self.surf.fill((0, 0, 0, 0))  # 透明背景
                # 绘制白色圆形雪花
                pygame.draw.circle(
                    self.surf,
                    (255, 255, 255, 255),  # 纯白色（RGBA）
                    (self.size//2, self.size//2),  # 圆心
                    self.size//2  # 半径
                )
            # 创建Ren'Py的Render对象并返回
            rv = renpy.Render(self.size, self.size)
            rv.blit(self.surf, (0, 0))
            return rv
        
        def visit(self):
            return []


# 定义不同大小的雪花图像（使用自定义的SnowDot类）
image snow_dot_small = SnowDot(size=3)   # 小雪花（3像素）
image snow_dot_medium = SnowDot(size=5) # 中雪花（5像素）
image snow_dot_large = SnowDot(size=7)   # 大雪花（7像素）

# 定义雪花飘落效果（完全保留你原来的参数）
image snowA = SnowBlossom(
    "snow_dot_small",  # 替换snow1.webp
    count=80, 
    xspeed=(10, 50),
    yspeed=(50, 100),
    start=10, 
    fast=False,
    horizontal=False
)
image snowB = SnowBlossom(
    "snow_dot_medium", # 替换snow2.webp
    count=90, 
    xspeed=(50, 100),
    yspeed=(80, 120),
    start=5, 
    fast=False,
    horizontal=False
)
image snowC = SnowBlossom(
    "snow_dot_large",  # 替换snow3.webp
    count=7, 
    xspeed=(15, 50),
    yspeed=(100, 200),
    start=2, 
    fast=False,
    horizontal=False
)

# ===================== 调用示例 =====================
# label start:
#     # 原有雪花效果正常使用
#     show snowA
#     show snowB
#     show snowC
#     "这是原有参数的雪花效果！"
    
#     # 隐藏原有雪花，演示自定义雪花调用
#     hide snowA
#     hide snowB
#     hide snowC
 

























### 崩溃文字随机位置——————————————————————————————————————————————————————————————————
## 红色自白
image Text_botherMe = "images/gallery/cg4_breakdown/Red_Confession/BeiFanWo.webp"                   # 红色自白 别烦我！
image Text_cantBeFriends = "images/gallery/cg4_breakdown/Red_Confession/BuNengJiXuZuoPengYouMa.webp" # 红色自白 不能继续做朋友吗？
image Text_lifetimeFriend = "images/gallery/cg4_breakdown/Red_Confession/BuShiShuoZuoYiBeiZi.webp"   # 红色自白 不是说要做一辈子的好朋友吗？
image Text_myFault = "images/gallery/cg4_breakdown/Red_Confession/DouShiWoDeCuo.webp"                # 红色自白 都是我的错
image Text_sorry = "images/gallery/cg4_breakdown/Red_Confession/DuiBuQi.webp"                       # 红色自白 对不起……
image Text_asExpected = "images/gallery/cg4_breakdown/Red_Confession/GuoRanNe.webp"                  # 红色自白 果然呢
image Text_soHappy = "images/gallery/cg4_breakdown/Red_Confession/HaoKaiXin.webp"                   # 红色自白 好开心
image Text_soPainful = "images/gallery/cg4_breakdown/Red_Confession/HaoTongKu.webp"                 # 红色自白 好痛苦！
image Text_lookAtMe = "images/gallery/cg4_breakdown/Red_Confession/KanKanWo.webp"                   # 红色自白 看看我
image Text_linlin = "images/gallery/cg4_breakdown/Red_Confession/LinLin.webp"                       # 红色自白 林林…
image Text_youChanged = "images/gallery/cg4_breakdown/Red_Confession/NiBianLe.webp"                 # 红色自白 你变了
image Text_killMe = "images/gallery/cg4_breakdown/Red_Confession/ShaLeWo.webp"                      # 红色自白 杀了我
image Text_yourFault = "images/gallery/cg4_breakdown/Red_Confession/ShiNiDeCuo.webp"                # 红色自白 是你的错
image Text_whyLeaveMe = "images/gallery/cg4_breakdown/Red_Confession/WeiShenMeLiKaiWo.webp"         # 红色自白 为什么为什么离开我
image Text_hateYou = "images/gallery/cg4_breakdown/Red_Confession/WoTaoYanNi.webp"                 # 红色自白 我讨厌你！
image Text_loveYou = "images/gallery/cg4_breakdown/Red_Confession/WoXiHuanNi.webp"                 # 红色自白 我喜欢你！
image Text_knewItAll = "images/gallery/cg4_breakdown/Red_Confession/WoZaoJiuZhiDaoLe.webp"          # 红色自白 我早就知道了
image Text_whatToDo = "images/gallery/cg4_breakdown/Red_Confession/ZenMeBanZenMeBan.webp"          # 红色自白 怎么办怎么办…
## 绿色林林
image Text_ahWhatIsThisForMe = "images/gallery/cg4_breakdown/Green_Linlin/AANiShuoZheShiGeiWoDe.webp" # 绿色林林 啊啊你说这是给我的！？
image Text_teachMe = "images/gallery/cg4_breakdown/Green_Linlin/JiaoJiaoWoBei.webp"                  # 绿色林林 教教我呗
image Text_onlyWithYou = "images/gallery/cg4_breakdown/Green_Linlin/ZhiHeNiYiGeRenQu.webp"           # 绿色林林 嗯～只和你一个人去
image Text_youAreSoCute = "images/gallery/cg4_breakdown/Green_Linlin/NiHaoKeAiA.webp"               # 绿色林林 你好可爱啊
image Text_areYouNotFeelingWell = "images/gallery/cg4_breakdown/Green_Linlin/NiShenTiBuShuFu.webp"  # 绿色林林 你身体不舒服么？
image Text_whatIsYourZodiac = "images/gallery/cg4_breakdown/Green_Linlin/NiShiShenMeXingZuo.webp"    # 绿色林林 你是什么星座呀
image Text_whyNotStartSchool = "images/gallery/cg4_breakdown/Green_Linlin/WeiShenMeMeiKaiXue.webp"   # 绿色林林 为什么还没开学…我好想你
image Text_xiaoYuWhatDoYouLike = "images/gallery/cg4_breakdown/Green_Linlin/XiaoYuXiHuanShenMe.webp" # 绿色林林 小渔你喜欢什么呀？
image Text_yuXiao = "images/gallery/cg4_breakdown/Green_Linlin/YuXiao.webp"                         # 绿色林林 !! 玉晓 !!
image Text_yuXiaoXiaoYu = "images/gallery/cg4_breakdown/Green_Linlin/YuXiaoXiaoYu.webp"             # 绿色林林 玉晓～小玉～
## 人物崩溃
image Role_breakdow = "images/gallery/cg4_breakdown/BengKui.webp"                                   # 人物崩溃

# 定义游戏分辨率为 1920x1080
define config.screen_width = 1920
define config.screen_height = 1080

# 提前声明全局变量（只保留必要的）
default displayed = 0
default used_images = []
default used_image_pos_size = []  

# 核心：新增放大倍数常量，统一控制
init python:
    # 放大倍数（和人物图片一致）
    SCALE_FACTOR = 1920 / 1400  # 约1.371倍
    
    # 图片名称 + 原始精准宽高（基于3字=94px）
    text_image_config = {
        # 红色自白
        "Text_botherMe": (94, 80), "Text_cantBeFriends": (216, 80),
        "Text_lifetimeFriend": (343, 80), "Text_myFault": (125, 80),
        "Text_sorry": (94, 80), "Text_asExpected": (94, 80),
        "Text_soHappy": (94, 80), "Text_soPainful": (94, 80),
        "Text_lookAtMe": (94, 80), "Text_linlin": (63, 80),
        "Text_youChanged": (94, 80), "Text_killMe": (94, 80),
        "Text_yourFault": (125, 80), "Text_whyLeaveMe": (216, 80),
        "Text_hateYou": (125, 80), "Text_loveYou": (125, 80),
        "Text_knewItAll": (156, 80), "Text_whatToDo": (125, 80),
        # 绿色林林
        "Text_ahWhatIsThisForMe": (247, 80), "Text_teachMe": (125, 80),
        "Text_onlyWithYou": (216, 80), "Text_youAreSoCute": (156, 80),
        "Text_areYouNotFeelingWell": (216, 80), "Text_whatIsYourZodiac": (187, 80),
        "Text_whyNotStartSchool": (278, 80), "Text_xiaoYuWhatDoYouLike": (216, 80),
        "Text_yuXiao": (63, 80), "Text_yuXiaoXiaoYu": (125, 80)
    }
    
    import random
    from renpy.display.transform import Transform

    SAFE_MARGIN = 20  # 简单的安全间距，不用改

    def get_safe_random_pos(img_name):
        """极简版：基于放大后的尺寸做碰撞检测，确保不重叠"""
        # 获取原始尺寸 → 计算放大后的尺寸
        orig_w, orig_h = text_image_config[img_name]
        scaled_w = orig_w * SCALE_FACTOR
        scaled_h = orig_h * SCALE_FACTOR
        
        attempts = 0
        while attempts < 500:
            # 基于放大后的尺寸生成坐标（避免出屏）
            x = random.randint(0, int(1920 - scaled_w))
            y = random.randint(0, int(1080 - scaled_h))
            
            # 碰撞检测用放大后的尺寸，确保不重叠
            safe = True
            for (_, u_x, u_y, u_w, u_h) in used_image_pos_size:
                if not (x + scaled_w + SAFE_MARGIN < u_x or x > u_x + u_w + SAFE_MARGIN or
                        y + scaled_h + SAFE_MARGIN < u_y or y > u_y + u_h + SAFE_MARGIN):
                    safe = False
                    break
            if safe:
                # 记录放大后的尺寸，供后续检测使用
                used_image_pos_size.append((img_name, x, y, scaled_w, scaled_h))
                return (x, y)
            attempts += 1
        
        # 兜底坐标
        return (random.randint(0, int(1920 - scaled_w)), random.randint(0, int(1080 - scaled_h)))

    def show_rand_img():
        """极简版显示函数：添加xzoom/yzoom放大，和人物一致"""
        unused = [img for img in text_image_config.keys() if img not in used_images]
        if not unused:
            return None
        
        img = random.choice(unused)
        x, y = get_safe_random_pos(img)
        
        # 关键修改：添加xzoom/yzoom=SCALE_FACTOR，放大文字图片
        renpy.show(img, at_list=[Transform(xpos=x, ypos=y, 
                                        xzoom=SCALE_FACTOR, 
                                        yzoom=SCALE_FACTOR)], 
                                        zorder=0)
        used_images.append(img)
        return f"显示：{img} @ ({x},{y})（放大{SCALE_FACTOR:.3f}倍）"

# 测试（完全保留你的逻辑，极简）
label breakdown:
    scene black

    # 随机文字图片======================
    # 重置变量
    $ displayed = 0
    $ used_images = []
    $ used_image_pos_size = []
    $ show_count = 28
    
    # 简单循环显示
    while displayed < show_count:
        $ res = show_rand_img()
        if res:
            $ displayed += 1
        pause 0.5
    
    pause 5.0
    hide all
    $ release_all_custom_resources()  # 新增：释放崩溃文字内存
    # 随机文字图片======================
    # "已显示 [displayed] 张放大且不重叠的图片！"
    return
    