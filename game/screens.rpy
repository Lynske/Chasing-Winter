################################################################################
## 初始化
################################################################################

init offset = -1

##############
## 自定义
##############


################################################################################
## 样式
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.webp", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.webp", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.webp", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.webp", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.webp", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.webp", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.webp", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.webp", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.webp", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.webp"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.webp", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.webp"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.webp", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## 游戏内界面
################################################################################


## 对话界面 ########################################################################
##
## 对话界面用于向用户显示对话。它需要两个参数，who 和 what，分别是叙述角色的名字
## 和所叙述的文本。（如果没有名字，参数 who 可以是 None。）
##
## 此界面必须创建一个 id 为 what 的文本可视控件，因为 Ren'Py 使用它来管理文本显
## 示。它还可以创建 id 为 who 和 id 为 window 的可视控件来应用样式属性。
##
## https://www.renpy.cn/doc/screen_special.html#say


default chapter_style = "cw_textbox"

screen say(who, what):
    style_prefix "say"

    
    window:
        id "window"

        if who is not None:     #如果说话者不是不存在的（有人说话）
            # 就选择对话框
            background ConditionSwitch(
                "chapter_style == 'cw_textbox'",
                    Image("gui/textbox.webp", xalign=0.5, yalign=1.0),
                "chapter_style == 'dlc1_textbox'",
                    Image("gui/textbox.webp", xalign=0.5, yalign=1.0),
                "True",
                    Image("gui/textbox.webp", xalign=0.5, yalign=1.0)
            )

        if who is not None:     #如果有人说话

            # 就显示名字，谁出现就写谁的名字
            window:
                id "namebox"
                style "namebox"
                text who id "who"

        # 不管说话还是不说话，都符合id为what的状态，也就是默认旁白状态
        # 在旁白状态下，没有名字出现，只有文本出现
        # 此时的文本框是默认文本框
        if persistent.cw_bilingual and cw_bilingual_text(what) and preferences.language not in (None, "english"):
            text what id "what" at cw_bilingual_hidden
            vbox:
                xpos gui.dialogue_xpos
                ypos gui.dialogue_ypos
                xsize gui.dialogue_width
                text cw_bilingual_text(what) style "say_dialogue" xpos 0 ypos 0 size 26 font "font/SourceHanSerifCN-Regular-1.otf" id "bilingual_translation" slow True slow_cps True slow_cps_multiplier 1.35
        elif persistent.cw_bilingual and cw_bilingual_text(what):
            vbox:
                xpos gui.dialogue_xpos
                ypos gui.dialogue_ypos
                xsize gui.dialogue_width
                spacing 5
                if preferences.language == "english":
                    text cw_bilingual_text(what) style "say_dialogue" xpos 0 ypos 0 size 26 font "font/SourceHanSerifCN-Regular-1.otf"
                if preferences.language == "english":
                    text what id "what" xpos 0 ypos 0 size 26 font "font/SourceHanSerifCN-Regular-1.otf" slow_cps_multiplier 1.35
                else:
                    text what id "what" xpos 0 ypos 0 size 26 font "font/SourceHanSerifCN-Regular-1.otf"
                if preferences.language is None:
                    text cw_bilingual_typing_text(what, cw_bilingual_text(what)) style "say_dialogue" xpos 0 ypos 0 size 26 font "font/SourceHanSerifCN-Regular-1.otf" id "bilingual_translation" slow True slow_cps True slow_cps_multiplier cw_bilingual_typing_rate(what, cw_bilingual_text(what))
        else:
            text what id "what"

        


# screen say(who, what):
#     style_prefix "say"

    
#     window:
#         id "window"

        # background ConditionSwitch(
        #     "chapter_style == 'cw_textbox'",
        #         Image("gui/textbox.webp", xalign=0.5, yalign=1.0),
        #     "chapter_style == 'dlc1_textbox'",
        #         Image("gui/2textbox.webp", xalign=0.5, yalign=1.0),
        #     "True",
        #         Image("gui/textbox.webp", xalign=0.5, yalign=1.0)
        # )

#         if who is not None:

#             window:
#                 id "namebox"
#                 style "namebox"
#                 text who id "who"

#         text what id "what"


    ## 如果有对话框头像，会将其显示在文本之上。请不要在手机界面下显示这个，因为
    ## 没有空间。Lyn:但是被我注释掉了
    #如果不是移动设备 则
    #if not renpy.variant("small"):
    #    add SideImage() xalign 0.0 yalign 1.0 xpos 80 #头像框在最左侧，然后往右移动80个像素
    #Lyn：如果是手机，则
    if renpy.variant("small"):
        # if renpy.variant("small") or renpy.variant("touch"): #我去掉了touc，因为不需要
        # 手机/平板/触屏：
        add SideImage() xalign 0.0 yalign 1.0 xpos 30
    #Lyn：否则就
    else:
        # 电脑/大屏：原版位置
        add SideImage() xalign 0.0 yalign 1.0 xpos 80   


## 通过 Character 对象使名称框可用于样式化。
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label

