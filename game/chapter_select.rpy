# 章节选择界面（独立文件，与「自定义画廊」完全分离）
# 单独一页，与设置/关于/读档不同框架；锁图为同目录 ChapterBox_locked
# 入口：菜单中「章节选择」调用 ShowMenu("chapter_select_screen")

# ==============================================================================
# 全局配置与变量、定义动画
# ==============================================================================

# 1. 折叠间距配置 (修改这里可以调整折叠后的松紧)
# 50 = 紧密 (扑克牌效果)
# 100 = 松散
define fold_gap = 30

# 2. 状态变量
# 定义全局变量 (移到 screen 外面以确保全局可访问)
# 用于记录当前是否处于“折叠”状态
default cw_folded = False   # 主线章节折叠状态
default dlc_folded = False  # DLC章节折叠状态

# 3. 动画变换
# 定义平滑移动的变换效果 (ATL Transform)
# 参数 target_x: 目标 X 坐标
# 参数 target_y: 目标 Y 坐标 (默认 320)
transform sliding_move(target_x, target_y=320):
    subpixel True       # 开启亚像素渲染，让移动更顺滑，防止抖动
    ease 0.5 xpos target_x ypos target_y  # 使用 ease 曲线在 0.5 秒内平滑过渡

################################################################################
## 步骤1：章节盒子图 + 锁图（同目录）
################################################################################
# 新增 ChapterBox_0 相关图片定义
image ChapterBox_0 = "images/ChapterBox/ChapterBox_0.webp"
image ChapterBox_0_hover = "images/ChapterBox/ChapterBox_0_hover.webp"

image ChapterBox_1 = "images/ChapterBox/ChapterBox_1.webp"
image ChapterBox_2 = "images/ChapterBox/ChapterBox_2.webp"
image ChapterBox_3 = "images/ChapterBox/ChapterBox_3.webp"
image ChapterBox_4 = "images/ChapterBox/ChapterBox_4.webp"
image ChapterBox_5 = "images/ChapterBox/ChapterBox_5.webp"
image ChapterBox_dlc1 = "images/ChapterBox/ChapterBox_dlc1.webp"

image ChapterBox_locked = "images/ChapterBox/ChapterBox_locked.webp"
image ChapterBox_ComingSoon = "images/ChapterBox/ChapterBox_ComingSoon.webp"

image Chapter_BarBox_cw = "images/ChapterBox/Chapter_BarBox_cw.webp"         #尺寸w650，h85 ；位置x200，y155，只显示 无功能
image Chapter_BarBox_dlc1 = "images/ChapterBox/Chapter_BarBox_dlc1.webp"     #尺寸w650，h85 ；位置x相对于ChapterBox_dlc1左偏120，y155，只显示 无功能


image ChapterBox_1_hover = "images/ChapterBox/ChapterBox_1_hover.webp"
image ChapterBox_2_hover = "images/ChapterBox/ChapterBox_2_hover.webp"
image ChapterBox_3_hover = "images/ChapterBox/ChapterBox_3_hover.webp"
image ChapterBox_4_hover = "images/ChapterBox/ChapterBox_4_hover.webp"
image ChapterBox_5_hover = "images/ChapterBox/ChapterBox_5_hover.webp"
image ChapterBox_dlc1_hover = "images/ChapterBox/ChapterBox_dlc1_hover.webp"

image ChapterBox_locked_hover = "images/ChapterBox/ChapterBox_locked_hover.webp"
image ChapterBox_ComingSoon_hover = "images/ChapterBox/ChapterBox_ComingSoon_hover.webp"

image Chapter_BarBox_cw_hover = "images/ChapterBox/Chapter_BarBox_cw_hover.webp"         #尺寸w650，h85 ；位置x200，y155，只显示 无功能
image Chapter_BarBox_dlc1_hover = "images/ChapterBox/Chapter_BarBox_dlc1_hover.webp"     #尺寸w650，h85 ；位置x相对于ChapterBox_dlc1左偏120，y155，只显示 无功能


define fold_paper = "music/sound3/turn-the-page-442329.opus"

