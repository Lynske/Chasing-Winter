
define a = Character(_("Lynske")  ,who_outlines=[ (6, "#000000", 0, 0) ], )
# image FullScreen_NewtonSRing = "dlc/images/FullScreen_NewtonSRing.webp"

label dlc1_start:

    $ chapter_style = "dlc1_textbox"

    scene black with dissolve
    centered " {size=45}回到2022{/size} \n {size=30}Reverse 2022{/size} \n -- part 1 -- "
    $ persistent.unlock_dlc1 = True  # 章节选择界面：进入本章即解锁


    scene black
    show rooftop_video with dissolve


label dlc1_test:
    stop music fadeout 1.0
    scene FullScreen_NewtonSRing with dissolve
    a "你好啊，但是这里还不存在"
    a "你可以等待制作"
    a "接下来是测试"

    label password_verify:
        # ## 1. 显示内置输入框，获取玩家输入
        # ## 参数说明：
        # ## prompt - 输入框提示文字
        # ## default - 输入框默认内容（留空即可）
        # ## hide - 是否隐藏输入内容（True=密码框，显示*；False=明文输入）
        # $ user_input = renpy.input(prompt="请输入密码：", default="", hide=True)
        
        # ## 2. 定义正确密码（可自行修改，比如 "123456"、"renpy" 等）
        # define correct_password = ["123456", "林十七", "Lynske"]
        
        # ## 3. 密码验证逻辑
        # if user_input == correct_password:
        #     # 密码正确：提示玩家，跳转目标标签
        #     "密码正确！正在为你跳转剧情..."
        #     jump test_select  # 跳转到密码正确后的剧情标签
        # else:
        #     # 密码错误：提示玩家，重新回到输入环节（循环 label password_verify）
        #     "密码错误！请重新输入。"
        #     jump password_verify  # 重新进入输入流程
        # call screen mysc


    label test_select:
        scene FullScreen_NewtonSRing with dissolve
        menu:
            "跳过测试":
                jump dlc1_continue
            "电影效果测试":
                call test_black from _call_test_black
                call test_select from _call_test_select
            "文本延申测试：逐句 逐行":
                call test_extend from _call_test_extend
                call test_select from _call_test_select_1
            "立绘同框测试：同框 入场 离场 抖动 暗淡":
                call test_together from _call_test_together
                call test_select from _call_test_select_2
            "ui测试：名称文本轮廓":
                call name_text_outline from _call_name_text_outline
                call test_select from _call_test_select_3
            "画面效果测试：多种（震动 下雪 随机文字）":
                call test_effect from _call_test_effect
                call test_select from _call_test_select_4
            "转场效果测试 多种（睁眼闭眼 动态波浪）":
                call test_transition from _call_test_transition
                call test_select from _call_test_select_5
            "迷你游戏":
                call test_minigame from _call_test_minigame
                call test_select from _call_test_select_6
                

    label test_black:   #电影效果测试
        # 开启居中无框模式
        #$ center_text_mode()
        # 5句逐行显示，点一下出下一行、上一行保留

        #全黑文本居中 隐藏文本框
        scene black
        "电影黑幕效果 逐字 测试"
        centered "这是全黑背景，文本居中于屏幕。"
        centered "这是我的第二句话。"

        "电影黑幕效果 中间黑屏 测试"
        centered "在下一句话前，将会出现无文本黑屏。"
        pause
        centered "这是我的第二句话。"
        return

    label test_extend:   #文本延申测试
        scene FullScreen_NewtonSRing with dissolve

        show Xu calm2 at top
        "逐句对话 测试"
        v "第一句"
        extend " 第二句"
        extend " 第三句"

        "逐行对话 测试"
        "第一句"
        extend " \n第二句"
        extend " \n第三句"
        return

    label test_together: #立绘同框测试

        scene FullScreen_NewtonSRing with dissolve

        "角色同框修正 测试"
        show Xu calm2 at left_tc
        with dissolve
        v "你好，我是小虚"
        show lin smile at right_tc
        with dissolve
        shenyuelin "你就是玉晓的新朋友？你好啊，我叫沈悦林。"



        scene FullScreen_NewtonSRing with dissolve

        "角色同框平移入场出场 测试"
        show Xu calm2 at topleft_anim
        $ renpy.pause(0.5, hard=True)  # 强制停留0.5秒，无法跳过
        v "嗯哼。"

        show lin smile at topright_anim
        $ renpy.pause(0.5, hard=True)  # 强制停留0.5秒，无法跳过
        shenyuelin "怎么了。"

        v "没事，发呆。"
        shenyuelin "哦哦~好吧~"
        v "那我走了"

        show Xu calm2 at topleft_leave_anim
        $ renpy.pause(0.5, hard=True)  # 强制停留0.5秒，无法跳过
        hide Xu calm2

        shenyuelin "再见。"
        show lin smile at topright_leave_anim
        $ renpy.pause(0.5, hard=True)  # 强制停留0.5秒，无法跳过
        hide lin smile


        "角色特殊移动 测试"
        show Xu calm2 at topleft_anim
        $ renpy.pause(0.5, hard=True)  # 强制停留0.5秒，无法跳过
        v "你好，我是小虚"

        show Xu calm2:
            left_tc
            linear 0.5 xpos 2000
        $ renpy.pause(0.5, hard=True)  # 强制停留0.5秒，无法跳过
        v "我走到了这里。"            

        show lin smile at right_tc
        with dissolve
        $ shake_func(shenyuelin, "你就是玉晓的新朋友？你好啊，我叫沈悦林。")

        show lin smile:
            right_tc
            linear 0.5 xpos 500
        $ renpy.pause(0.5, hard=True)  # 强制停留0.5秒，无法跳过       
        show lin smile:
            linear 0.5 xpos 3000
        $ renpy.pause(1.0, hard=True)  # 强制停留0.5秒，无法跳过
        $ shake_func(v, "别跟过来啊！！")



        "现在开始腾位置测试"
        show Xu calm2 at top
        v "我是小虚"

        # show Xu calm2 at m_right

        show lin smile at left_tc
        shenyuelin "我进来啦"


        
        "现在开始中间往两边平移测试"
        show Xu calm2 at top
        v "我是小虚"

        show Xu calm2 at m_left

        show lin smile at right_tc
        shenyuelin "我进来啦"


        hide Xu calm2
        hide lin smile


        show lin smile at top
        shenyuelin "我是小林"

        show lin smile at m_right

        show Xu calm2 at left_tc
        v "我进来啦" 





        return      

    label name_text_outline:   #名字文本轮廓
        scene FullScreen_NewtonSRing with dissolve
        
        suchen "喂，林林呢？"
        chenjianke "不知道。"
        suchen "真没用"

        return       

    label test_effect:     #画面效果测试：多种 
        scene FullScreen_NewtonSRing with dissolve
        menu:
            "跳过测试（返回上一步只需要滚动鼠标）":
                jump dlc1_continue
            "屏幕震动 立绘震动 对话框震动":
                call test_shake from _call_test_shake
                call test_effect from _call_test_effect_1
            "下雪效果":
                call test_snow from _call_test_snow
                call test_effect from _call_test_effect_2
            "随机文字":
                call breakdown from _call_test_breakdown
                call test_effect from _call_test_effect_3

        label test_shake:    #画面震动测试
            scene FullScreen_NewtonSRing with dissolve
            "场景震动"
            scene FullScreen_NewtonSRing at Shake((0, 0, 0, 0), 1.0, dist=50)
            "人物震动"
            show Xu at Shake((0.5, 0.0, 0.5, 0.0), 1.0, dist=10)
            pause 1

            "接下来是对话框震动"
            # 通用震动调用：call shake(角色, "内容")
            $ shake_func(v, "我去！！")
            # call shake(v, "我去！！") from _call_shake
            return

        label test_snow:    #下雪
 
            #先显示背景图
            scene FullScreen_NewtonSRing with dissolve ## 全部擦掉，指定新背景图。

            show snowA # 显示雪花A
            "小雪"

            show snowB
            "雪变大了"

            show snowC # 显示雪花C
            "很大"

            # 隐藏原有雪花，演示自定义雪花调用
            hide snowA
            hide snowB
            hide snowC


            return
    
    label test_transition:      #转场效果测试 多种
        scene FullScreen_NewtonSRing with dissolve
        menu:
            "跳过测试（返回上一步只需要滚动鼠标）":
                jump dlc1_continue
            "睁眼闭眼转场效果测试":
                call test_eye from _call_test_eye
                call test_transition from _call_test_transition_1
            "波纹扭曲效果 柏林噪声测试":
                call test_PerlinNoise from _call_test_PerlinNoise
                call test_transition from _call_test_transition_2



        label test_eye:     #睁眼闭眼转场效果测试

            "测试半睁眼素材是否导入"
            show expression "images/TransitionEffect/blink.webp"
            "导入与否？"

            scene black
            "眼睛睁开"
            scene FullScreen_ThinkingBird
            with eye_open
            f "哎？我怎么睡着了？"

            "眼睛闭上"
            scene black
            with eye_shut
            f "好困……"

            "多重转场展示"
            ## 多重转场展示
            scene black
            scene FullScreen_ThinkingBird with blink
            pause
            return

        label test_PerlinNoise:
            scene FullScreen_NewtonSRing with dissolve
            "我们要进入回忆了..."

            # 使用波浪转场切换背景
            scene FullScreen_ThinkingBird
            with wave_transition
            "这里是回忆的世界。"

            "接下来是动态波浪转场"

            #####
            scene FullScreen_ThinkingBird
            "当前是第一张图"
            scene FullScreen_NewtonSRing 
            with wave_transition_video    # 就像使用自带转场一样，它会自动获取旧图和新图
            "你会发现，新图是顺着视频的波浪纹路‘流’出来的。"
            #####

            #####
            scene FullScreen_NewtonSRing 
            "当前是第2张图"
            scene FullScreen_ThinkingBird
            with wave_transition_video
            
            "它可以无限次复用在任何场景上。"
            #####


            

            return

    label test_minigame:
        scene FullScreen_NewtonSRing with dissolve
        menu:
            "跳过测试":
                jump dlc1_continue
            "pop":
                call PopTheLock from _call_PopTheLock
            "四色斗蛐蛐":
                call FourColorBall from _call_FourColorBall

    label PopTheLock:
        "准备好了吗？点击屏幕开始破解！"
        
        # 初始化游戏实例（为了在 screen 里显示分数）
        python:
            minigame_instance = PopTheLock()
        
        # 呼叫游戏屏幕，并等待返回值
        # 这里 _return 会接收到类中 event 方法返回的 "win" 或 "lose"
        call screen pop_game_screen()
        
        $ result = _return

        if result == "win":
            "【系统】破解成功！锁开了。"
            jump after_win
        else:
            "【系统】破解失败... 警报响了！"
            jump after_lose

        label after_win:
            "你成功进入了房间，拿到了重要情报。"
            return

        label after_lose:
            "你不得不落荒而逃。"
            return


label dlc1_continue:
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "别等了"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "还没走啊"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "你到底想干什么"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "没完了是吧"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "我陪你奉陪到底"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "我的银行卡密码是114514"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "…………"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "……"
    a "出去！"



    return