### 【角色】#########################################################################################
#########################################################################################
##【主要角色 有立绘的角色】————————————————————————————————————————————
#小渔————————————————————
define f = Character(_("小渔")      # _("小渔") 的格式是为了方便renpy能检测到游戏角色的名字，并提供翻译的原始代码
    , who_outlines=[ (6, "#000000", 0, 0) ]
    , image = "Yuxiao"                #角色头像
    # , ctc='ctc'
    # , ctc_postion = "nestled"
    )        
# 小虚————————————————————————      
define v = Character(_("小虚")
    , who_color="#4e7dff"                           # 白色字体
    , who_outlines=[ (6, "#000000", 0, 0) ]         # 字体轮廓的颜色 123分别是细到粗
    # , callback=partial(char_pulse, "Xu")            # 抖动的核心角色定义
    # , callback=partial(char_highlight, "Xu")        # 暗淡高亮
    , image = "Xu"   
    ) 
# 沈悦林————————————————————————  
define shenyuelin = Character(_("沈悦林")  
    , who_color="#4bea40"                           # 绿色字体
    , who_outlines=[ (6, "#000000", 0, 0) ]         # 字体轮廓的颜色 123分别是细到粗
    # , callback=partial(char_pulse, "lin")           # 抖动的核心角色定义
    # , callback=partial(char_highlight, "lin")       # 暗淡高亮
    , image = "lin"   
    ) 
#陈间客————————————————————
define chenjianke = Character(_("陈间客") 
    # , who_color="#5479ff"                           # 绿色字体
    # , who_outlines=[ (6, "#000000", 0, 0) ]         # 字体轮廓的颜色 123分别是细到粗
    # , callback=partial(char_pulse, "lin")           # 抖动的核心角色定义
    # , callback=partial(char_highlight, "lin")       # 暗淡高亮
    # , image = "lin"   
    ) 
#苏尘————————————————————
define suchen = Character(_("苏尘")     
    , who_color="#b2b2b2"                           # 白色字体
    , who_outlines=[ (6, "#000000", 0, 0) ]         # 字体轮廓的颜色 123分别是细到粗
    # , callback=partial(char_pulse, "lin")           # 抖动的核心角色定义
    # , callback=partial(char_highlight, "lin")       # 暗淡高亮
    , image = "suchen"   
    ) 

##【次要角色】————————————————————————————————————————————
define dad = Character(_("爸爸"))
define cat = Character(_("黑猫"))
define zaoyin = Character(_("噪音"))
define neighbor_a = Character(_("邻居a"))
define neighbor_b = Character(_("邻居b"))
define wenhao = Character(_("??")
    , who_color="#4e7dff"
    , image = "Xu" )
define girl = Character(_("少女")
    , who_color="#4e7dff"
    , image = "Xu" )
define angler = Character(_("钓鱼佬"))
define guard = Character(_("保安"))

define strangergirl = Character(_("陌生少女"))
define yellowdog = Character(_("黄狗"))
define whitedog = Character(_("白狗"))
define resident = Character(_("住户"))

define clerk = Character(_("店员"))
define vdad = Character(_("小虚爸爸"))
define vmom = Character(_("小虚妈妈"))

define girlclass = Character(_("女同学"))
define referee = Character(_("法官"))
define classa = Character(_("同学a"))
define classb = Character(_("同学b"))
define classs = Character(_("同学们"))
define classd = Character(_("同学d"))
define headteacher = Character(_("班主任"))
define physicsteacher = Character(_("物理老师"))

define worker = Character(_("工人"))
define f_net = Character(_("小渔-消息"))
define V_net = Character(_("小虚-消息")) 
define neighbor_c = Character(_("邻居c")) 
define Printer = Character(_("打印店老板")) 
define flya = Character(_("飞行员a")) 
define flyb = Character(_("飞行员b")) 
define strangerpeople = Character(_("路人"))