################################################################################
## 步骤2：章节解锁持久化变量 + 跳转用函数
################################################################################
init python:
    # 新增 ChapterBox_0 解锁变量
    if not hasattr(persistent, "unlock_ch0"):
        persistent.unlock_ch0 = True
    if not hasattr(persistent, "unlock_ch1"):
        persistent.unlock_ch1 = True
    if not hasattr(persistent, "unlock_ch2"):
        persistent.unlock_ch2 = False
    if not hasattr(persistent, "unlock_ch3"):
        persistent.unlock_ch3 = False
    if not hasattr(persistent, "unlock_ch4"):
        persistent.unlock_ch4 = False
    if not hasattr(persistent, "unlock_ch5"):
        persistent.unlock_ch5 = False
    if not hasattr(persistent, "unlock_dlc1"):
        persistent.unlock_dlc1 = False
    if not hasattr(persistent, "unlock_ComingSoon"):
        persistent.unlock_ComingSoon = False

    def set_chapter_and_start(chapter_label):
        persistent.start_chapter = chapter_label

################################################################################
## 步骤3：章节选择界面（单独款，与画廊单独款同结构：vbox + hbox + 返回）
## 首图 380×570、左上 (108,260)、横向间距 60
################################################################################
screen chapter_select_screen():
    tag menu
    default cw_language_open = False
    

    # add "gui/main_menu.webp"  # 可选：章节界面背景图，需要时取消注释
    add "images/screen_2/FullScreen_NewtonSRing.webp"  # 可选：章节界面背景图，需要时取消注释

    # --- 滚动区域 --
    viewport:
        id "chapter_viewport"
        scrollbars None             # 【修改1】隐藏滚动条。显示的话就写"horizontal"，没有的话就写none
        draggable True              # 鼠标拖动即可滚动
        mousewheel True             # 允许滚轮滚动
        xsize 1.0       # 默认1.0
        ysize 1080      # 默认900，我修改了

        # 内容层 (Fixed 布局，允许绝对定位)
        fixed:
            xsize 3900  # 加宽以容纳新增的ChapterBox_0
            ysize 1080
            # 可横向滑动的区域：首图在 (108,260)，间隔 60

            # ==============================================================
            # 坐标计算公式说明 (供您参考)
            # ==============================================================
            # 展开间距 = 350 (290宽 + 60缝)
            # 折叠间距 = fold_gap (默认50)
            #
            # ChapterBox_0 坐标 = 320 (最左侧)
            # 第N章坐标 = 320 + (fold_gap if cw_folded else 350) * N
            #
            # DLC起始坐标 = (最后一章的坐标) + 290 + 190
            # DLC第M章坐标 = DLC起始坐标 + (fold_gap if dlc_folded else 350) * (M-1)
            # ==============================================================

            # ==============================================================
            # 章节盒子列表 (倒序书写：最右边的在最上面写，最左边的在最后写)
            # 渲染顺序：敬请期待 -> DLC2 -> DLC1 -> Ch6 -> Ch5 -> ... -> Ch1 -> Ch0
            # ==============================================================



            # ----------------------------------------------------------
            # [底层] 敬请期待 (永远在最后)
            # ----------------------------------------------------------
            # 它是 DLC 区域的第 2 个元素 (索引1，DLC1是索引0)
            # 坐标依赖: DLC1的位置
            imagebutton:
                idle cw_card_art("images/ChapterBox/ChapterBox_ComingSoon.webp")
                hover cw_card_art("images/ChapterBox/ChapterBox_ComingSoon_hover.webp")
                xsize 290 ysize 525
                # 逻辑：如果DLC折叠了，点击就展开；否则无动作
                action If(dlc_folded, SetVariable("dlc_folded", False), None)
                # 修改：*4 改为 *5 (新增ChapterBox_0后，原有章节索引+1)
                hovered Function(cw_set_card_hover, 1, True, True)
                unhovered Function(cw_set_card_hover, 1, True, False)
                at cw_card_motion(1, True)

            # ----------------------------------------------------------
            # [模板] DLC 2 (如果您要加 DLC2，请取消注释并修改)
            # ----------------------------------------------------------
            # 它是 DLC 区域的第 2 个元素 (此时敬请期待要变成第3个，索引*2)
            # if persistent.unlock_dlc2:
            #     imagebutton:
            #         idle "images/ChapterBox/ChapterBox_dlc2.webp"
            #         hover "images/ChapterBox/ChapterBox_dlc2_hover.webp"
            #         xsize 290 ysize 525
            #         action If(dlc_folded, SetVariable("dlc_folded", False), Start("dlc2_start"))
            #         # 坐标: DLC1位置 + 间距 * 1
            #         at sliding_move( (320 + (fold_gap if cw_folded else 350)*5 + 480) + (fold_gap if dlc_folded else 350)*1 )
            # else:
            #     imagebutton:
            #         idle "images/ChapterBox/ChapterBox_locked.webp"
            #         hover "images/ChapterBox/ChapterBox_locked_hover.webp"
            #         xsize 290 ysize 525
            #         action If(dlc_folded, SetVariable("dlc_folded", False), None)
            #         at sliding_move( (320 + (fold_gap if cw_folded else 350)*5 + 480) + (fold_gap if dlc_folded else 350)*1 )


            # ----------------------------------------------------------
            # DLC 1 (DLC区域的基准点)
            # ----------------------------------------------------------
            if (renpy.loadable("dlc/dlc1.rpa") or renpy.loadable("dlc/dlc1.rpyc") or renpy.loadable("dlc/dlc1.rpy")) and persistent.unlock_dlc1:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_dlc1.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_dlc1_hover.webp")
                    xsize 290 ysize 525
                    # 逻辑：如果DLC折叠，点击展开；否则开始游戏
                    action If(dlc_folded, SetVariable("dlc_folded", False), Start("dlc1_start"))
                    # 修改：*4 改为 *5
                    hovered Function(cw_set_card_hover, 0, True, True)
                    unhovered Function(cw_set_card_hover, 0, True, False)
                    at cw_card_motion(0, True)
            else:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_locked.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_locked_hover.webp")
                    xsize 290 ysize 525
                    # 逻辑：即使锁定，折叠时点击也能展开
                    action If(dlc_folded, SetVariable("dlc_folded", False), None)
                    # 修改：*4 改为 *5
                    hovered Function(cw_set_card_hover, 0, True, True)
                    unhovered Function(cw_set_card_hover, 0, True, False)
                    at cw_card_motion(0, True)


            # ----------------------------------------------------------
            # [模板] 第 6 章 (如果您要加第6章，请取消注释)
            # ----------------------------------------------------------
            # 注意：如果加了第6章，上面的 DLC 计算公式里的 *5 都要改成 *6 ！
            # if persistent.unlock_ch6:
            #     imagebutton:
            #         idle "images/ChapterBox/ChapterBox_6.webp"
            #         hover "images/ChapterBox/ChapterBox_6_hover.webp"
            #         xsize 290 ysize 525
            #         action If(cw_folded, SetVariable("cw_folded", False), [Function(set_chapter_and_start, "part_6"), Start()])
            #         # 坐标: 320 + 间距 * 6
            #         at sliding_move(320 + (fold_gap if cw_folded else 350) * 6)
            # else:
            #     imagebutton:
            #         idle "images/ChapterBox/ChapterBox_locked.webp"
            #         hover "images/ChapterBox/ChapterBox_locked_hover.webp"
            #         xsize 290 ysize 525
            #         action If(cw_folded, SetVariable("cw_folded", False), None)
            #         at sliding_move(320 + (fold_gap if cw_folded else 350) * 6)


            # ----------------------------------------------------------
            # 第 5 章
            # ----------------------------------------------------------
            if persistent.unlock_ch5:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_5.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_5_hover.webp")
                    xsize 290 ysize 525
                    # 逻辑：如果主线折叠，点击展开；否则跳转
                    action If(cw_folded, SetVariable("cw_folded", False), [Function(set_chapter_and_start, "part_5"), Start()])
                    # 修改：*4 改为 *5
                    hovered Function(cw_set_card_hover, 5, False, True)
                    unhovered Function(cw_set_card_hover, 5, False, False)
                    at cw_card_motion(5)
            else:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_locked.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_locked_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), None)
                    # 修改：*4 改为 *5
                    hovered Function(cw_set_card_hover, 5, False, True)
                    unhovered Function(cw_set_card_hover, 5, False, False)
                    at cw_card_motion(5)

            # ----------------------------------------------------------
            # 第 4 章
            # ----------------------------------------------------------
            if persistent.unlock_ch4:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_4.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_4_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), [Function(set_chapter_and_start, "part_4"), Start()])
                    # 修改：*3 改为 *4
                    hovered Function(cw_set_card_hover, 4, False, True)
                    unhovered Function(cw_set_card_hover, 4, False, False)
                    at cw_card_motion(4)
            else:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_locked.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_locked_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), None)
                    # 修改：*3 改为 *4
                    hovered Function(cw_set_card_hover, 4, False, True)
                    unhovered Function(cw_set_card_hover, 4, False, False)
                    at cw_card_motion(4)

            # ----------------------------------------------------------
            # 第 3 章
            # ----------------------------------------------------------
            if persistent.unlock_ch3:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_3.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_3_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), [Function(set_chapter_and_start, "part_3"), Start()])
                    # 修改：*2 改为 *3
                    hovered Function(cw_set_card_hover, 3, False, True)
                    unhovered Function(cw_set_card_hover, 3, False, False)
                    at cw_card_motion(3)
            else:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_locked.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_locked_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), None)
                    # 修改：*2 改为 *3
                    hovered Function(cw_set_card_hover, 3, False, True)
                    unhovered Function(cw_set_card_hover, 3, False, False)
                    at cw_card_motion(3)

            # ----------------------------------------------------------
            # 第 2 章
            # ----------------------------------------------------------
            if persistent.unlock_ch2:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_2.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_2_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), [Function(set_chapter_and_start, "part_2"), Start()])
                    # 修改：*1 改为 *2
                    hovered Function(cw_set_card_hover, 2, False, True)
                    unhovered Function(cw_set_card_hover, 2, False, False)
                    at cw_card_motion(2)
            else:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_locked.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_locked_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), None)
                    # 修改：*1 改为 *2
                    hovered Function(cw_set_card_hover, 2, False, True)
                    unhovered Function(cw_set_card_hover, 2, False, False)
                    at cw_card_motion(2)

            # ----------------------------------------------------------
            # 第 1 章
            # ----------------------------------------------------------
            if persistent.unlock_ch1:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_1.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_1_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), [Function(set_chapter_and_start, "part_1"), Start()])
                    # 修改：320 改为 320 + 间距 * 1
                    hovered Function(cw_set_card_hover, 1, False, True)
                    unhovered Function(cw_set_card_hover, 1, False, False)
                    at cw_card_motion(1)
            else:
                imagebutton:
                    idle cw_card_art("images/ChapterBox/ChapterBox_locked.webp")
                    hover cw_card_art("images/ChapterBox/ChapterBox_locked_hover.webp")
                    xsize 290 ysize 525
                    action If(cw_folded, SetVariable("cw_folded", False), None)
                    # 修改：320 改为 320 + 间距 * 1
                    hovered Function(cw_set_card_hover, 1, False, True)
                    unhovered Function(cw_set_card_hover, 1, False, False)
                    at cw_card_motion(1)

            # ----------------------------------------------------------
            # [最顶层] 第 0 章 (新增，默认永远可用)
            # ----------------------------------------------------------
            imagebutton:
                idle cw_card_art("images/ChapterBox/ChapterBox_0.webp")
                hover cw_card_art("images/ChapterBox/ChapterBox_0_hover.webp")
                xsize 290 ysize 525
                action If(cw_folded, SetVariable("cw_folded", False), [Function(set_chapter_and_start, "part_0"), Start()])
                hovered Function(cw_set_card_hover, 0, False, True)
                unhovered Function(cw_set_card_hover, 0, False, False)
                id "chapter_card_0"
                at cw_card_motion(0)

            for n, cn, en in [(0, "序", "Prologue"), (1, "江边奇遇", "Riverside Adventure"), (2, "小镇的散步之旅", "Town Walk"), (3, "冬季症候群", "Winter Syndrome"), (4, "无法抓住的幸福", "Unforgettable happiness"), (5, "逐冬", "Chasing Winter")]:
                if n == 0 or getattr(persistent, "unlock_ch%d" % n, False):
                    use chapter_card_title(cn, en, n) id ("main_title", n)
                else:
                    use chapter_card_title("未解锁", "Locked", n) id ("main_title", n)

            if (renpy.loadable("dlc/dlc1.rpa") or renpy.loadable("dlc/dlc1.rpyc") or renpy.loadable("dlc/dlc1.rpy")) and persistent.unlock_dlc1:
                use chapter_card_title("回到2022", "Reverse2022", 0, True) id "dlc_title"
            else:
                use chapter_card_title("未解锁", "Locked", 0, True) id "dlc_title"
            use chapter_card_title("敬请期待", "Coming Soon", 1, True) id "coming_title"
            use chapter_card_title("主线章节", "Chasing Winter", 0, False, True) id "main_group"
            use chapter_card_title("扩展章节", "Extra Chapters", 0, True, True) id "extra_group"

            # ==============================================================
            # 顶部装饰条
            # ==============================================================

            if _preferences.language == "korean":
                imagebutton:
                    idle Transform("gui/chapter_titles/ko_header_main.webp", xysize=(650, 85))
                    hover Transform("gui/chapter_titles/ko_header_main.webp", xysize=(650, 85), alpha=0.8)
                    xpos 300
                    ypos 155
                    action [ToggleVariable("cw_folded"), Play("sound", fold_paper)]
                imagebutton:
                    idle Transform("gui/chapter_titles/ko_header_extra.webp", xysize=(650, 85))
                    hover Transform("gui/chapter_titles/ko_header_extra.webp", xysize=(650, 85), alpha=0.8)
                    action [ToggleVariable("dlc_folded"), Play("sound", fold_paper)]
                    at cw_card_motion(0, True, True)
            else:
                # CW Bar
                imagebutton:
                    idle "images/ChapterBox/Chapter_BarBox_cw.webp"
                    hover "images/ChapterBox/Chapter_BarBox_cw_hover.webp"
                    xpos 300
                    ypos 155
                    # 点击切换变量 + 播放音效
                    action [ToggleVariable("cw_folded"), Play("sound", fold_paper)]

                # DLC Bar
                imagebutton:
                    idle "images/ChapterBox/Chapter_BarBox_dlc1.webp"
                    hover "images/ChapterBox/Chapter_BarBox_dlc1_hover.webp"
                    ypos 155
                    # 点击切换变量 + 播放音效
                    action [ToggleVariable("dlc_folded"), Play("sound", fold_paper)]
                    # 修改：*4 改为 *5
                    at cw_card_motion(0, True, True)


    # 方案1  ——————————————————————————————————————
    # --- 返回按钮 (UI层) 左上角 ---
    # 放在最后，使用 xpos/ypos 强制定位
    # textbutton "返回":
    #     text_size 40
    #     text_color "#FFFFFF"
    #     text_hover_color "#63c9ff"
    #     action Return()
        
    #     # 强制坐标
    #     xpos 100
    #     ypos 60

    # 方案2  ——————————————————————————————————————
    # --- 返回按钮 (UI层) 左下角---
    # 放在最后，使用 xpos/ypos 强制定位
    add "gui/chapter_sidebar_fade.webp" xpos 0 ypos 0 xsize 380 ysize 1080

    textbutton "返回":
        text_size 33
        text_color "#FFFFFF"
        text_hover_color "#63c9ff"
        action Return()
        
        # 左下角位置（可微调）
        xpos 60          
        ypos 1035        
        xanchor 0.0      
        yanchor 1.0      

    # 方案3  ——————————————————————————————————————
    # 返回按钮固定在底部，不被 viewport 遮挡
    # textbutton "返回" action Return() :
    #     xalign 0.5 yalign 1.0 yoffset -80
    use navigation
    use chapter_voice_options

    fixed:
        xpos 1170
        ypos 1035
        yanchor 1.0
        xsize 330
        yfit True
        use voice_language_button("chapter")

    fixed:
        xpos 1530
        ypos 1035
        yanchor 1.0
        xsize 330
        yfit True
        use text_language_button("chapter")

style chapter_language_item is chapter_voice_control:
    xsize 160
    ysize 34
    padding (0, 0)

style chapter_language_item_text is chapter_voice_control_text:
    size 24
    xalign 1.0
