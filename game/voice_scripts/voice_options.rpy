default persistent.cw_ai_voice = True
default persistent.cw_narration_voice = False
default persistent.cw_voice_speed = 1.0
default cw_settings_from_chapters = False

init 49 python in cw_audio:
    _constant = True
    import renpy
    import array as cw_array
    import ctypes as cw_ctypes
    import io as cw_io
    import itertools as cw_itertools
    import math as cw_math_rt
    import os as cw_os
    import struct as cw_struct
    import sys as cw_sys
    import wave as cw_wave
    from collections import OrderedDict as cw_OrderedDict

    class CWPacket(cw_ctypes.Structure):
        _fields_ = [("buf", cw_ctypes.c_void_p), ("pts", cw_ctypes.c_int64), ("dts", cw_ctypes.c_int64), ("data", cw_ctypes.c_void_p), ("size", cw_ctypes.c_int)]

    class CWFrame(cw_ctypes.Structure):
        _fields_ = [("data", cw_ctypes.c_void_p * 8), ("linesize", cw_ctypes.c_int * 8), ("extended_data", cw_ctypes.c_void_p), ("width", cw_ctypes.c_int), ("height", cw_ctypes.c_int), ("nb_samples", cw_ctypes.c_int), ("format", cw_ctypes.c_int)]

    class CWOpusDecoder(object):
        def __init__(self):
            candidates = ["librenpython.dll"] if cw_os.name == "nt" else [None, "librenpython.dylib" if cw_sys.platform == "darwin" else "librenpython.so"]
            library = None
            for name in candidates:
                try:
                    candidate = cw_ctypes.CDLL(name)
                    getattr(candidate, "avcodec_find_decoder_by_name")
                    library = candidate
                    break
                except (OSError, AttributeError):
                    continue
            if library is None:
                raise RuntimeError("找不到游戏自带的音频解码库")
            self.library = library
            void = cw_ctypes.c_void_p
            integer = cw_ctypes.c_int
            def bind(name, result, arguments):
                function = getattr(library, name)
                function.restype = result
                function.argtypes = arguments
                return function
            version = bind("avcodec_version", cw_ctypes.c_uint, [])()
            if version >> 16 != 58:
                raise RuntimeError("音频解码库版本不兼容")
            self.find = bind("avcodec_find_decoder_by_name", void, [cw_ctypes.c_char_p])
            self.alloc = bind("avcodec_alloc_context3", void, [void])
            self.open_codec = bind("avcodec_open2", integer, [void, void, void])
            self.setint = bind("av_opt_set_int", integer, [void, cw_ctypes.c_char_p, cw_ctypes.c_longlong, integer])
            self.packet_alloc = bind("av_packet_alloc", void, [])
            self.new_packet = bind("av_new_packet", integer, [void, integer])
            self.packet_unref = bind("av_packet_unref", None, [void])
            self.packet_free = bind("av_packet_free", None, [cw_ctypes.POINTER(void)])
            self.frame_alloc = bind("av_frame_alloc", void, [])
            self.frame_unref = bind("av_frame_unref", None, [void])
            self.frame_free = bind("av_frame_free", None, [cw_ctypes.POINTER(void)])
            self.send = bind("avcodec_send_packet", integer, [void, void])
            self.receive = bind("avcodec_receive_frame", integer, [void, void])
            self.free_codec = bind("avcodec_free_context", None, [cw_ctypes.POINTER(void)])
            self.sample_name = bind("av_get_sample_fmt_name", cw_ctypes.c_char_p, [integer])
            self.get_channels = bind("av_frame_get_channels", integer, [void])
            self.scalar = bind("avpriv_scalarproduct_float_c", cw_ctypes.c_float, [cw_ctypes.POINTER(cw_ctypes.c_float), cw_ctypes.POINTER(cw_ctypes.c_float), integer])
            self.swr_alloc = bind("swr_alloc_set_opts", void, [void, cw_ctypes.c_int64, integer, integer, cw_ctypes.c_int64, integer, integer, integer, void])
            self.swr_init = bind("swr_init", integer, [void])
            byte_pointer = cw_ctypes.POINTER(cw_ctypes.c_ubyte)
            self.swr_convert = bind("swr_convert", integer, [void, cw_ctypes.POINTER(byte_pointer), integer, cw_ctypes.POINTER(byte_pointer), integer])
            self.swr_free = bind("swr_free", None, [cw_ctypes.POINTER(void)])

        def pcm16(self, source):
            output = cw_array.array("h", [0]) * len(source)
            in_buffer = (cw_ctypes.c_float * len(source)).from_buffer(source)
            out_buffer = (cw_ctypes.c_int16 * len(output)).from_buffer(output)
            byte_pointer = cw_ctypes.POINTER(cw_ctypes.c_ubyte)
            inputs = (byte_pointer * 1)(cw_ctypes.cast(in_buffer, byte_pointer))
            outputs = (byte_pointer * 1)(cw_ctypes.cast(out_buffer, byte_pointer))
            context = cw_ctypes.c_void_p(self.swr_alloc(None, 4, 1, 48000, 4, 3, 48000, 0, None))
            if not context.value:
                raise MemoryError("无法分配语音转换内存")
            try:
                if self.swr_init(context) < 0 or self.swr_convert(context, outputs, len(output), inputs, len(source)) != len(output):
                    raise RuntimeError("无法转换语音采样格式")
            finally:
                self.swr_free(cw_ctypes.byref(context))
            return output

        def decode(self, raw):
            position = 0
            parts = []
            packets = []
            granule = 0
            serial = None
            while position < len(raw):
                if raw[position:position + 4] != b"OggS" or position + 27 > len(raw):
                    raise ValueError("无效的Opus音频")
                page_serial = cw_struct.unpack_from("<I", raw, position + 14)[0]
                if serial is None:
                    serial = page_serial
                elif serial != page_serial:
                    raise ValueError("不支持多轨Opus音频")
                page_granule = cw_struct.unpack_from("<Q", raw, position + 6)[0]
                count = raw[position + 26]
                sizes = raw[position + 27:position + 27 + count]
                if len(sizes) != count:
                    raise ValueError("Opus音频不完整")
                offset = position + 27 + count
                for size in sizes:
                    if offset + size > len(raw):
                        raise ValueError("Opus音频不完整")
                    parts.append(raw[offset:offset + size])
                    offset += size
                    if size < 255:
                        packets.append(b"".join(parts))
                        parts = []
                if page_granule != 0xffffffffffffffff:
                    granule = page_granule
                position = offset
            if parts or len(packets) < 3 or packets[0][:8] != b"OpusHead" or packets[1][:8] != b"OpusTags" or len(packets[0]) < 19:
                raise ValueError("无效的Opus音频头")
            if packets[0][9] != 1 or packets[0][18] != 0:
                raise ValueError("当前实时倍速仅支持单声道Opus")
            skip = cw_struct.unpack_from("<H", packets[0], 10)[0]
            gain = cw_struct.unpack_from("<h", packets[0], 16)[0]
            codec = self.find(b"opus")
            if not codec:
                raise RuntimeError("当前平台没有Opus解码器")
            context = cw_ctypes.c_void_p(self.alloc(codec))
            packet = cw_ctypes.c_void_p(self.packet_alloc())
            frame = cw_ctypes.c_void_p(self.frame_alloc())
            samples = cw_array.array("f")
            if not context.value or not packet.value or not frame.value:
                if frame.value: self.frame_free(cw_ctypes.byref(frame))
                if packet.value: self.packet_free(cw_ctypes.byref(packet))
                if context.value: self.free_codec(cw_ctypes.byref(context))
                raise MemoryError("无法分配语音解码内存")
            try:
                for name, value in ((b"ac", 1), (b"ar", 48000), (b"strict", -2)):
                    if self.setint(context, name, value, 0) < 0:
                        raise RuntimeError("无法配置Opus解码器")
                if self.open_codec(context, codec, None) < 0:
                    raise RuntimeError("无法打开Opus解码器")
                def drain():
                    while True:
                        result = self.receive(context, frame)
                        if result < 0:
                            if result not in (-11, -541478725):
                                raise RuntimeError("Opus解码失败")
                            break
                        decoded = cw_ctypes.cast(frame, cw_ctypes.POINTER(CWFrame)).contents
                        fmt = self.sample_name(decoded.format)
                        if self.get_channels(frame) != 1 or fmt not in (b"fltp", b"flt"):
                            raise ValueError("不支持此Opus采样格式")
                        samples.frombytes(cw_ctypes.string_at(decoded.data[0], decoded.nb_samples * 4))
                        self.frame_unref(frame)
                for chunk in packets[2:]:
                    if self.new_packet(packet, len(chunk)) < 0:
                        raise MemoryError("无法分配语音数据包")
                    cw_ctypes.memmove(cw_ctypes.cast(packet, cw_ctypes.POINTER(CWPacket)).contents.data, chunk, len(chunk))
                    result = self.send(context, packet)
                    self.packet_unref(packet)
                    if result < 0:
                        raise RuntimeError("Opus数据包解码失败")
                    drain()
                self.send(context, None)
                drain()
                expected = granule - skip
                if expected <= 0 or granule - len(samples) > 3840:
                    raise ValueError("Opus音频时长异常")
                expected = min(expected, len(samples) - skip)
                if expected <= 0:
                    raise ValueError("Opus音频时长异常")
                result = samples[skip:skip + expected]
                if gain:
                    multiplier = 10.0 ** (gain / (20.0 * 256.0))
                    result = cw_array.array("f", (value * multiplier for value in result))
                return result
            finally:
                self.frame_free(cw_ctypes.byref(frame))
                self.packet_free(cw_ctypes.byref(packet))
                self.free_codec(cw_ctypes.byref(context))

        def stretch(self, source, speed):
            hop = 480
            frame = 960
            search = 240
            if len(source) < frame:
                return source[:]
            target = round(len(source) / speed)
            prefix = cw_array.array("d", cw_itertools.accumulate((value * value for value in source), initial=0.0))
            native = (cw_ctypes.c_float * len(source)).from_buffer(source)
            def at(position):
                return cw_ctypes.cast(cw_ctypes.byref(native, position * 4), cw_ctypes.POINTER(cw_ctypes.c_float))
            output = cw_array.array("f", source[:frame])
            previous = 0
            iteration = 1
            while len(output) < target:
                expected = min(len(source) - frame, round(iteration * hop * speed))
                lower = max(previous + hop, expected - search, 0)
                upper = min(expected + search, len(source) - frame)
                if lower > upper:
                    lower = upper
                reference_start = min(previous + hop, len(source) - hop)
                reference_energy = prefix[reference_start + hop] - prefix[reference_start]
                best = max(lower, min(upper, expected))
                best_score = -2.0
                if reference_energy > 1e-7 and lower <= upper:
                    reference = at(reference_start)
                    def score(position):
                        energy = prefix[position + hop] - prefix[position]
                        if energy < 1e-7:
                            return -2.0
                        return self.scalar(reference, at(position), hop) / cw_math_rt.sqrt(reference_energy * energy) - .001 * abs(position - expected) / search
                    for candidate in range(lower, upper + 1, 16):
                        value = score(candidate)
                        if value > best_score:
                            best_score = value
                            best = candidate
                    coarse = best
                    for candidate in range(max(lower, coarse - 7), min(upper, coarse + 7) + 1):
                        value = score(candidate)
                        if value > best_score:
                            best_score = value
                            best = candidate
                write = len(output) - hop
                for i in range(hop):
                    weight = i / hop
                    output[write + i] = output[write + i] * (1.0 - weight) + source[best + i] * weight
                output.extend(source[best + hop:best + frame])
                previous = best
                iteration += 1
            return output[:target]

    cw_rt_decoder = None
    cw_rt_cache = cw_OrderedDict()
    cw_rt_cache_bytes = 0
    cw_rt_cache_limit = 8 * 1024 * 1024

    class CWMemoryVoice(renpy.audio.audio.AudioData):
        def __new__(cls, data, filename, speed):
            obj = renpy.audio.audio.AudioData.__new__(cls, data, filename)
            obj.cw_speed = speed
            return obj
        def __init__(self, data, filename, speed):
            pass
        def __reduce__(self):
            return (cw_restore_memory_voice, (str(self), self.cw_speed))

    def cw_restore_memory_voice(path, speed):
        global cw_rt_decoder, cw_rt_cache_bytes
        key = (path, speed)
        if key in cw_rt_cache:
            value = cw_rt_cache.pop(key)
            cw_rt_cache[key] = value
            return value
        if cw_rt_decoder is None:
            cw_rt_decoder = CWOpusDecoder()
        with renpy.loader.load(path, directory="audio") as source:
            samples = cw_rt_decoder.decode(source.read())
        stretched = cw_rt_decoder.stretch(samples, speed)
        pcm = cw_rt_decoder.pcm16(stretched)
        buffer = cw_io.BytesIO()
        with cw_wave.open(buffer, "wb") as output:
            output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            output.writeframes(pcm.tobytes())
        value = CWMemoryVoice(buffer.getvalue(), path, speed)
        if len(value.data) <= cw_rt_cache_limit:
            while cw_rt_cache and cw_rt_cache_bytes + len(value.data) > cw_rt_cache_limit:
                _, old = cw_rt_cache.popitem(last=False)
                cw_rt_cache_bytes -= len(old.data)
            cw_rt_cache[key] = value
            cw_rt_cache_bytes += len(value.data)
        return value

