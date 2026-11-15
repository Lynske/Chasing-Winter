default persistent.cw_voice_language = "zh"

init 48 python:
    def cw_set_voice_language(language):
        if language not in ("zh", "en"):
            return
        persistent.cw_voice_language = language
        cw_stop_voice()

    def cw_voice_language_name():
        return renpy.translate_string("English" if persistent.cw_voice_language == "en" else "中文")

screen text_language_button(context="chapter"):
    textbutton ((("Text" if context == "chapter" and _preferences.language == "english" else renpy.translate_string("文本语言")) + " · ") + renpy.translate_string("English" if _preferences.language == "english" else "Korean" if _preferences.language == "korean" else "中文")):
        id ("chapter_language" if context == "chapter" else "text_language_" + context)
        style "chapter_voice_control"
        xsize (330 if context == "chapter" else 240)
        text_xalign (1.0 if context == "chapter" else 0.0)
        action ToggleScreen("text_language_picker", context=context)

screen text_language_picker(context="chapter"):
    zorder 250
    modal True
    key "game_menu" action Hide("text_language_picker")
    button:
        xfill True
        yfill True
        background None
        action Hide("text_language_picker")
    frame:
        xpos (1860 if context == "chapter" else 720)
        ypos 970
        xanchor 1.0
        yanchor 1.0
        background None
        padding (0, 0)
        vbox:
            spacing 3
            textbutton _("中文") id "text_language_zh" style "chapter_language_item" selected _preferences.language is None action [Language(None), Hide("text_language_picker")]
            textbutton _("English") id "text_language_en" style "chapter_language_item" selected _preferences.language == "english" action [Language("english"), Hide("text_language_picker")]
            textbutton _("Korean") id "text_language_ko" style "chapter_language_item" selected _preferences.language == "korean" action [Language("korean"), Hide("text_language_picker")]

screen voice_language_button(context="chapter"):
    textbutton ((("Voice" if context == "chapter" and _preferences.language == "english" else renpy.translate_string("配音语言")) + " · ") + cw_voice_language_name()):
        id ("voice_language_" + context)
        style ("quick_button" if context == "quick" else "chapter_voice_control")
        xsize (330 if context == "chapter" else 240 if context == "preferences" else None)
        text_xalign (1.0 if context == "chapter" else 0.0)
        action ToggleScreen("voice_language_picker", context=context)

screen voice_language_picker(context="chapter"):
    zorder 250
    modal True
    key "game_menu" action Hide("voice_language_picker")
    button:
        xfill True
        yfill True
        background None
        action Hide("voice_language_picker")
    frame:
        xpos (1008 if context == "preferences" else 1080 if context == "settings" else 1500 if context == "chapter" else 1530)
        ypos (640 if context == "settings" else 970)
        xanchor 1.0
        yanchor 1.0
        background None
        padding (0, 0)
        vbox:
            spacing 3
            textbutton _("中文"):
                id "voice_language_zh"
                style "chapter_language_item"
                selected persistent.cw_voice_language == "zh"
                action [Function(cw_set_voice_language, "zh"), Hide("voice_language_picker")]
            textbutton _("English"):
                id "voice_language_en"
                style "chapter_language_item"
                selected persistent.cw_voice_language == "en"
                action [Function(cw_set_voice_language, "en"), Hide("voice_language_picker")]

screen voice_settings():
    tag menu
    on "hide" action Function(cw_stop_voice)
    use game_menu(_("配音设置"), scroll="viewport"):
        vbox:
            spacing 34
            hbox:
                spacing 6
                textbutton _("AI 配音"):
                    xsize 140
                    style "chapter_voice_control"
                    action [ToggleField(persistent, "cw_ai_voice"), Function(cw_stop_voice)]
                imagebutton:
                    id "settings_ai_voice"
                    yalign .5
                    yoffset 8
                    idle ("gui/voice_switch_on.webp" if persistent.cw_ai_voice else "gui/voice_switch_off.webp")
                    hover ("gui/voice_switch_on_hover.webp" if persistent.cw_ai_voice else "gui/voice_switch_off_hover.webp")
                    action [ToggleField(persistent, "cw_ai_voice"), Function(cw_stop_voice)]
                textbutton _("试听") style "chapter_voice_control" action Function(cw_preview_voice)
            hbox:
                spacing 6
                textbutton _("旁白配音"):
                    xsize 140
                    style "chapter_voice_control"
                    action [ToggleField(persistent, "cw_narration_voice"), Function(cw_stop_voice)]
                imagebutton:
                    id "settings_narration_voice"
                    yalign .5
                    yoffset 8
                    idle ("gui/voice_switch_on.webp" if persistent.cw_narration_voice else "gui/voice_switch_off.webp")
                    hover ("gui/voice_switch_on_hover.webp" if persistent.cw_narration_voice else "gui/voice_switch_off_hover.webp")
                    action [ToggleField(persistent, "cw_narration_voice"), Function(cw_stop_voice)]
                textbutton _("试听") style "chapter_voice_control" action Function(cw_preview_voice, True)
            use voice_language_button("settings")
            textbutton (renpy.translate_string("配音倍速：%gx") % persistent.cw_voice_speed) style "chapter_voice_control" action Function(cw_cycle_voice_speed)
            vbox:
                spacing 12
                text _("语音音量") size 30 color "#c7edff"
                bar value Preference("voice volume") xsize 600