### 【立绘和头像】#########################################################################################
#########################################################################################
##【小渔头像】————————————————————————————————————————————
# 定义小渔头像
image side Yuxiao = "images/my_avatar/Yuxiao_calm.webp"      # 默认平静
image side Yuxiao calm = "images/my_avatar/Yuxiao_calm.webp"      # 平静
image side Yuxiao poor = "images/my_avatar/Yuxiao_poor.webp"      # 落魄
image side Yuxiao awkward = "images/my_avatar/Yuxiao_awkward.webp" # 尴尬
image side Yuxiao nervous = "images/my_avatar/Yuxiao_nervous.webp" # 紧张
image side Yuxiao cry = "images/my_avatar/Yuxiao_cry.webp"        # 哭泣
image side Yuxiao avert = "images/my_avatar/Yuxiao_avert.webp"    # 移开视线
image side Yuxiao sad = "images/my_avatar/Yuxiao_sad.webp"        # 伤心
image side Yuxiao angry = "images/my_avatar/Yuxiao_angry.webp"    # 生气
image side Yuxiao smile = "images/my_avatar/Yuxiao_smile.webp"    # 微笑
image side Yuxiao like = "images/my_avatar/Yuxiao_like.webp"      # 喜欢
image side Yuxiao shock = "images/my_avatar/Yuxiao_shock.webp"      # 震惊

##【小虚立绘】————————————————————————————————————————————
#开放系表情
image Xu = "images/xu_illustration/Xu_open_calm.webp" #开朗-平静 #默认
# image Xu:
#     "images/xu_illustration/Xu_open_calm.webp"
#     zoom 2.0
#     ypos 0.5
image Xu calm = "images/xu_illustration/Xu_open_calm.webp" #开朗-平静
image Xu cry = "images/xu_illustration/Xu_open_cry.webp" #开朗-哭泣
image Xu enjoy = "images/xu_illustration/Xu_open_enjoy.webp" #开朗-愉悦
image Xu laugh = "images/xu_illustration/Xu_open_laugh.webp" #开朗-大笑
image Xu ridicule = "images/xu_illustration/Xu_open_ridicule.webp" #开朗-嘲讽
image Xu sad = "images/xu_illustration/Xu_open_sad.webp" #开朗-难过
image Xu smile = "images/xu_illustration/Xu_open_smile.webp" #开朗-微笑
image Xu ze = "images/xu_illustration/Xu_open_ze.webp" #开朗-吃瘪==
image Xu shock = "images/xu_illustration/Xu_open_shock.webp" #开朗-震惊
#神秘系表情
image Xu calm2 = "images/xu_illustration/Xu_mysterious_calm.webp" #神秘-平静
image Xu cry2 = "images/xu_illustration/Xu_mysterious_cry.webp" #神秘-哭泣
image Xu enjoy2 = "images/xu_illustration/Xu_mysterious_enjoy.webp" #神秘-愉悦
image Xu laugh2 = "images/xu_illustration/Xu_mysterious_laugh.webp" #神秘-大笑
image Xu ridicule2 = "images/xu_illustration/Xu_mysterious_ridicule.webp" #神秘-嘲讽
image Xu sad2 = "images/xu_illustration/Xu_mysterious_sad.webp" #神秘-难过
image Xu smile2 = "images/xu_illustration/Xu_mysterious_smile.webp" #神秘-微笑
image Xu ze2 = "images/xu_illustration/Xu_mysterious_ze.webp" #神秘-吃瘪==
image Xu shock2 = "images/xu_illustration/Xu_mysterious_shock.webp" #神秘-震惊
#特殊表情
image Xu black = "images/xu_illustration/Xu_black.webp" #黑发
image Xu eerie = "images/xu_illustration/Xu_eerie.webp" #诡异
image Xu sinister2 = "images/xu_illustration/Xu_sinister.webp" #神秘-阴险

