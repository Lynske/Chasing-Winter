default persistent.cw_bilingual = False

transform cw_bilingual_hidden:
    alpha 0.0

init python:
    from functools import lru_cache as cw_bilingual_cache

    def cw_bilingual_node_text(node):
        if node is None:
            return None
        block = [node] if isinstance(node, renpy.ast.Say) else node.block
        sayings = [item.what for item in block if isinstance(item, renpy.ast.Say)]
        return sayings[0] if len(sayings) == 1 else None

    @cw_bilingual_cache(maxsize=512)
    def cw_bilingual_extended(what, language):
        translator = renpy.game.script.translator
        source_to_target = {}
        for ident, original in translator.default_translates.items():
            cn = cw_bilingual_node_text(original)
            en = cw_bilingual_node_text(translator.language_translates.get((ident, 'english')))
            if not cn or not en:
                continue
            cn = renpy.filter_text_tags(cn, allow=[]).strip()
            en = renpy.filter_text_tags(en, allow=[]).strip()
            if language and language.startswith('korean_'):
                korean = cw_bilingual_node_text(translator.language_translates.get((ident, 'korean')))
                if not korean:
                    continue
                key = renpy.filter_text_tags(korean, allow=[]).strip()
                value = cn if language == 'korean_chinese' else en
            else:
                key, value = (en, cn) if language == 'english' else (cn, en)
            if key:
                source_to_target.setdefault(key, set()).add(value)
        unique = {key: next(iter(values)) for key, values in source_to_target.items() if len(values) == 1}
        remaining = renpy.filter_text_tags(what, allow=[]).strip()
        pieces = []
        while remaining:
            matches = [key for key in unique if remaining.startswith(key)]
            if not matches:
                return None
            key = max(matches, key=len)
            pieces.append(unique[key])
            remaining = remaining[len(key):].lstrip()
        return ' '.join(pieces) if pieces else None

    def cw_bilingual_text(what):
        identifier = renpy.get_translation_identifier()
        if not identifier:
            return None
        translator = renpy.game.script.translator
        identifier = identifier.replace('.', '_')
        original = translator.default_translates.get(identifier)
        translated = translator.language_translates.get((identifier, 'english'))
        if original is not None:
            block = [original] if isinstance(original, renpy.ast.Say) else original.block
            if any(isinstance(node, renpy.ast.Say) and node.who in ("centered", "vcentered") for node in block):
                return None
        chinese, english = cw_bilingual_node_text(original), cw_bilingual_node_text(translated)
        if not chinese or not english:
            return None
        # The second language is descriptive text and must not introduce
        # additional dialogue control tags.
        clean = lambda value: renpy.filter_text_tags(value, allow=['b', 'i', 'u', 's', 'color', 'size', 'font'])
        if renpy.game.preferences.language is None:
            if renpy.filter_text_tags(what, allow=[]).strip() != renpy.filter_text_tags(chinese, allow=[]).strip():
                return cw_bilingual_extended(what, None)
            return clean(english)
        if renpy.game.preferences.language == 'english':
            if renpy.filter_text_tags(what, allow=[]).strip() != renpy.filter_text_tags(english, allow=[]).strip():
                return cw_bilingual_extended(what, 'english')
            return clean(chinese)
        korean = cw_bilingual_node_text(translator.language_translates.get((identifier, renpy.game.preferences.language)))
        if korean and renpy.filter_text_tags(what, allow=[]).strip() != renpy.filter_text_tags(korean, allow=[]).strip():
            cn = cw_bilingual_extended(what, 'korean_chinese')
            en = cw_bilingual_extended(what, 'korean_english')
            return cn + '\n' + en if cn and en else None
        return clean(chinese) + '\n' + clean(english)

    def cw_bilingual_typing_parts(what, translation):
        visible = what.split('{done}', 1)[0]
        previous, marker, current = visible.rpartition('{fast}')
        if not marker:
            current = visible
            previous = ''
        current = renpy.filter_text_tags(current, allow=[]).strip()
        previous = renpy.filter_text_tags(previous, allow=[]).strip()
        prefix = cw_bilingual_extended(previous, None) if previous else None
        if prefix and translation.startswith(prefix):
            suffix = translation[len(prefix):]
            return '{cps=0}' + prefix + '{/cps}' + suffix, suffix, current
        return translation, translation, current

    def cw_bilingual_typing_text(what, translation):
        return cw_bilingual_typing_parts(what, translation)[0]

    def cw_bilingual_typing_rate(what, translation):
        _, current_translation, current_source = cw_bilingual_typing_parts(what, translation)
        return max(0.5, min(10.0, 1.35 * float(len(current_translation)) / max(1, len(current_source))))