## 定义名字轮廓 style
#style namebox_text:
#    color "#ffffff"              # 名字颜色
#    outlines [(2, "#000000", 0, 0)]  # 黑色轮廓，粗细2


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Image("gui/textbox.webp", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.webp", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## 输入界面 ########################################################################
##
## 此界面用于显示 renpy.input。prompt 参数用于传递文本提示。
##
## 此界面必须创建一个 id 为 input 的输入可视控件来接受各种输入参数。
##
## https://www.renpy.cn/doc/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## 选择界面 ########################################################################
##
## 此界面用于显示由 menu 语句生成的游戏内选项。参数 items 是一个对象列表，每个对
## 象都有字幕和动作字段。
##
## https://www.renpy.cn/doc/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.button_text_properties("choice_button")


## 快捷菜单界面 ######################################################################
##
## 快捷菜单显示于游戏内，以便于访问游戏外的菜单。

screen quick_menu():

    ## 确保该菜单出现在其他界面之上，
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("回退") action Rollback()
            textbutton _("历史") action ShowMenu('history')
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("自动") action Preference("auto-forward", "toggle")
            textbutton _("保存") action ShowMenu('save')
            textbutton _("快存") action QuickSave()
            textbutton _("快读") action QuickLoad()
            textbutton _("设置 ") action Function(cw_open_settings)
            textbutton (renpy.translate_string("配音倍速 %gx") % persistent.cw_voice_speed):
                id "voice_speed"
                xsize 190
                text_xalign .5
                text_text_align .5
                action Function(cw_cycle_voice_speed)



## 此代码确保只要用户没有主动隐藏界面，就会在游戏中显示 quick_menu 界面。
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.button_text_properties("quick_button")


################################################################################
## 标题和游戏菜单界面
################################################################################

## 导航界面 ########################################################################
##
## 该界面包含在标题菜单和游戏菜单中，并提供导航到其他菜单，以及启动游戏。

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        #ypos gui.navigation_ypos #默认没有这行代码。我定义了按钮可以垂直移动
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            # textbutton _("开始游戏") action Start()  # 注释掉开始游戏按钮
            pass  # 空语句，避免语法错误

        else:

            textbutton _("历史") action ShowMenu("history")

            textbutton _("保存") action ShowMenu("save")

        # 自定义章节
        textbutton _("章节选择") action ShowMenu("chapter_select_screen")

        textbutton _("读取游戏") action ShowMenu("load")

        textbutton _("设置") id "nav_settings" action Function(cw_open_settings)

        # 自定义画廊
        textbutton _("画廊") action ShowMenu("gallery_screen")

        if _in_replay:

            textbutton _("结束回放") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("标题界面") action MainMenu()

        textbutton _("关于") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## “帮助”对移动设备来说并非必需或相关。
            textbutton _("帮助") action ShowMenu("help")

        # #### 自定义
        # ###dlc功能===================================
        # $ dlc_exists = renpy.loadable("dlc/dlc1.rpa") or renpy.loadable("dlc/dlc1.rpyc") or renpy.loadable("dlc/dlc1.rpy")
        # # 调试用：启动游戏按 Shift+O 打开控制台，能看到 DLC 文件是否存在的日志
        # $ renpy.log(f"DLC文件是否存在: {dlc_exists}")
        # if dlc_exists:
        #     textbutton _("DLC") action Start("dlc1_start") # 在option文件里定义一个dlc_1才行
        # else:
        #     textbutton _("DLC") action Confirm(_("开发中,敬请期待……"), yes=Return(), no=Return())
        # ###===================================

        if renpy.variant("pc"):

            ## 退出按钮在 iOS 上是被禁止使用的，在安卓和网页上也不是必要的。
            textbutton _("退出") action Quit(confirm=not main_menu):
                id "navigation_quit"
                text_color "#ff5c68"
                text_hover_color "#ff9ba3"


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.button_text_properties("navigation_button")































## 标题菜单界面 ######################################################################
##
## 用于在 Ren'Py 启动时显示标题菜单。
##
## https://www.renpy.cn/doc/screen_special.html#main-menu

init python:
    def cw_menu_parallax(trans, st, at):
        mouse_x, mouse_y = renpy.get_mouse_pos()
        target_x = (0.5 - max(0.0, min(1.0, mouse_x / float(config.screen_width)))) * 32.0
        target_y = (0.5 - max(0.0, min(1.0, mouse_y / float(config.screen_height)))) * 18.0
        trans.xoffset += (target_x - trans.xoffset) * 0.12
        trans.yoffset += (target_y - trans.yoffset) * 0.12
        return 1.0 / 30.0

transform cw_main_menu_parallax:
    xalign 0.5
    yalign 0.5
    zoom 1.04
    function cw_menu_parallax

screen main_menu():

    ## 此语句可确保替换掉任何其他菜单界面。
    tag menu

    add gui.main_menu_background at cw_main_menu_parallax id "main_menu_parallax"
    add "snowA":
        alpha 0.65
    add "snowB":
        alpha 0.45

    ## 此空框可使标题菜单变暗。
    # frame:
        # style "main_menu_frame"

    ## use 语句将其他的界面包含进此界面。标题界面的实际内容在导航界面中。
    # use navigation
    use navigation_preset_1

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"
                
    # ========== 新增：左下角独立语言选择组件（稳妥定位，无屏幕尺寸变量） ==========
    ## 屏幕变量：控制语言列表的展开/收起状态（False=收起，True=展开）
    default show_language_menu = False

    ## 关键：全屏 fixed 容器（作为定位载体，确保能精准定位到屏幕左下角）
    ## 该容器充满整个屏幕，其边缘对应屏幕边缘，是按钮定位的基础
    fixed:
        xfill True  # 水平方向充满整个屏幕（不可修改，否则无法全屏定位）
        yfill True  # 垂直方向充满整个屏幕（不可修改，否则无法全屏定位）

        ## 1. 主语言按钮（核心：定位到屏幕左下角，点击切换列表展开/收起）
        #把Text删掉是因为要变成真按钮，然后跟上了导航界面的样式，最终达成变色
        # textbutton Text(_("Language ▼") if show_language_menu else _("Language ▲")):  
        textbutton (_("Language ▼") if show_language_menu else _("Language ▲")):
            ## 绑定按钮样式（按钮宽度、高度在下方 style 中修改，见【按钮尺寸修改区】）
            style "language_main_button"    #变色代码从这里接收
            ## 点击动作：切换 show_language_menu 变量，实现列表展开/收起
            action ToggleScreenVariable("show_language_menu")

            ## ========== 【列表位置  预设2 右下角方案】==========
            ## 列表定位：与主按钮左对齐，在主按钮上方显示，可按需修改以下 2 个参数
            xanchor 1.0  # 列表锚点：左边缘（固定为 0.0，无需修改，保持与主按钮对齐）
            yanchor 1.0  # 列表锚点：下边缘（固定为 1.0，无需修改）
            xalign 1.0   # 锚点对齐容器左边缘（固定为 0.0，无需修改）
            yalign 1.0   # 锚点对齐容器下边缘（固定为 1.0，无需修改）
            xoffset -58   # 【可修改】距离屏幕左边缘的像素距离（建议与主按钮 xoffset 一致，保持对齐）
            yoffset -50  # 【可修改】距离屏幕下边缘的像素距离（建议比主按钮 yoffset 更小，避免重叠）
            ## ========== 列表位置修改结束 ==========

        ## 2. 展开后的语言选项列表（仅当 show_language_menu 为 True 时显示，跟随主按钮）
        if show_language_menu:
            vbox:
                ## 绑定列表样式（列表选项间距在下方 style 中修改）
                style "language_list_vbox"
                ## ========== 【列表位置  预设2 右下角方案】==========
                ## 列表定位：与主按钮左对齐，在主按钮上方显示，可按需修改以下 2 个参数
                xanchor 1.0  # 列表锚点：左边缘（固定为 0.0，无需修改，保持与主按钮对齐）
                yanchor 1.0  # 列表锚点：下边缘（固定为 1.0，无需修改）
                xalign 1.0   # 锚点对齐容器左边缘（固定为 0.0，无需修改）
                yalign 1.0   # 锚点对齐容器下边缘（固定为 1.0，无需修改）
                xoffset -58   # 【可修改】距离屏幕左边缘的像素距离（建议与主按钮 xoffset 一致，保持对齐）
                yoffset -100  # 【可修改】距离屏幕下边缘的像素距离（建议比主按钮 yoffset 更小，避免重叠）
                ## ========== 列表位置修改结束 ==========

                ## 英文选项：点击切换为英文，同时收起列表
                textbutton _("🇺🇸English"):
                    style "language_item_button"
                    action [Language("english"), ToggleScreenVariable("show_language_menu")]
                ## 中文选项：点击切换为默认中文，同时收起列表
                textbutton _("🇨🇳Chinese"):
                    style "language_item_button"
                    action [Language(None), ToggleScreenVariable("show_language_menu")]
                ## 韩语选项：点击切换为韩语，同时收起列表
                textbutton _("🇰🇷Korean"):
                    style "language_item_button"
                    action [Language("korean"), ToggleScreenVariable("show_language_menu")]
# ========== 语言选择组件结束 ==========

# ========== 【样式定义区：核心修改按钮/列表外观】==========
## 主语言按钮样式（控制主按钮的宽度、高度、外观）
style language_main_button:
    ## 继承导航按钮的默认外观（保持与菜单其他按钮风格一致）
    properties gui.button_properties("navigation_button")
    xsize 220  # 【可修改】主按钮的宽度（数值越大，按钮越宽）
    ysize 40   # 【可修改】主按钮的高度（数值越大，按钮越高）
    ## 移除默认的对齐属性，避免干扰手动定位（不可修改）
    xalign None
    yalign None
    

## 语言列表选项按钮样式（控制列表内每个选项的宽度、高度、外观）
style language_item_button:
    ## 继承导航按钮的默认外观（保持与主按钮、菜单其他按钮风格一致）
    properties gui.button_properties("navigation_button")
    xsize 220  # 【可修改】列表选项按钮的宽度（建议与主按钮 xsize 一致，保持美观）
    ysize 40   # 【可修改】列表选项按钮的高度（建议与主按钮 ysize 一致，保持美观）
    ## 移除默认的对齐属性，避免干扰手动定位（不可修改）
    xalign None
    yalign None


## 语言列表布局样式（控制列表内选项的间距）
style language_list_vbox:
    spacing 10  # 【可修改】列表内每个选项之间的垂直间距（数值越大，间距越宽）
    ## 无额外布局属性，避免干扰定位（不可修改）

##变色----------------------
style language_main_button_text is navigation_button_text:
    idle_color "#ffffff"
    hover_color "#c1e0ff"

style language_item_button_text is navigation_button_text:
    idle_color "#ffffff"
    hover_color "#c1e0ff"

##手机版--------------------
style language_main_button_text:
    variant "small"
    size 30
style language_item_button_text:
    variant "small"     
    size 30
    
# ========== 样式定义区结束 ==========
















    










































# ==========================================================

style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.webp"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## 游戏菜单界面 ######################################################################
##
## 此界面列出了游戏菜单的基本共同结构。可使用界面标题调用，并显示背景、标题和导
## 航菜单。
##
## scroll 参数可以是 None，也可以是 viewport 或 vpgrid。当此界面与一个或多个子界
## 面同时使用时，这些子界面将被嵌入（放置）在其中。

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## 导航部分的预留空间。
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("返回"):
        id "menu_return"
        style "return_button"

        action If(renpy.get_screen("voice_settings"), ShowMenu("preferences"), If(cw_settings_from_chapters and renpy.get_screen("preferences"), [SetVariable("cw_settings_from_chapters", False), ShowMenu("chapter_select_screen")], Return()))

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.webp"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## 关于界面 ########################################################################
##
## 此界面提供有关游戏和 Ren'Py 的制作人员和版权信息。
##
## 此界面没有什么特别之处，因此它也可以作为一个例子来说明如何制作一个自定义界
## 面。

screen about():

    tag menu

    ## 此 use 语句将 game_menu 界面包含到了这个界面内。子级 vbox 将包含在
    ## game_menu 界面的 viewport 内。
    use game_menu(_("关于"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("版本 [config.version!t]\n")

            ## gui.about 通常在 options.rpy 中设置。
            if gui.about:
                text "[gui.about!t]\n"

            text _("引擎：{a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## 读取和保存界面 #####################################################################
##
## 这些界面负责让用户保存游戏并能够再次读取。由于它们几乎完全一样，因此这两个界
## 面都是以第三个界面 file_slots 来实现的。
##
## https://www.renpy.cn/doc/screen_special.html#save https://www.renpy.cn/doc/
## screen_special.html#load

screen save():

    tag menu

    use file_slots(_("保存"))


screen load():

    tag menu

    use file_slots(_("读取游戏"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("第 {} 页"), auto=_("自动存档"), quick=_("快速存档"))

    use game_menu(title):

        fixed:

            ## 此代码确保输入控件在任意按钮执行前可以获取 enter 事件。
            order_reverse True

            ## 页面名称，可以通过单击按钮进行编辑。
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## 存档位网格。
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%Y-%m-%d %H:%M"), empty=_("空存档位")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## 用于访问其他页面的按钮。
            hbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                spacing gui.page_spacing

                textbutton _("<") action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")

                ## range(1, 10) 给出 1 到 9 之间的数字。
                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)

                textbutton _(">") action FilePageNext()


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5

style page_label_text:
    text_align 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.button_text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.button_text_properties("slot_button")


## 设置界面 ########################################################################
##
## 设置界面允许用户配置游戏，使其更适合自己。
##
## https://www.renpy.cn/doc/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu("", scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("显示")
                        textbutton _("窗口") action Preference("display", "window")
                        textbutton _("全屏") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "radio"
                    label _("文本语言")
                    textbutton "中文" id "pref_text_language_zh" action Language(None)
                    textbutton "English" id "pref_text_language_en" action Language("english")
                    textbutton "Korean" id "pref_text_language_ko" action Language("korean")

                vbox:
                    style_prefix "radio"
                    label _("配音语言")
                    textbutton "中文" id "pref_voice_language_zh" selected persistent.cw_voice_language == "zh" action Function(cw_set_voice_language, "zh")
                    textbutton "English" id "pref_voice_language_en" selected persistent.cw_voice_language == "en" action Function(cw_set_voice_language, "en")

                vbox:
                    style_prefix "check"
                    label _("快进")
                    textbutton _("未读文本") action Preference("skip", "toggle")
                    textbutton _("选项后继续") action Preference("after choices", "toggle")
                    textbutton _("忽略转场") action InvertSelected(Preference("transitions", "toggle"))

                ## 可在此处添加 radio_pref 或 check_pref 类型的额外 vbox，以添加
                ## 额外的创建者定义的偏好设置。

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("文字速度")

                    bar value Preference("text speed")

                    label _("自动前进时间")

                    bar value Preference("auto-forward time")

                    vbox:
                        spacing 8
                        hbox:
                            spacing 12
                            textbutton _("说话配音"):
                                xsize (320 if renpy.variant("small") else 300)
                                text_size (34 if renpy.variant("small") else 29)
                                style "chapter_voice_control"
                                action [ToggleField(persistent, "cw_ai_voice"), Function(cw_stop_voice)]
                            imagebutton:
                                id "pref_ai_voice"
                                yalign .5
                                idle ("gui/voice_switch_on.webp" if persistent.cw_ai_voice else "gui/voice_switch_off.webp")
                                hover ("gui/voice_switch_on_hover.webp" if persistent.cw_ai_voice else "gui/voice_switch_off_hover.webp")
                                action [ToggleField(persistent, "cw_ai_voice"), Function(cw_stop_voice)]
                            textbutton _("试听") id "pref_ai_voice_preview" style "chapter_voice_control" action Function(cw_preview_voice)
                        hbox:
                            spacing 12
                            textbutton _("旁白配音"):
                                xsize (320 if renpy.variant("small") else 300)
                                text_size (34 if renpy.variant("small") else 29)
                                style "chapter_voice_control"
                                action [ToggleField(persistent, "cw_narration_voice"), Function(cw_stop_voice)]
                            imagebutton:
                                id "pref_narration_voice"
                                yalign .5
                                idle ("gui/voice_switch_on.webp" if persistent.cw_narration_voice else "gui/voice_switch_off.webp")
                                hover ("gui/voice_switch_on_hover.webp" if persistent.cw_narration_voice else "gui/voice_switch_off_hover.webp")
                                action [ToggleField(persistent, "cw_narration_voice"), Function(cw_stop_voice)]
                            textbutton _("试听") id "pref_narration_voice_preview" style "chapter_voice_control" action Function(cw_preview_voice, True)
                        hbox:
                            spacing 12
                            textbutton _("双语模式"):
                                xsize (320 if renpy.variant("small") else 300)
                                text_size (34 if renpy.variant("small") else 29)
                                style "chapter_voice_control"
                                action ToggleField(persistent, "cw_bilingual")
                            imagebutton:
                                id "pref_bilingual"
                                yalign .5
                                idle ("gui/voice_switch_on.webp" if persistent.cw_bilingual else "gui/voice_switch_off.webp")
                                hover ("gui/voice_switch_on_hover.webp" if persistent.cw_bilingual else "gui/voice_switch_off_hover.webp")
                                action ToggleField(persistent, "cw_bilingual")

                        textbutton (renpy.translate_string("配音倍速：%gx") % persistent.cw_voice_speed):
                            id "pref_voice_speed"
                            style "chapter_voice_control"
                            action Function(cw_cycle_voice_speed)

                vbox:

                    if config.has_music:
                        label _("音乐音量")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("音效音量")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("测试") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("语音音量")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("测试") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("全部静音"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"

    text _("逐冬") id "preferences_game_title":
        xpos 66
        ypos 65
        font ("font/NanumMyeongjo.ttf" if _preferences.language == "korean" else gui.interface_text_font)
        size (52 if _preferences.language == "korean" else 70)
        color "#ffffff"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style radio_label:
    top_margin 0

style check_label:
    top_margin 0

style slider_label:
    top_margin 6

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    top_padding 3
    bottom_padding 3
    foreground "gui/button/radio_[prefix_]foreground.webp"

style radio_button_text:
    properties gui.button_text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    top_padding 3
    bottom_padding 3
    foreground "gui/button/check_[prefix_]foreground.webp"

style check_button_text:
    properties gui.button_text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.button_text_properties("slider_button")

style slider_vbox:
    xsize 675


## 历史界面 ########################################################################
##
## 这是一个向用户显示对话历史的界面。虽然此界面没有什么特别之处，但它必须访问储
## 存在 _history_list 中的对话历史记录。
##
## https://www.renpy.cn/doc/history.html

screen history():

    tag menu

    ## 避免预缓存此界面，因为它可能非常大。
    predict False

    use game_menu(_("历史"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## 此代码可确保如果 history_height 为 None 时仍可正常显示条目。
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## 从 Character 对象中获取叙述角色的文字颜色，如果设置了
                        ## 的话。
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("尚无对话历史记录。")


## 此代码决定了允许在历史记录界面上显示哪些标签。

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    text_align gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    text_align gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## 帮助界面 ########################################################################
##
## 提供有关键盘和鼠标映射信息的界面。它使用其它界面（keyboard_help、mouse_help
## 和 gamepad_help）来显示实际的帮助内容。

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("帮助"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("键盘") action SetScreenVariable("device", "keyboard")
                textbutton _("鼠标") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("手柄") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("回车")
        text _("推进对话并激活界面。")

    hbox:
        label _("空格")
        text _("在没有选择的情况下推进对话。")

    hbox:
        label _("方向键")
        text _("导航界面。")

    hbox:
        label _("Esc")
        text _("访问游戏菜单。")

    hbox:
        label _("Ctrl")
        text _("按住时快进对话。")

    hbox:
        label _("Tab")
        text _("切换对话快进。")

    hbox:
        label _("Page Up")
        text _("回退至先前的对话。")

    hbox:
        label _("Page Down")
        text _("向前至后来的对话。")

    hbox:
        label "H"
        text _("隐藏用户界面。")

    hbox:
        label "S"
        text _("截图。")

    hbox:
        label "V"
        text _("切换辅助{a=https://www.renpy.cn/doc/self_voicing.html}机器朗读{/a}。")

    hbox:
        label "Shift+A"
        text _("打开无障碍菜单。")


screen mouse_help():

    hbox:
        label _("左键点击")
        text _("推进对话并激活界面。")

    hbox:
        label _("中键点击")
        text _("隐藏用户界面。")

    hbox:
        label _("右键点击")
        text _("访问游戏菜单。")

    hbox:
        label _("鼠标滚轮上\n点击回退操作区")
        text _("回退至先前的对话。")

    hbox:
        label _("鼠标滚轮下")
        text _("向前至后来的对话。")


screen gamepad_help():

    hbox:
        label _("右扳机键\nA/底键")
        text _("推进对话并激活界面。")

    hbox:
        label _("左扳机键\n左肩键")
        text _("回退至先前的对话。")

    hbox:
        label _("右肩键")
        text _("向前至后来的对话。")


    hbox:
        label _("十字键，摇杆")
        text _("导航界面。")

    hbox:
        label _("开始，向导")
        text _("访问游戏菜单。")

    hbox:
        label _("Y/顶键")
        text _("隐藏用户界面。")

    textbutton _("校准") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.button_text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    text_align 1.0



################################################################################
## 其他界面
################################################################################


## 确认界面 ########################################################################
##
## 当 Ren'Py 需要询问用户有关确定或取消的问题时，会调用确认界面。
##
## https://www.renpy.cn/doc/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## 显示此界面时，确保其他界面无法输入。
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.webp"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("确定") action yes_action
                textbutton _("取消") action no_action

    ## 右键点击退出并答复 no（取消）。
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.webp", "gui/frame.webp"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    text_align 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.button_text_properties("confirm_button")


## 快进指示界面 ######################################################################
##
## skip_indicator 界面用于指示快进正在进行中。
##
## https://www.renpy.cn/doc/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("正在快进")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## 此变换用于一个接一个地闪烁箭头。
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.webp", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## 我们必须使用包含“▸”（黑色右旋小三角）字形的字体。
    font "DejaVuSans.ttf"


## 通知界面 ########################################################################
##
## 通知界面用于向用户显示消息。（例如，当游戏快速保存或进行截屏时。）
##
## https://www.renpy.cn/doc/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.webp", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL 模式界面 ####################################################################
##
## 此界面用于 NVL 模式的对话和菜单。
##
## https://www.renpy.cn/doc/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## 在 vpgrid 或 vbox 中显示对话框。
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## 此语句控制一次可以显示的 NVL 模式条目的最大数量。
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.webp"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    text_align gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    text_align gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    text_align gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.button_text_properties("nvl_button")



################################################################################
## 移动设备界面
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## 由于可能没有鼠标，我们将快捷菜单替换为一个使用更少、更大按钮的版本，这样更容
## 易触摸。
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("回退") action Rollback()
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("自动") action Preference("auto-forward", "toggle")
            textbutton (renpy.translate_string("配音倍速 %gx") % persistent.cw_voice_speed):
                id "voice_speed_touch"
                text_size (30 if renpy.variant("small") else 28)
                action Function(cw_cycle_voice_speed)
            textbutton _("菜单") action ShowMenu()

###以下是无视了手机版的一些约束
# style window:
#     variant "small"
#     background "gui/phone/textbox.webp"

# style radio_button:
#     variant "small"
#     foreground "gui/phone/button/radio_[prefix_]foreground.webp"

# style check_button:
#     variant "small"
#     foreground "gui/phone/button/check_[prefix_]foreground.webp"

# style nvl_window:
#     variant "small"
#     background "gui/phone/nvl.webp"

# style main_menu_frame:
#     variant "small"
#     background "gui/phone/overlay/main_menu.webp"

# style game_menu_outer_frame:
#     variant "small"
#     background "gui/phone/overlay/game_menu.webp"

# style game_menu_navigation_frame:
#     variant "small"
#     xsize 510

# style game_menu_content_frame:
#     variant "small"
#     top_margin 0

# style pref_vbox:
#     variant "small"
#     xsize 600

# style bar:
#     variant "small"
#     ysize gui.bar_size
#     left_bar Frame("gui/phone/bar/left.webp", gui.bar_borders, tile=gui.bar_tile)
#     right_bar Frame("gui/phone/bar/right.webp", gui.bar_borders, tile=gui.bar_tile)

# style vbar:
#     variant "small"
#     xsize gui.bar_size
#     top_bar Frame("gui/phone/bar/top.webp", gui.vbar_borders, tile=gui.bar_tile)
#     bottom_bar Frame("gui/phone/bar/bottom.webp", gui.vbar_borders, tile=gui.bar_tile)

# style scrollbar:
#     variant "small"
#     ysize gui.scrollbar_size
#     base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.webp", gui.scrollbar_borders, tile=gui.scrollbar_tile)
#     thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.webp", gui.scrollbar_borders, tile=gui.scrollbar_tile)

# style vscrollbar:
#     variant "small"
#     xsize gui.scrollbar_size
#     base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.webp", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
#     thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.webp", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

# style slider:
#     variant "small"
#     ysize gui.slider_size
#     base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.webp", gui.slider_borders, tile=gui.slider_tile)
#     thumb "gui/phone/slider/horizontal_[prefix_]thumb.webp"

# style vslider:
#     variant "small"
#     xsize gui.slider_size
#     base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.webp", gui.vslider_borders, tile=gui.slider_tile)
#     thumb "gui/phone/slider/vertical_[prefix_]thumb.webp"

# style slider_vbox:
#     variant "small"
#     xsize None

# style slider_slider:
#     variant "small"
#     xsize 900



























################################################################################
## 标题和游戏菜单界面（预设1）
################################################################################

## 导航界面 ########################################################################
##
## 该界面包含在标题菜单和游戏菜单中，并提供导航到其他菜单，以及启动游戏。
screen navigation_preset_1():
    # ===================== 居中主菜单按钮 =====================
    vbox:
        xpos 498        # 左边距离 418 像素
        ypos 503        # 垂直方向 442 像素（原为442，保持不变）
        spacing 8     # 按钮间距 没有轮廓发光时 8最合适
        xfill False     # 关键：不让按钮撑满全屏

        if main_menu:
            # textbutton _("开始游戏") action Start():
            #     xalign 0.5
            #     text_align 0.5
            pass  # 空语句，避免语法错误

        else:
            textbutton _("历史") action ShowMenu("history"):
                xalign 0.5
                text_align 0.5
                # 文字锚点改为中心（不改变位置）
                xanchor 0.5
                yanchor 0.5

            textbutton _("保存") action ShowMenu("save"):
                xalign 0.5
                text_align 0.5
                # 文字锚点改为中心（不改变位置）
                xanchor 0.5
                yanchor 0.5

        textbutton _("章节选择") action ShowMenu("chapter_select_screen"):
            text_size 40
            style "mainmenu_button"
            at mainmenu_button_zoom_atl
            # 文字锚点改为中心（不改变位置）
            xanchor 0.5
            yanchor 0.5

        textbutton _("读取游戏") action ShowMenu("load"):
            text_size 31
            style "mainmenu_button"
            at mainmenu_button_zoom_atl
            # 文字锚点改为中心（不改变位置）
            xanchor 0.5
            yanchor 0.5

        textbutton _("设置") action Function(cw_open_settings):
            text_size 31
            style "mainmenu_button"
            at mainmenu_button_zoom_atl
            # 文字锚点改为中心（不改变位置）
            xanchor 0.5
            yanchor 0.5

        textbutton _("画廊") action ShowMenu("gallery_screen"):
            text_size 31
            style "mainmenu_button"
            at mainmenu_button_zoom_atl
            # 文字锚点改为中心（不改变位置）
            xanchor 0.5
            yanchor 0.5

        if _in_replay:
            textbutton _("结束回放") action EndReplay(confirm=True):
                xalign 0.5
                text_align 0.5
                # 文字锚点改为中心（不改变位置）
                xanchor 0.5
                yanchor 0.5

        elif not main_menu:
            textbutton _("标题界面") action MainMenu():
                xalign 0.5
                text_align 0.5
                # 文字锚点改为中心（不改变位置）
                xanchor 0.5
                yanchor 0.5

        textbutton _("关于") action ShowMenu("about"):
            text_size 31
            style "mainmenu_button"
            at mainmenu_button_zoom_atl
            # 文字锚点改为中心（不改变位置）
            xanchor 0.5
            yanchor 0.5

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("帮助") action ShowMenu("help"):
                text_size 31
                style "mainmenu_button"
                at mainmenu_button_zoom_atl
                # 文字锚点改为中心（不改变位置）
                xanchor 0.5
                yanchor 0.5

        if renpy.variant("pc"):
            textbutton _("退出") action Quit(confirm=not main_menu):
                id "main_menu_quit"
                text_color "#ff5c68"
                text_hover_color "#ff9ba3"
                text_size 31
                style "mainmenu_button"
                at mainmenu_button_zoom_atl
                # 文字锚点改为中心（不改变位置）
                xanchor 0.5
                yanchor 0.5

    # ========== 作者按钮位置 ==========
    textbutton _("Author: Lynske"):

        # at chasew_zoom_atl

        ## 绑定样式（我们可以复用语言按钮的样式，保持统一）
        style "author_button"
        
        ## 点击动作：打开外部浏览器链接
        action OpenURL("https://x.com/rumuru2powod")

        text_size 26

        ## ========== 【作者按钮位置修改区】 ==========
        xanchor 0.0  # 按钮锚点：左边缘（固定为 0.0，无需修改）
        yanchor 1.0  # 按钮锚点：下边缘（固定为 1.0，无需修改）
        xalign 0.0   # 锚点对齐容器左边缘（固定为 0.0，无需修改）
        yalign 1.0   # 锚点对齐容器下边缘（固定为 1.0，无需修改）
        xoffset 58   # 【可修改】距离屏幕左边缘的像素距离（数值越大，越靠右）
        yoffset -50  # 【可修改】距离屏幕下边缘的像素距离（负数绝对值越大，越靠上）
        ## ========== 位置修改结束 ==========
    # ========== 作者按钮位置 结束 ==========        

    # ========== Chasing Winter 整体大标题按钮 ==========
    button:
        action Start()
        style "chasew_button"

        # 统一改为【中心锚点】——缩放从正中心进行，不飘
        xanchor 0.5  # 锚点：中心（原来是 0.0）
        yanchor 0.5  # 锚点：中心（原来是 0.0）
        xalign 0.0   # 保持不变
        yalign 0.0   # 保持不变

        # 整体位置控制（锚点改为中心后，重新计算的坐标）
        xpos 530  # 原来是 230  → 中心锚点补偿后
        ypos 315  # 原来是 205  → 中心锚点补偿后

        at chasew_zoom_atl
 
        fixed:
            xsize 600           # 设定一个足够大的点击区域宽度
            ysize 220           # 设定一个足够大的点击区域高度
            text _("Chasing"):
                # action Start()
                xpos 0
                ypos 0
                # text_size 100
                style "chasew_button_text"
            ## 中文选项：点击切换为默认中文，同时收起列表
            text _("Winter"):
                # action Start()
                xpos 200
                ypos 145        # 【错位】向下挪动
                # text_size 100
                style "chasew_button_text"
    # ========== 大标题按钮 结束 ==========
# ==========================================================
    












# ==========================================================
# ========== 【样式定义区：核心修改按钮/列表外观】==========
# ==========================================================

# ========== 【主菜单按钮 统一样式】 ==========
style mainmenu_button:
    properties gui.button_properties("navigation_button")
    # xalign 0.5
    text_align 0.5    # 文字中轴线对齐

style mainmenu_button_text:
    properties gui.button_text_properties("navigation_button")
    idle_color "#ffffff"   # 按钮平时的颜色
    hover_color '#ffffff'  # 鼠标放上去时的颜色

define gui.mainmenu_button_text_size = 40


# ========== 【主作者按钮样式 （控制主按钮的宽度、高度、外观）】 ==========
style author_button:
    # 继承默认的按钮文字属性，确保字体一致
    properties gui.button_text_properties("navigation_button")  
    idle_color "#ffffff"       # 平时纯白
    hover_color "#c1e0ff"      # 悬停淡蓝
    selected_color "#ffffff"
    kerning 1.5                # 字间距
    # 如果你想让字体和主界面完全一样，可以显式指定字体：
    # font gui.interface_text_font

# ========== 【Chasing Winter 大标题 专属样式与 ATL】 ==========

# --- 1. 基础文字样式 (控制大小、颜色) ---
# 注意：它指向你指定的样式，所以文字颜色会跟按钮一样（白转淡蓝）
# --- 按钮容器样式 (透明，仅负责感应鼠标) ---
style chasew_button:
    background None  # 必须为 None，否则会有背景框
    padding (0, 0)
    # 这里不需要写坐标偏移，坐标写在 screen 的 button 语句里更好调

# --- 按钮文字样式 (负责颜色切换) ---
style chasew_button_text:
    size 100         # 统一在这里设置大小，不再报错（我懂了，这只会对text _("Winter")起效果
    idle_color "#ffffff"
    # hover_color "#c1e0ff"
    hover_color "#ffffff"
    # selected_color "#ffffff"
    kerning 1.5

    # 【背后圆柔光核心定义】
    # 逻辑：(粗细, 颜色, 偏移x, 偏移y)
    # 我们使用极低的不透明度（如 10, 20, 30, 40）和超大的粗细（如 12, 16, 20）
    # 来模拟雾化散开的效果。
    outlines [
        # ( 粗细, "颜色+透明度", 左右偏移, 上下偏移 )
        (1, "#ffffff40", 0, 0), 
        (2, "#ffffff26", 0, 0), 
        (4, "#ffffff1A", 0, 0),   
        (12, "#ffffff0A", 0, 0),   
        (18, "#ffffff08", 0, 0),   
        (25, "#ffffff05", 0, 0), 
        (30, "#ffffff02", 0, 0)    
    ]
    # 不透明度
    # 第 1 列	 第 2 列      第 3 列 	  第 4 列 	  第 5 列 
    # 0% → 00	20% → 33	40% → 66	60% → 99	80% → CC
    # 1% → 03	21% → 36	41% → 69	61% → 9C	81% → CE
    # 2% → 05	22% → 38	42% → 6B	62% → 9E	82% → D1
    # 3% → 08	23% → 3B	43% → 6E	63% → A1	83% → D3A
    # 4% → 0A	24% → 3D	44% → 70	64% → A3	84% → D6

    # 5% → 0D	25% → 40	45% → 73	65% → A6	85% → D9
    # 6% → 0F	26% → 42	46% → 75	66% → A8	86% → DB
    # 7% → 12	27% → 45	47% → 78	67% → AB	87% → DE
    # 8% → 14	28% → 47	48% → 7A	68% → AD	88% → E0
    # 9% → 17	29% → 4A	49% → 7D	69% → B0	89% → E3

    # 10% → 1A	30% → 4D	50% → 80	70% → B3	90% → E6
    # 11% → 1C	31% → 4F	51% → 82	71% → B5	91% → E8
    # 12% → 1F	32% → 52	52% → 85	72% → B8	92% → EB
    # 13% → 21	33% → 54	53% → 87	73% → BA	93% → ED
    # 14% → 24	34% → 57	54% → 8A	74% → BD	94% → F0

    # 15% → 26	35% → 59	55% → 8C	75% → BF	95% → F2
    # 16% → 29	36% → 5C	56% → 8F	76% → C2	96% → F5
    # 17% → 2B	37% → 5E	57% → 91	77% → C4	97% → F7
    # 18% → 2E	38% → 61	58% → 94	78% → C7	98% → FA
    # 19% → 30	39% → 63	59% → 96	79% → C9	99% → FC

    #                                               100% → FF

# ========== 样式定义区结束 ==========


#动画
# --- 标题缩放动画 ---
transform chasew_zoom_atl:
    # 初始状态
    subpixel True
    around (0.5, 0.5)
    ease 0.3 zoom 1.0       # 0.3秒回到原大小
    # 悬停状态
    on hover:
        ease 0.3 zoom 1.05  # 0.3秒放大到 1.05 倍（数值可微调，1.1 比较明显）
    # 离开状态
    on idle:
        ease 0.3 zoom 1.0   # 0.3秒缩回原样
# --- 标题缩放动画 ---
transform mainmenu_button_zoom_atl:
    # 初始状态
    subpixel True
    
    around (0.5, 0.5)
    ease 0.3 zoom 1.0       # 0.3秒回到原大小
    # 悬停状态
    on hover:
        ease 0.3 zoom 1.2  # 0.3秒放大到 1.05 倍（数值可微调，1.1 比较明显）
    # 离开状态
    on idle:
        ease 0.3 zoom 1.0   # 0.3秒缩回原样