# 【沈悦林立绘】————————————————————————————————————————————
#羽绒服
image lin = "images/lin_illustration/lin_downjacket_say.webp" #羽绒服 默认
image lin say = "images/lin_illustration/lin_downjacket_say.webp" #羽绒服 说话
image lin calm = "images/lin_illustration/lin_downjacket_calm.webp" #羽绒服 平静
image lin smile = "images/lin_illustration/lin_downjacket_smile.webp" #羽绒服 微笑
image lin like = "images/lin_illustration/lin_downjacket_like.webp" #羽绒服 喜欢
image lin silence = "images/lin_illustration/lin_downjacket_silence.webp" #羽绒服 沉默……
image lin ridicule = "images/lin_illustration/lin_downjacket_ridicule.webp" #羽绒服 嘲讽
image lin disgust = "images/lin_illustration/lin_downjacket_disgust.webp" #羽绒服 厌恶
image lin speechless = "images/lin_illustration/lin_downjacket_speechless.webp" #羽绒服 无语……
image lin rollEyes = "images/lin_illustration/lin_downjacket_rollEyes.webp" #羽绒服 翻白眼
#长袖
image lin say2 = "images/lin_illustration/lin_longsleeves_say.webp" #长袖 说说话
image lin calm2 = "images/lin_illustration/lin_longsleeves_calm.webp" #长袖 平静静
image lin smile2 = "images/lin_illustration/lin_longsleeves_smile.webp" #长袖 微微笑
image lin like2 = "images/lin_illustration/lin_longsleeves_like.webp" #长袖 喜喜欢
image lin silence2 = "images/lin_illustration/lin_longsleeves_silence.webp" #长袖 沉默……
image lin ridicule2 = "images/lin_illustration/lin_longsleeves_ridicule.webp" #长袖 嘲嘲讽
image lin disgust2 = "images/lin_illustration/lin_longsleeves_disgust.webp" #长袖 厌厌恶
image lin speechless2 = "images/lin_illustration/lin_longsleeves_speechless.webp" #长袖 无语……
image lin rollEyes2 = "images/lin_illustration/lin_longsleeves_rollEyes.webp" #长袖 翻白眼

# 【苏尘立绘】
#冬天卫衣
image suchen = "images/suchen_illustration/suchen_smile.webp" #卫衣 默认
image suchen smile = "images/suchen_illustration/suchen_smile.webp" #卫衣微笑

 
### 【音乐与音效】#########################################################################################
#########################################################################################
## 定义音乐————————————————————————————————————————————
define bg_music = "music/LDD_CHFB_02_yesterday.opus" # 空灵+更长鸣+孤寂，更适合开头
define leisurely_music = "music/Lo-Fi Astronaut - Analog ( LoFi , Hopeful ).opus" # 悠闲+散步
define leisurelyAir_music = "music/Lo-Fi Astronaut - Autumn In The Air ( LoFi , Nostalgic ).opus" # 悠闲+散步2
define aid = "music/fast-on-the-move-195830.opus" # 急救
define track = "music/miyagisama-timex27s-ticking-cinematic-energetic-urgent-8819.opus" # 急救
define happy_comedy1 = "music/whimsical-awkward-comic-music-278379.opus" # 搞笑1 钢琴
define happy_comedy2 = "music/whimsical-comic-awkward-music-249671.opus" # 搞笑2 拉琴
define Ambient_warmth = "music/reflected-light-147979.opus" # 氛围 温暖
define Ambient_slow = "music/dark-ambient-music-354475.opus" # 氛围 缓慢
define Ambient_Contemplation = "music/peace-of-mind-calm-ambient-music-341056.opus" # 氛围 逐日
define psychology_horror_1 = "music/Mark Lingard - are we there yet_forgotten ideas.opus" # 心理1逐渐崩溃
define psychology_gloomy_2 = "music/Mark Lingard - are you awake_forgotten ideas.opus" # 心情2阴沉（不用了）
define sad_accusation = "music/lofi-lofi-song-2-434695.opus" # 伤心+争吵+小虚控诉
## 定义音效————————————————————————————————————————————
# 定义音效1
define wind_long = "music/sound/wind-blowing-457954.opus" # 悠长的风吹
define impact = "music/sound/balloon-bop-medium-228519.opus" # 转折音效 暂时没有Street_traffic_flow
define Street_traffic_flow = "music/sound/night-city-side-street-with-passing-cars-and-distant-urban-ambience-339223.opus"
define river_waves = "music/sound/tennessee-river-waves-30613.opus" # 河流声
define meow = "music/sound/cat-meow-sound-383823.opus" # 猫叫声
define Terrifying_short = "music/sound/hit-watchtower-399087.opus" #恐怖一小段：
# 定义音效2
define flowing_river = "music/sound2/flowing-river-water-459072.opus" #河流
define flowing_water = "music/sound2/flowing-water-345171.opus" #小溪
define elevator_ding = "music/sound2/elevator-ding-at-arenco-tower-dubai-38520.opus" #电梯叮
define open_the_door = "music/sound2/open-the-iron-door-103723.opus" #生锈的铁门开门声
define phone_vibration = "music/sound2/phone-vibration-96623.opus" #手机震动
define tinnitus = "music/sound2/tinnitus-7048.opus" #耳鸣
define telephone = "music/sound2/telephone-ring-129620.opus" #电话
define table_bang = "music/sound2/table-bang-96849.opus" #砰！拍桌子
define Dog_bark_angry = "music/sound2/dog-bark-sound-450454.opus" #狗叫 狂叫
define Dog_afraid = "music/sound2/dog-full-suite-22434.opus" #狗叫 哀鸣
define Aircraft_roar = "music/sound2/aircraft-fly-over-23772.opus" #飞机飞过的轰鸣
define Aircraft_roar2 = "music/sound2/aircraft-fly-over-23772_cut_46sec.opus" #飞机飞过的轰鸣（剪辑版）
define footsteps = "music/sound2/concrete-footsteps-1-6265.opus" #脚步声
define group_laughing = "music/sound2/small-group-laughing-6192.opus" #一群笑声
define crash_grass = "music/sound2/crash-6711.opus" #玻璃破坏
define crash_wood = "music/sound2/car-crash-sound-effect-376874.opus" #木头破坏
define crash_wood2 = "music/sound2/car-crash-sound-376882.opus" #撞击木头
define Airplane_long = "music/sound2/airplane-atmos-22955.opus" #持久飞机音