init 50 python:
    import math as cw_math
    import hashlib as cw_hashlib
    import time as cw_time
    from functools import lru_cache as cw_cache

    renpy.music.register_channel("cw_voice_preview", mixer="voice", loop=False)

    def cw_voice_file(path):
        if not path:
            return None
        if path.startswith("audio/voice/") and path.endswith(".wav"):
            compressed = path[:-4] + ".opus"
            if renpy.loadable(compressed):
                path = compressed
        speed = persistent.cw_voice_speed
        code = {1.25: "125", 1.5: "150", 2.0: "200"}.get(speed)
        if code and path.startswith("audio/voice/"):
            try:
                return cw_audio.cw_restore_memory_voice(path, speed)
            except Exception as error:
                renpy.log("Realtime voice speed error: " + str(error))
                persistent.cw_voice_speed = 1.0
                renpy.notify("当前配音无法实时变速，已切回1x。")
        return path

    def cw_cycle_voice_speed():
        values = (1.0, 1.25, 1.5, 2.0)
        persistent.cw_voice_speed = values[(values.index(persistent.cw_voice_speed) + 1) % len(values)]
        renpy.save_persistent()

    def cw_open_settings():
        global cw_settings_from_chapters
        if renpy.get_screen("voice_settings"):
            renpy.run(ShowMenu("preferences"))
        elif renpy.get_screen("preferences") and cw_settings_from_chapters:
            cw_settings_from_chapters = False
            renpy.run(ShowMenu("chapter_select_screen"))
        else:
            cw_settings_from_chapters = bool(renpy.get_screen("chapter_select_screen"))
            renpy.run(ShowMenu("preferences"))

    def cw_auto_voice(identifier):
        if not persistent.cw_ai_voice:
            return None
        narration = prologue_narration_voices.get(identifier) or chapter1_narration_voices.get(identifier) or chapter2_narration_voices.get(identifier) or chinese_later_narration_voices.get(identifier)
        if (narration or identifier in english_story_narration) and not persistent.cw_narration_voice:
            return None
        if persistent.cw_voice_language == "en" and identifier in english_story_voices:
            return cw_voice_file(english_story_voices[identifier])
        if persistent.cw_voice_language == "en" and identifier in english_chapter2_voices:
            return cw_voice_file(english_chapter2_voices[identifier])
        return cw_voice_file(narration or family_dialogue_voices.get(identifier) or first_meeting_voices.get(identifier))

    config.auto_voice = cw_auto_voice

    def cw_opening_voice(label, abnormal):
        if label == "part_0" and persistent.cw_ai_voice and persistent.cw_narration_voice:
            selected = cw_auto_voice("part_0_4fdc1f18")
            if selected:
                voice(selected)
    config.label_callbacks.append(cw_opening_voice)

    def cw_stop_voice():
        renpy.music.stop(channel="voice")
        renpy.music.stop(channel="cw_voice_preview")
        renpy.save_persistent()

    def cw_preview_voice(narration=False):
        sample = "audio/voice/preview/xiaoyu_thanks.wav" if narration else "audio/voice/winter_story/cw_winter_09_1691.wav"
        if persistent.cw_voice_language == "en":
            identifier = "scene_4a3_edb978c5" if narration else "scene_4a3_b0c9a955"
            sample = english_chapter2_voices.get(identifier, sample)
        renpy.music.play(cw_voice_file(sample), channel="cw_voice_preview", loop=False)

    def cw_card_art(path):
        return Composite((290, 525), (0, 0), Crop((0, 0, 290, 435), path.replace("_hover.webp", ".webp")))

    @cw_cache(maxsize=32)
    def cw_glow_caption(chinese, english, korean=False):
        key = cw_hashlib.sha256((chinese + "\n" + english).encode("utf-8")).hexdigest()[:16]
        return Transform("gui/chapter_titles/" + ("ko_" if korean else "") + key + ".webp", xysize=(418, 210), xoffset=-40, yoffset=-30)

    cw_caption_tracks = {}
    cw_hover_tracks = {}

    def cw_card_lift(index, dlc, now):
        state = cw_hover_tracks.setdefault((index, dlc), [0., 0., now-.2])
        progress = min(1., max(0., (now-state[2])/.16))
        return state[0] + (state[1]-state[0])*(.5-.5*cw_math.cos(progress*cw_math.pi)), progress

    def cw_set_card_hover(index, dlc=False, hovered=True):
        now = cw_time.monotonic()
        current, progress = cw_card_lift(index, dlc, now)
        cw_hover_tracks[(index, dlc)] = [current, -10. if hovered else 0., now]
        renpy.restart_interaction()

    def cw_caption_gap(group, folded, now):
        target = float(fold_gap if folded else 350)
        state = cw_caption_tracks.setdefault(group, [folded, target, target, now-1.])
        progress = min(1., max(0., (now-state[3])/.5))
        gap = state[1] + (state[2]-state[1]) * (.5-.5*cw_math.cos(progress*cw_math.pi))
        if state[0] != folded:
            state[:] = [folded, gap, target, now]
            progress = 0.
        return gap, progress

    def cw_card_motion(index, dlc=False, bar=False):
        def update(trans, st, at):
            now = cw_time.monotonic()
            main_gap, main_progress = cw_caption_gap("main", cw_folded, now)
            extra_gap, extra_progress = cw_caption_gap("dlc", dlc_folded, now)
            trans.xpos = absolute(100 + (320 + main_gap*5 + 480 + extra_gap*index if dlc else 320 + main_gap*index) - (120 if bar else 0))
            lift, hover_progress = (0., 1.) if bar else cw_card_lift(index, dlc, now)
            trans.ypos = absolute(155 if bar else 320+lift)
            return 0 if main_progress < 1. or extra_progress < 1. or hover_progress < 1. else None
        return Transform(function=update)

    def cw_caption_motion(index, dlc=False, group=False):
        def update(trans, st, at):
            now = cw_time.monotonic()
            main_gap, main_progress = cw_caption_gap("main", cw_folded, now)
            extra_gap, extra_progress = cw_caption_gap("dlc", dlc_folded, now)
            gap, progress, folded = (extra_gap, extra_progress, dlc_folded) if dlc else (main_gap, main_progress, cw_folded)
            trans.xpos = absolute(100 + (320 + main_gap*5 + 480 + extra_gap*index if dlc else 320 + main_gap*index) - 24)
            trans.ypos = 746
            elapsed = now - cw_caption_tracks["dlc" if dlc else "main"][3]
            if folded:
                blend = max(0., min(1., (elapsed-.5)/.18))
                trans.alpha = blend if group else 1.-blend
            else:
                blend = max(0., min(1., elapsed/.16))
                trans.alpha = 1.-blend if group else blend
            return 0 if main_progress < 1. or extra_progress < 1. or elapsed < .7 else None
        return Transform(function=update)

