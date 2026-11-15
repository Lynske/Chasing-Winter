### 自定义画廊————————————————————————————————————————————————————————————————————————
## 步驟1，定义图片 ###################
image cg_ed = "images/gallery/cg_ed.webp"
image cg_sky = "images/gallery/cg_sky.webp"
image cg_mall = "images/gallery/cg_mall.webp"
image cg4_breakdown = "images/gallery/cg4_breakdown.webp"
image cg_savelives:
    "images/gallery/cg_savelives.webp"
    xsize 1980
    ysize 1080

# image cg_ed_thumb = "images/gallery/cg_ed_thumb.webp"
# image cg_sky_thumb = "images/gallery/cg_sky_thumb.webp"
# image cg_mall_thumb = "images/gallery/cg_mall_thumb.webp"
# image cg4_breakdown_thumb = "images/gallery/cg4_breakdown_thumb.webp"
# image cg_savelives_thumb = "images/gallery/cg_savelives_thumb.webp"

image cg_ed_thumb:
    "images/gallery/cg_ed.webp"
    xsize 624
    ysize 341
image cg_sky_thumb:
    "images/gallery/cg_sky.webp"
    xsize 624
    ysize 341
image cg_mall_thumb: 
    "images/gallery/cg_mall.webp"
    xsize 624
    ysize 341
image cg4_breakdown_thumb: 
    "images/gallery/cg4_breakdown.webp"
    xsize 624
    ysize 341
image cg_savelives_thumb: 
    "images/gallery/cg_savelives.webp"
    xsize 624
    ysize 341

image locked:
    "images/gallery/locked.webp"
    xsize 624
    ysize 341

#此处就当看不见
# image ChapterBox_1 = "images/ChapterBox/ChapterBox_1.webp"  # 第一章盒子图
# image ChapterBox_1_thumb = "images/ChapterBox/ChapterBox_1_thumb.webp"  # 第一章盒子图

# 步骤2，创建Gallery对象。###################
init python:

    g = Gallery()               #创建Gallery对象
    g.locked_button = "locked"  #设置 锁定状态 下显示的按钮图片 
    g.transition = dissolve     #用于图象切换使用的转场（transition）。

    #告诉画廊都有哪些cg
    # CG ed
    g.button("cg_ed")                       #创建一个按钮，这个按钮就是对应的cg
    g.condition("persistent.unlock_cg_ed")  #设置解锁条件，只有当persistent.unlock_cg_01为True时，这张cg才会被解锁。
    #persistent 是 Ren'Py 的持久化变量，值会保存在玩家存档中，游戏重启后仍保留
    g.unlock_image("cg_ed")                 #unlock_image告诉Gallery，这个按钮对应的是什么cg
                                            
    # CG sky
    g.button("cg_sky")
    g.condition("persistent.unlock_cg_sky")
    g.unlock_image("cg_sky")

    # CG mall
    g.button("cg_mall")
    g.condition("persistent.unlock_cg_mall")
    g.unlock_image("cg_mall")

    # 新增第四个CG：cg4_breakdown
    g.button("cg4_breakdown")
    g.condition("persistent.unlock_cg4_breakdown")  # 解锁条件变量
    g.unlock_image("cg4_breakdown")                 # 对应解锁的原图

    # 新增CG：cg_savelives
    g.button("cg_savelives")
    g.condition("persistent.unlock_cg_savelives")  # 解锁条件变量
    g.unlock_image("cg_savelives")                 # 对应解锁的原图

    #此处就当看不见
    # # CG ChapterBox_1
    # g.button("ChapterBox_1")
    # g.condition("persistent.unlock_ChapterBox_1")
    # g.unlock_image("ChapterBox_1")

## 步骤3，画廊界面（改造为about界面同款形式） ###################
screen gallery_screen():
    tag menu    # 保持menu标签，替换其他菜单界面

    ## 核心：复用game_menu框架，和about界面结构完全一致
    ## 参数说明：
    ## 1. _("画廊")：界面标题，和about的「关于」对应
    ## 2. scroll="viewport"：添加滚动布局（和about一致，内容多了可滚动）
    use game_menu(_("画廊"), scroll="viewport"):

        ## 添加样式前缀，方便单独定制画廊界面的样式（和about的style_prefix "about"对应）
        style_prefix "gallery"


        ## 保留原有的画廊按钮布局，嵌入到game_menu中
        vbox:
            xalign 0.5  # 居中
            yalign 0.5
            spacing 50  # 每幅cg间隔50个像素

            hbox:
                box_wrap True  # 超出宽度自动换行
                spacing 30     # 按钮间距
                xmaximum 1300  # 限制hbox最大宽度（可根据你的界面调整）

                box_wrap_spacing 40  # 折行后，行与行之间的垂直间距为40像素，可调整数值
                
                # 顺序调整在这里
                add g.make_button("cg_sky", "cg_sky_thumb")
                add g.make_button("cg_ed", "cg_ed_thumb")
                add g.make_button("cg_mall", "cg_mall_thumb")
                add g.make_button("cg4_breakdown", "cg4_breakdown_thumb")
                add g.make_button("cg_savelives", "cg_savelives_thumb")  # 新增：画廊显示按钮
                # add g.make_button("ChapterBox_1", "ChapterBox_1_thumb") #此处就当看不见
                
        ## 无需手动加「返回」按钮——game_menu框架会自动带统一的返回按钮

## 让画廊界面的按钮/文字样式和about界面统一
style gallery_label_text is about_label_text
style gallery_text is about_text

## 调整CG按钮的垂直间距，避免贴紧标题栏
style gallery_vbox:
    top_margin 20
    bottom_margin 20

# 步骤3，制作画廊界面（单独款，别删！！！别删！！！） ###################
## 画廊界面
# screen gallery_screen():

#     tag menu    #这个界面会替换掉其他菜单界面,避免界面重叠。

#     #add "gui/main_menu.webp"     #画面界面的背景图，默认
    
#     vbox:           #vbox画面垂直布局，如果想横向排列，就改为hbox
#         xalign 0.5  #居中
#         yalign 0.5
#         spacing 50  #每幅cg间隔50个像素

#         hbox:
#             spacing 30
#             add g.make_button("cg_ed", "cg_ed_thumb")
#             add g.make_button("cg_sky", "cg_sky_thumb")
#             # 新增第四个CG的按钮（单独款界面）
#             add g.make_button("cg4_breakdown", "cg4_breakdown_thumb")
#             #make_button是Gallery对象的方法，第一个参数是按钮名(对应之前的g.button)，第二个参数是缩略图。

#         textbutton "返回" action Return() xalign 0.5