### 【背景与立绘】#########################################################################################
#########################################################################################
# 图片预设位置
#transform background_transform:
#    yanchor -120 # 设置图片的锚点为(x: 0, y: -120)
##【背景】————————————————————————————————————————————
# 定义横背景
image Alley = "images/screen_1/Alley.webp"                               # 小巷
image Alley_powderblue_3 = "images/screen_1/Alley_powderblue_3.webp"     # 浅灰蓝色小巷3号场景
image Apartment = "images/screen_1/Apartment.webp"                       # 公寓
image Home_me = "images/screen_1/Home_me.webp"                           # 我的家
image Home_Xu = "images/screen_1/Home_Xu.webp"                           # 徐的家
image Night_athleticsfield = "images/screen_1/Night_athleticsfield.webp" # 夜晚的运动场
image Night_fog = "images/screen_1/Night_fog.webp"                       # 夜晚的雾景
image Night_school = "images/screen_1/Night_school.webp"                 # 夜晚的学校
image Open_space = "images/screen_1/Open_space.webp"                     # 开阔空间
image Riverbank = "images/screen_1/Riverbank.webp"                       # 河岸
image Riverside_1 = "images/screen_1/Riverside_1.webp"                   # 河边1号场景
image Riverside_2 = "images/screen_1/Riverside_2.webp"                   # 河边2号场景
image Riverside_3 = "images/screen_1/Riverside_3.webp"                   # 河边3号场景
image Rooftop = "images/screen_1/Rooftop.webp"                           # 屋顶
image School_classrooms = "images/screen_1/School_classrooms.webp"       # 学校教室
image School_main = "images/screen_1/School_main.webp"                   # 学校主场景
image Snow_1 = "images/screen_1/Snow_1.webp"                             # 雪景1号场景
image Street_main_1 = "images/screen_1/Street_main_1.webp"               # 主街道1号场景
image Street_yellow_2 = "images/screen_1/Street_yellow_2.webp"           # 黄色调街道2号场景
image Thinking_bird = "images/screen_1/Thinking_bird.webp"               # 思绪-飞鸟
image Thinking_dusk = "images/screen_1/Thinking_dusk.webp"               # 思绪-黄昏
image Thinking_Newtonsring = "images/screen_1/Thinking_Newtonsring.webp" # 思绪-牛顿环
image Thinking_sky = "images/screen_1/Thinking_sky.webp"                 # 思绪-天空
image Village_bright_193105 = "images/screen_1/Village_bright_193105.webp"           # 村庄-明亮版（193105）
image Village_darkness_193047 = "images/screen_1/Village_darkness_193047.webp"       # 村庄-黑暗版（193047）
image Village_dog = "images/screen_1/Village_dog.webp"                               # 村庄-有狗的场景
image Village_ricefield_193951 = "images/screen_1/Village_ricefield_193951.webp"     # 村庄-稻田（193951）
image Village_ricefield2_194809 = "images/screen_1/Village_ricefield2_194809.webp"   # 村庄-稻田2号（194809）
image Mall_shop = "images/screen_1/Mall_shop.webp"                       # 超市
image Mall_elevator = "images/screen_1/Mall_elevator.webp"               # 电梯
image Mall_elevatorInside = "images/screen_1/Mall_elevatorInside.webp"   # 电梯内
image Mall_escalator_futi = "images/screen_1/Mall_escalator_futi.webp"   # 扶梯
image Mall_cashier = "images/screen_1/Mall_cashier.webp"                 # 收银台
image Riverside_4_weather1 = "images/screen_1/Riverside_4_weather1.webp" # 河边4号场景-天气1
image Riverside_4_weather2 = "images/screen_1/Riverside_4_weather2.webp" # 河边4号场景-天气2
image Riverside_5_daytime = "images/screen_1/Riverside_5_daytime.webp"  # 河边5号场景-白天
image Alley_daytime = "images/screen_1/Alley_daytime.webp"               # 小巷-白天
image School_lake = "images/screen_1/School_lake.webp"                   # 学校湖泊
image Street_city_4 = "images/screen_1/Street_city_4.webp"               # 城市街道4号场景
# 定义透明竖背景
image TransparentVertical_Apartment = "images/screen_2/TransparentVertical_Apartment.webp"
image TransparentVertical_OtherYards = "images/screen_2/TransparentVertical_OtherYards.webp"
image TransparentVertical_ShcoolStairs = "images/screen_2/TransparentVertical_ShcoolStairs.webp"
image TransparentVertical_VillageSign = "images/screen_2/TransparentVertical_VillageSign.webp"
image TransparentVertical_fly = "images/screen_2/TransparentVertical_fly.webp"
# 定义全屏背景
image FullScreen_NewtonSRing = "images/screen_2/FullScreen_NewtonSRing.webp"
image FullScreen_NightSnow = "images/screen_2/FullScreen_NightSnow.webp"
image FullScreen_StreetSnow = "images/screen_2/FullScreen_StreetSnow.webp"
image FullScreen_ThinkingBird = "images/screen_2/FullScreen_ThinkingBird.webp"
image FullScreen_Rooftop = "images/screen_2/FullScreen_Rooftop.webp"
## 定义物品图片
# 定义phone1
image phone1_1 = "images/other/phone1/phone1_1.webp" # 小渔：小虚出来玩吗？
image phone1_2 = "images/other/phone1/phone1_2.webp" # 小渔：黑猫不见了，可以出来帮我找找吗？
image phone1_3 = "images/other/phone1/phone1_3.webp" # 小渔：（海狮meme）
# 定义phone2
image phone2a = "images/other/phone2/phone2a.webp"  # "20条小虚的消息，5条苏尘的消息，2条陈间客的消息。"
image phone2b = "images/other/phone2/phone2b.webp"  # "看了眼手机消息。小虚35条。2条未接电话。"
# 定义phone3
image phone3_1 = "images/other/phone3/phone3-1.webp"  # 小渔：小虚出来散步吗？
image phone3_2 = "images/other/phone3/phone3-2.webp"  # 小虚：不好意思啊小渔，最近我爸的工程这边缺人手，我得过去帮他忙。
image phone3_3 = "images/other/phone3/phone3-3.webp"  # 小渔：有空吗？
image phone3_4 = "images/other/phone3/phone3-4.webp"  # 小虚：同事那边有点事，不好意思啊
image phone3_5 = "images/other/phone3/phone3-5.webp"  # 小虚：明晚应该可以！要去哪玩？
image phone3_6 = "images/other/phone3/phone3-6.webp"  # 小渔：我想去吃海底捞
image phone3_7 = "images/other/phone3/phone3-7.webp"  # 小虚：好wwww！！！！
image phone3_8 = "images/other/phone3/phone3-8.webp"  # 小渔：不是说今晚的吗？
image phone3_9 = "images/other/phone3/phone3-9.webp"  # 小虚：真的超级抱歉！我要回老家一趟


##其他图片
### 图标定义
image ctc:
    "images/other/ctc.webp"
    ypos 7
    block:
        linear 1.0 alpha 0.0
        linear 1.0 alpha 1.0
        repeat

### 【定义视频】————————————————————————————————————————————
image rooftop_video = Movie(
    channel="movie_bg",  # 自定义独立频道，避免冲突
    play="video/rooftop_video.webm",   # 简化路径，先放根目录测试
    loop=True,           # 强制循环，避免视频播完消失
    #size=(1280, 720),    # 适配常规分辨率，想要全屏就删掉
    volume=0.0,          # 先静音，排除音频干扰
    xalign=0.5, yalign=0.5  # 强制居中
)

### 【CG】————————————————————————————————————————————
# 在章节选择和画廊的文件中已经定义


