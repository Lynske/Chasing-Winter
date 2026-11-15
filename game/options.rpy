## 此文件包含有可自定义您游戏的设置。
##
## 以“##”开头的语句是注释，您不应该对其取消注释。以“#”开头的语句是注释掉的代码，
## 在适用的时候您可能需要对其取消注释。

# 给资源文件加密
# Declare two archives.
init python:
    build.archive("scripts", "all")
    build.archive("images", "all")

    # Put script files into the scripts archive.
    build.classify("game/**.rpy", "scripts")
    build.classify("game/**.rpyc", "scripts")

    # Put images and Opus audio into the images archive.
    build.classify("game/**.jpg", "images")
    build.classify("game/**.png", "images")
    build.classify("game/**.webp", "images")
    build.classify("game/**.opus", "images")

## 基础 ##########################################################################

## 用户可读的游戏名称。此命令用来设置默认窗口标题，并且会在界面和错误报告中出
## 现。
##
## 带有 _() 的字符串表示其可被翻译。

define config.name = _("Chasing Winter")


## 决定上面给出的标题是否显示在标题界面屏幕。设置为 False 来隐藏标题。

define gui.show_name = True


## 游戏版本号。

# define config.version = "1.4"


## 放置在游戏内“关于”屏幕上的文本。将文本放在三个引号之间，并在段落之间留出空
## 行。

define gui.about = _p(
"""
{b}{color=#5479ff}制作团队------------------------------------------------{/color}{/b}

剧本/剧情：Lynske

角色立绘：Lynske

背景美术：Lynske

程序开发：Lynske

音乐/音效集成：Lynske



{b}{color=#5479ff}音乐与音效------------------------------------------------{/color}{/b}

本游戏的音乐和音效素材来自以下网站：

Free Music Archive（CC BY）\n
----{size=30}Lo-Fi Astronaut - Analog ( LoFi , Hopeful ){/size}\n
----{size=30}Lo-Fi Astronaut - Autumn In The Air ( LoFi , Nostalgic ){/size}\n
----{size=30}Mark Lingard - are we there yet_forgotten ideas{/size}\n
----{size=30}Mark Lingard - are you awake_forgotten ideas{/size}\n

Pixabay



{b}{color=#5479ff}背景美术------------------------------------------------{/color}{/b}

本游戏的小部分背景美术来自以下网站：

canva

本游戏大部分背景美术来自于手机拍摄：

Lynske



{b}{color=#5479ff}特别鸣谢------------------------------------------------{/color}{/b}

感谢 图像、音乐和音效的贡献者们 提供高质量的创作素材


感谢 {a=https://x.com/ttupduh}@ttupduh{/a}     {color=#62cdff}Quothe/达莎{/color}制作的的韩语翻译\n
----{size=30}制作日期：2026-02-03{/size}\n

感谢 {color=#62cdff}@轻雨云云{/color}
、{color=#62cdff}@阿驰{/color}
、{color=#62cdff}@皑{/color}
、{color=#62cdff}@kawako{/color}
、{color=#62cdff}@硬币啊{/color} 
的支持

感谢 {color=#62cdff}@喵喵{/color} 的文本校验



{b}{color=#5479ff}版权所有------------------------------------------------{/color}{/b}

© 2025 Lynske. 保留所有权利。


{b}{color=#5479ff}关于作者------------------------------------------------{/color}{/b}

Lynske

{a=https://lynske.itch.io/chasing-winter}itch主页：Lynske{/a}

{a=https://weibo.com/u/5657335550}微博：Lynske123{/a}

{a=https://x.com/rumuru2powod}推特 X：Lynske{/a}

{a=https://afdian.com/a/Lynske}爱发电：Lynske{/a}

{a=https://www.douyin.com/user/MS4wLjABAAAA96o7t1v0vfdRkutsGY5TlLr8SylM1_UzW2ioTwHrs3k?from_tab_name=main}抖音：林灵小渔（林十七）{/a}

{a=https://www.xiaohongshu.com/user/profile/5f35194b0000000001005765}小红书：昼夜阵雨{/a}



{b}{color=#5479ff}更新日志------------------------------------------------{/color}{/b}

1.0——完成了游戏初代\n

1.1——完成了英文翻译功能，安卓版\n
{size=26}
打包了安卓手机版，调整了安卓版的排版\n
新增标题界面的主题曲\n
新增全屏功能\n
新增了dlc选项，但没有内容\n
新增构建版资源文件加密功能\n
{/size}

1.2——新增更多的立绘、cg和音效\n
{size=26}
更新了网站页面\n
修改了一些错别字和英文翻译\n
完善了人物立绘和表情的演出\n
新增了沈悦林的人物立绘\n
新增了虚的部分立绘和表情\n
新增了故事结尾的cg\n
新增了空地场景剧情的cg\n
新增了片尾剧情（1分钟）\n
新增了音效\n
{/size}

1.3——新增画廊和章节选择、内置韩语翻译\n
{size=26}
新增了功能\n
--新增了画廊功能\n
--新增章节选择功能\n
--新增章节海报的折叠功能和折叠音效\n
--新增了片尾分支（但为无意义分支）\n
--新增了主界面语言选择功能（更明显）\n
新增了视效\n
--新增了角色入场与离场动画\n
--新增了天台视频背景\n
--新增了睁眼闭眼转场效果\n
优化了文本\n
--优化了文本呈现形式（延申文本；章节标题）\n
--修改了一些句子语病\n
--同步了英文翻译\n
--优化了历史记录的条目间距\n
优化了程序和文件\n
--优化了程序的文件管理\n
--优化了角色定义，使用全局定义代替了散装定义\n
--新增了测试彩蛋\n
--新增了游戏桌面图标\n
--修复了新旧版本缺失的代码\n
新增了内置韩语翻译\n
{/size}

1.4——新增了立绘、cg和背景，下雪和手机效果\n
{size=26}
新增了效果
--新增了手机消息\n
--新增了下雪\n
新增了背景\n
--新增了 江边夕阳\n
--新增了 江边夕阳2\n
--新增了 江边白天\n
--新增了 街道城市\n
--新增了 小巷白天\n
--新增了 学校湖泊\n
新增了画\n
--新增了 cg（第4个cg），并增加了文字逐次出现效果\n
--新增了 立绘 苏尘（第3个立绘）\n
修改了部分功能\n
--优化了立绘显示\n
--优化了ui选项，把“开始游戏”的按钮删除，在章节选择中增加“序”的按钮\n
--修改了部分语病和错别字\n
{/size}

"""

)
define gui.about01 = _p("\n敬请期待……")


