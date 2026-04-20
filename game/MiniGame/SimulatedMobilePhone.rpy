### 手机消息大意功能————————————————————————————————————————————————————————————————
## 手机消息3=========================================
# 简化变量：直接定义文本列表，避免字典取值出错
default phone_chat_texts = [
    _("小渔：小虚出来散步吗？"),
    _("小虚：不好意思啊小渔，最近我爸的工程这边缺人手，我得过去帮他忙。"),
    _("小渔：有空吗？"),
    _("小虚：同事那边有点事，不好意思啊。"),
    _("小虚：明晚应该可以！要去哪玩？"),
    _("小渔：我想去吃海底捞"),
    _("小虚：好wwww！！！！"),
    _("小渔：不是说今晚的吗？"),
    _("小虚：真的超级抱歉！我要回老家一趟。")
]
default phone_chat_log = ""  # 累加的聊天记录
default phone_step = 0

# 极简版屏幕：强制让文字显示在黑框内
screen phone_screen():
    # 黑框（固定尺寸+位置，确保可见）
    frame:
        xsize 450       # 固定宽度
        ysize 800       # 固定高度
        xpos 1350       # 绝对坐标：右上角（根据你屏幕分辨率调整，1200是示例）
        ypos 90        # 绝对坐标：顶部往下100像素
        background "#000000CC"  # 不透明黑色背景（确保能看到）

        # 新增：标题“手机消息  小虚”
        text _("手机消息  小虚"):
            pos (20, 20)        # 标题位置：左20px，上20px
            size 28             # 标题字体更大，突出显示
            color "#ffffff"     # 黄色标题，和白色内容区分
            bold True           # 加粗，更醒目

        # 核心：累加的聊天文字（位置下移，避开标题）
        # 核心：强制把文字放在黑框内，用固定位置+换行
        text phone_chat_log:
            pos (20, 80)       # 文字位置：左20px，上60px（避开标题）
            size 24            # 放大字体，更容易看到
            color "#FFFFFF"    # 白色文字
            xmaximum 400       # 换行宽度
            line_spacing 15    # 加大行间距
## =========================================

## 手机消息1=========================================
# 先确保列表定义完整（6个元素，索引0-5，解决索引越界）
default phone1_chat_texts = [
    _("小虚：晚安~\n小渔：晚安！\n小渔：（猫meme）\n小渔：小虚出来玩吗？"),
    _("小渔：黑猫不见了，可以出来帮我找找吗？"),
    _("小渔：（海狮meme）")
]
default phone1_chat_log = ""  # phone1 累加的聊天记录
default phone1_step = 0       # phone1 剧情步数

screen phone1_screen():
    # 黑框（尺寸/位置和phone3一致，可单独调整）
    frame:
        xsize 450       # 固定宽度
        ysize 800       # 固定高度
        xpos 1350       # 右上角绝对坐标
        ypos 90         # 顶部往下90像素
        background "#000000CC"  # 半透明黑框

        # 标题：手机消息  小虚（和phone3保持一致，可改）
        text _("手机消息  小虚"):
            pos (20, 20)        
            size 28             
            color "#ffffff"     
            bold True        

        # phone1 累加的聊天文字
        text phone1_chat_log:
            pos (20, 80)       
            size 24            
            color "#FFFFFF"    
            xmaximum 400       
            line_spacing 15 

## 手机消息2a=========================================
# 聊天文本（替换成你需要的内容）
default phone2a_chat_texts = [
    _("小渔：最讨厌你了！"),
    _("小虚：怎么了？"),
    _("小虚：？？？？"),
    _("小虚：小渔怎么了啊"),
    _("小虚：是黑猫不见了吗？你还好吗？"),
    _("小虚：要不要我现在过去找你"),
    _("小虚：。"),
    _("小虚：小渔虽然我不知道你发生了什么，但我想告诉你，我会一直陪在你身边的，如果你遇到了什么事情可以告诉我，如果你不想说的话，我也可以去找你，静静地呆着就好。"),
    _("小虚：小渔……")
]
default phone2a_chat_log = ""