screen chapter_voice_options():
    on "hide" action Function(cw_stop_voice)
    hbox:
        xpos 250
        ypos 1035
        yanchor 1.0
        spacing 6
        textbutton "AI 配音" style "chapter_voice_control" action [ToggleField(persistent, "cw_ai_voice"), Function(cw_stop_voice)]
        imagebutton:
            id "ai_voice_toggle"
            yalign 0.5
            yoffset 8
            idle ("gui/voice_switch_on.webp" if persistent.cw_ai_voice else "gui/voice_switch_off.webp")
            hover ("gui/voice_switch_on_hover.webp" if persistent.cw_ai_voice else "gui/voice_switch_off_hover.webp")
            action [ToggleField(persistent, "cw_ai_voice"), Function(cw_stop_voice)]
        textbutton "试听" id "ai_voice_preview" style "chapter_voice_control" action Function(cw_preview_voice)
        null width 50
        textbutton "旁白配音" style "chapter_voice_control" action [ToggleField(persistent, "cw_narration_voice"), Function(cw_stop_voice)]
        imagebutton:
            id "narration_voice_toggle"
            yalign 0.5
            yoffset 8
            idle ("gui/voice_switch_on.webp" if persistent.cw_narration_voice else "gui/voice_switch_off.webp")
            hover ("gui/voice_switch_on_hover.webp" if persistent.cw_narration_voice else "gui/voice_switch_off_hover.webp")
            action [ToggleField(persistent, "cw_narration_voice"), Function(cw_stop_voice)]
        textbutton "试听" id "narration_voice_preview" style "chapter_voice_control" action Function(cw_preview_voice, True)

style chapter_voice_control is button:
    padding (4, 6)
    yalign 1.0
    background None
    hover_background None

style chapter_voice_control_text is button_text:
    size 33
    color "#ffffff"
    hover_color "#63c9ff"
    selected_color "#ffffff"
    selected_hover_color "#63c9ff"

screen chapter_card_title(chinese, english, index, dlc=False, group=False):
    add cw_glow_caption(chinese, english, _preferences.language == "korean") at cw_caption_motion(index, dlc, group) id ("caption", dlc, index, group)