## 在构建的发布版中，可执行文件和目录所使用的短名称。此处仅限使用 ASCII 字符，并
## 且不能包含空格、冒号或分号。

define build.name = "ChasingWinter"


## 音效和音乐 #######################################################################

## 这三个变量控制哪些内置的混音器会默认显示给用户。将其中一个设置为 False 将隐藏
## 对应的混音器。

define config.has_sound = True
define config.has_music = True
define config.has_voice = True


## 为了让用户在音效或语音轨道上播放测试音频，请取消对下面一行的注释并设置播放的
## 样本声音。

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"


## 将以下语句取消注释就可以设置标题界面播放的背景音乐文件。此文件将在整个游戏中
## 持续播放，直至音乐停止或其他文件开始播放。

define config.main_menu_music = "audio/menu_bgm.opus"


## 转场 ##########################################################################
##
## 这些变量用来控制某些事件发生时的转场。每一个变量都应设置成一个转场，或者是
## None 来表示无转场。

## 进入或退出游戏菜单。

define config.enter_transition = dissolve
define config.exit_transition = dissolve


## 各个游戏菜单之间的转场。

define config.intra_transition = dissolve


## 载入游戏后使用的转场。

define config.after_load_transition = None


## 在游戏结束之后进入主菜单时使用的转场。

define config.end_game_transition = None


## 用于控制在游戏开始标签不存在时转场的变量。作为替代，在显示初始化场景后使用
## with 语句。


## 窗口管理 ########################################################################
##
## 此命令控制对话框窗口何时显示。若为 show，对话框将总是显示。若为 hide，对话框
## 仅在对话出现时显示。若为 auto，对话框会在 scene 语句前隐藏，并在有新对话时重
## 新显示。
##
## 在游戏开始后，可以用 window show、window hide 和 window auto 语句来改变其状
## 态。

define config.window = "auto"


## 用于显示和隐藏对话框窗口的转场

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## 默认设置 ########################################################################

## 控制默认的文字显示速度。默认的 0 为瞬间，而其他数字则是每秒显示出的字符数。

default preferences.text_cps = 20


## 默认的自动前进延迟。数字越大，等待时间越长，有效范围为 0 - 30。

default preferences.afm_time = 15


## 存档目录 ########################################################################
##
## 控制 Ren'Py 放置游戏存档的特定操作系统目录。存档文件将放置在：
##
## Windows：%APPDATA\RenPy\<config.save_directory>
##
## Macintosh：$HOME/Library/RenPy/<config.save_directory>
##
## Linux：$HOME/.renpy/<config.save_directory>
##
## 该语句通常不应变更，若要变更，应为有效字符串而不是表达式。

define config.save_directory = "ChasingWinter-1763910223"


## 图标 ##########################################################################
##
## 在任务栏或 Dock 上显示的图标。

define config.window_icon = "gui/window_icon.png"


## 构建配置 ########################################################################
##
## 此部分控制 Ren'Py 如何将您的项目转变为发行版文件。

init python:

    ## 以下函数接受文件模式。文件模式不区分大小写，并与基础目录的相对路径相匹
    ## 配，包括或不包括 /。如果多个模式匹配，则使用第一个模式。
    ##
    ## 在一个模式中：
    ##
    ## / 是目录分隔符。
    ##
    ## * 匹配所有字符，目录分隔符除外。
    ##
    ## ** 匹配所有字符，包括目录分隔符。
    ##
    ## 例如，“*.txt”匹配基础目录中的 txt 文件，“game/**.ogg”匹配游戏目录或任何子
    ## 目录中的 ogg 文件，“**.psd”匹配项目中任何位置的 psd 文件。

    ## 将文件列为 None 来使其从构建的发行版中排除。

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    ## 若要封装文件，需将其列为“archive”。

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    ## 匹配为文档模式的文件会在 Mac 应用程序构建中被复制，因此它们同时出现在 APP
    ## 和 ZIP 文件中。

    build.documentation('*.html')
    build.documentation('*.txt')


## 下载扩展文件和执行应用内购需要一个 Google Play 许可密钥。许可密钥可以在
## Google Play 开发者控制台的“服务和 API”页面找到。

# define build.google_play_key = "..."


## 与 itch.io 项目相关的用户名和项目名，以 / 分隔。

# define build.itch_project = "renpytom/test-project"


#################################################
## 自定义dlc额外内容
####################################################

#构建dlc1文件
init python:
    build.classify("game/dlc/**.**", "dlc")
    build.archive("dlc", "all")

#define gui.dlc_1