# 黑框屏幕（无任何错误）
screen phone2a_screen():
    frame:
        xsize 450       
        ysize 800       
        xpos 1350       
        ypos 90         
        background "#000000CC"  

        text _("手机消息  小虚"):
            pos (20, 20)        
            size 28             
            color "#ffffff"     
            bold True  

        text _("2条来自 苏尘 的未读消息\n5条来自 陈间客 的未读消息"):
            pos (20, 80)       
            size 24            
            color "#ff4f4f"    
            xmaximum 400       
            line_spacing 15       

        text phone2a_chat_log:
            pos (20, 180)       
            size 24            
            color "#FFFFFF"    
            xmaximum 400       
            line_spacing 15 

        text _("35条新信息"):
            pos (20, 830)       
            size 24            
            color "#7baeff"    
            xmaximum 400       
            line_spacing 15  

## 手机消息2b=========================================
# 聊天文本（替换成你需要的内容）
default phone2b_chat_texts = [
    _("小渔：最讨厌你了！"),
    _("小虚：怎么了？"),
    _("小虚：？？？？"),
    _("小虚：小渔怎么了啊"),
    _("小虚：是黑猫不见了吗？你还好吗？"),
    _("小虚：要不要我现在过去找你"),
    _("小虚：。"),
    _("小虚：小渔虽然我不知道你发生了什么，但我想告诉你，我会一直陪在你身边的，如果你遇到了什么事情可以告诉我，如果你不想说的话，我也可以去找你，静静地呆着就好。"),
    _("小虚：小渔……")
]
default phone2b_chat_log = ""

# 黑框屏幕（无任何错误）
screen phone2b_screen():
    frame:
        xsize 450       
        ysize 800       
        xpos 1350       
        ypos 90         
        background "#000000CC"  

        text _("手机消息  小虚"):
            pos (20, 20)        
            size 28             
            color "#ffffff"     
            bold True  

        text _("2个未接电话"):
            pos (20, 80)       
            size 24            
            color "#ff4f4f"    
            xmaximum 400       
            line_spacing 15       

        text phone2b_chat_log:
            pos (20, 130)       
            size 24            
            color "#FFFFFF"    
            xmaximum 400       
            line_spacing 15 

        text _("35条新信息"):
            pos (20, 780)       
            size 24            
            color "#7baeff"    
            xmaximum 400       
            line_spacing 15 














# ===================== 全局内存释放逻辑（最终兼容版，无语法错误） =====================
init python:
    import gc  # 垃圾回收模块，强制释放内存

    # 1. 全局资源清理函数（所有Python代码必须放在init python块里）
    def release_all_custom_resources():
        # """
        # 释放所有自定义模块的内存：
        # - 手机消息变量
        # - 崩溃文字变量
        # - 残留的屏幕/变换
        # - 雪花效果
        # - 强制垃圾回收
        # """
        # 重置手机消息所有变量
        store.phone_chat_log = ""
        store.phone_step = 0
        store.phone1_chat_log = ""
        store.phone1_step = 0
        store.phone2a_chat_log = ""
        store.phone2b_chat_log = ""
        
        # 重置崩溃文字变量
        store.displayed = 0
        store.used_images = []
        store.used_image_pos_size = []
        
        # 隐藏所有自定义屏幕（必须在python函数内调用）
        renpy.hide_screen("phone_screen")
        renpy.hide_screen("phone1_screen")
        renpy.hide_screen("phone2a_screen")
        renpy.hide_screen("phone2b_screen")
        renpy.hide_screen("mysc")
        renpy.hide_screen("password_result_screen")
        
        # 隐藏雪花效果
        renpy.hide("snowA")
        renpy.hide("snowB")
        renpy.hide("snowC")
        
        # 隐藏崩溃文字图片（加容错，避免变量未定义报错）
        if hasattr(store, 'text_image_config'):
            for img_name in store.text_image_config.keys():
                renpy.hide(img_name)
        
        # 强制垃圾回收（释放未引用的内存）
        gc.collect()
        # print("✅ 自定义资源已全部释放，内存已清理")

    # 2. 轻量版：仅清理手机消息资源
    def clean_phone_resources():
        # 只清理手机相关，不影响其他功能
        store.phone_chat_log = ""
        store.phone1_chat_log = ""
        store.phone2a_chat_log = ""
        store.phone2b_chat_log = ""
        renpy.hide_screen("phone_screen")
        renpy.hide_screen("phone1_screen")
        renpy.hide_screen("phone2a_screen")
        renpy.hide_screen("phone2b_screen")
        gc.collect()
        # print("✅ 手机消息资源已释放")

# 3. 剧情调用的label（label里调用Python函数必须用$）
label clean_custom_resources:
    $ release_all_custom_resources()
    return

label clean_phone_only:
    $ clean_phone_resources()
    return