"""Rule-based step finder behind RulePlanner: one user turn -> ordered (route, clause) pairs.

No model, well under a millisecond. The order of work:

  1. set pasted or quoted text aside, so its words cannot trigger a route
  2. cut the request into short clauses and look for what each one asks for
     (a text answer, a picture, a clip, speech)
  3. put the step that reads the attachment first (speech, document or photo)
  4. with no cue at all, continue what the previous turn was doing, else answer as chat

Developed on bench/hotswap/blind/dev.jsonl and the XSB sessions. Held-out scores are in
docs/hotswap_design.md §8.
"""
from __future__ import annotations

import re

I = re.IGNORECASE


def _rx(p: str) -> re.Pattern:
    return re.compile(p, I | re.VERBOSE)


# ------------------------------------------------------------------ pasted text
QUOTED = re.compile(r"\"[^\"]{8,}\"|“[^”]{8,}”|«[^»]{8,}»|(?<!\w)'[^'\n]{12,}'(?!\w)|(?<!\w)‘[^’\n]{12,}’(?!\w)")
MARK = " ⟦text⟧ "
SAYS = re.compile(r"\b(?:says?|saying|following|this|text|message|aloud|loud|english|french|german|spanish)\s*:\s*(?=\S)", I)


def set_aside(text: str) -> tuple[str, str]:
    """(the request, the pasted text). The pasted text is "" when there is none."""
    paras = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    pasted: list[str] = []
    if len(paras) > 1:
        ask = min((0, len(paras) - 1), key=lambda i: len(paras[i].split()))
        pasted = [p for i, p in enumerate(paras) if i != ask]
        text = paras[ask]
    quotes = [m.group(0)[1:-1] for m in QUOTED.finditer(text)]
    text = QUOTED.sub(MARK, text)
    m = SAYS.search(text)
    if m and len(text[m.end():].split()) >= 6 and "⟦" not in text[m.end():]:
        quotes.append(text[m.end():].strip())
        text = text[:m.end()].rstrip(" :") + MARK
    return text.strip(), "\n\n".join(quotes + pasted).strip()


# ------------------------------------------------------------------ cues
PICTURE = r"(?:image|picture|pic|illustration|drawing|painting|logo|icon|poster|photo|photograph|wallpaper|sketch|portrait|cartoon|sticker|avatar|artwork|banner|mascot\ picture|cover\ art|book\ cover|visual|depiction|doodle|comic)s?"
CLIP = r"(?:video|vid|clip|footage|animation|gif|movie|film|reel|time-?lapse|drone\ shot)s?"
MAKE = r"(?:make|create|generate|produce|render|design|give|get|need|want|like|show|build|do|see|turn|need|after|send|have|provide)"
TEXT_THING = r"(?:prompt|caption|script|story|poem|essay|description|title|idea|plan|email|text)s?"

TTS = _rx(r"""
    \b(?:read|say|speak|recite|narrate|play|sing|announce|pronounce)\b [^.?!]{0,60}? \b(?:aloud|out\ loud|loud)\b
  | \b(?:aloud|out\ loud)\b
  | \bread\ (?:it|this|that|them|these|those|(?:the|my|your|this|that)\ [\w' -]{1,30}?)\ (?:out|back|to)\b
  | \bread\ (?:me|us|him|her|out)\b
  | \b(?:say|speak|narrate|voice|recite|pronounce)\ (?:it|this|that|them|the\ (?:answer|result|summary|text|translation|line|poem|story))\b
  | \b(?:hear|listen\ to)\ (?:it|this|that|them|how|the|your|what)\b (?!.{0,20}\b(?:recording|attached))
  | \b(?:by\ ear|spoken|voice-?\ ?over|narrat(?:ion|ed|e|or))\b
  | \b(?:make|give|create|turn|record|as|into|send|want|need|get|produce|generate|export|like|with|in|do)\b [^.?!]{0,45}?
      \b(?:audio|mp3|wav|voice|sound\ file|spoken|podcast)\b (?!\ (?:memo|recording|note)s?\ (?:into|to|as|i|from|attached))
  | \brecord\ (?:it|this|that|the|a|an|me|my)\b
  | \btext[- ]to[- ]speech\b
""")
TTS_NOT = _rx(r"""\b(?:in|from|of|on|to|hear|play)\ (?:this|the|that|my|his|her|attached|your)\ (?:attached\ |short\ |long\ )?(?:audio|voice|recording|podcast)
  | \b(?:active|passive)\ voice | \btone\ of\ voice | \bbrand\ voice | \bvoice\ (?:of|assistant|actor|recognition)""")
CLIP_CUE = _rx(rf"""
    \b{MAKE}\b [^.?!]{{0,60}}? \b{CLIP}\b
  | \b(?:as|into|in)\ (?:an?\ |a\ short\ )?(?:\w+\ )?{CLIP}\b
  | \b(?:short|quick|brief|\d+[- ]?s(?:ec(?:ond)?s?)?|looping|slow[- ]motion)\ (?:\w+\ )?{CLIP}\b
  | \bfilm\ (?:me|a|an)\b
""")
CLIP_NOT = _rx(rf"""\b(?:audio|sound|voice|spoken)\ clips?\b | \b(?:script|storyboard|title|caption|idea|name|description|outline|editor|editing|format|codec|call|game|policy|card|conference|about\ (?:the|a|my))s?\b [^.?!]{{0,25}} \b{CLIP}\b
  | \b{CLIP}\ (?:script|title|caption|idea|name|description|outline|editor|editing|file|format|codec|call|game|policy|card|conference|size)s?\b
  | \b(?:recommend|watch|watched|watching|favou?rite|saw|upload\w*|download\w*)\b""")
MOVE_VERBS = r"(?:mov\w+|swim\w*|fly\w*|flies|danc\w+|walk\w*|run\w*|blink\w*|wav(?:e|ing)|spin\w*|driv\w+|roll\w*|jump\w*|flicker\w*|sway\w*|fall\w*|flap\w*|smil\w+|turn\ around|rotat\w+|float\w*|drift\w*|rain\w*|burn\w*|glow\w*|zoom\w*|pan|flow\w*|bounc\w+|sail\w*|gallop\w*|breath\w+|wag\w*|nod\w*|rise|rising|div(?:e|ing)|sparkl\w+|come\ alive|come\ to\ life)"
MOTION = _rx(rf"""
    \banimat(?:e|es|ed|ing)\b | \bbring\b [^.?!]{{0,30}} \bto\ life\b | \b(?:in|into|set)\ motion\b
  | \b(?:make|have|let|get|see|with)\ (?:it|him|her|them|this|that|(?:the|my|his|her|those|these)\ [\w' -]{{1,40}}?|everything)\ (?:actually\ |slowly\ |gently\ |really\ )?{MOVE_VERBS}\b
  | \b(?:picture|image|photo|drawing|illustration)\ (?:{MOVE_VERBS})\b | \bmoving\ (?:picture|image|version)\b
""")
PIC_CUE = _rx(rf"""
    \b(?:draw|re-?draw|paint|repaint|sketch|illustrate|doodle)\b
  | \b(?:{MAKE}|imagine|visuali[sz]e|add|include)\b [^.?!]{{0,60}}? \b{PICTURE}\b
  | \b(?:show|see|visuali[sz]e)\b [^.?!]{{0,80}} \b(?:look(?:s|ed)?\ like|scene)\b
  | \b(?:generate|render|visuali[sz]e)\ (?:it|this|that|an?|the|some)\b
  | \b(?:picture|image|illustration|painting|drawing|sketch|portrait|cartoon|logo|poster|icon|wallpaper)\ of\ (?:an?|the|two|three|some|my|him|her|it|this)\b
  | \b(?:painted|drawn|rendered|illustrated)\ (?:in|as|like)\b
  | ^\W*(?:generate|create|render)\ (?:it|that)\W*$
  | \b(?:now|then|ahead\ and)\ (?:generate|create|make|render)\ (?:it|that|the\ (?:image|picture))\b
""")
PIC_NOT = _rx(rf"""
    \b(?:draw|drew|drawing)\ (?:\w+\ ){{0,2}}(?:conclusions?|line|attention|inspiration|lessons?|parallels?|comparisons?|from|on|up|out|the\ curtains?|blanks?|a\ blank|a\ crowd|strength|lots|a\ salary)\b
  | \bconclusions?\b [^.?!]{{0,20}} \bdraw\b
  | \bpaints?\ (?:me\ )?a\ (?:\w+\ )?picture\ of\ (?:the|how|what|life|our|my|where)\b
  | \b(?:big(?:ger)?|full|whole|clear(?:er)?|overall)\ picture\b | \bget\ the\ picture\b | \bpicture\ (?:this|yourself)\b
  | \b(?:how\ (?:to|do\ i|can\ i|should\ i|do\ you)|learn(?:ing)?(?:\ to)?|better\ at|teach\ me|tips\ (?:for|on)|practi[sc]e|hobby)\b [^.?!]{{0,30}} \b(?:draw|paint|sketch|illustrat)\w*
  | \bpaint\ (?:my|the|our)\ (?:\w+\ )?(?:room|wall|walls|house|fence|kitchen|bedroom|door|car|ceiling|shed|hallway|bathroom|fireplace)\b
  | \b(?:image|picture|photo)\ (?:format|file|size|resolution|editor|frame|compression|library)\b
  | \b(?:who|when|where|why)\b [^.?!]{{0,30}} \b(?:paint|draw|drew|sketch)\w*
  | \b(?:draws|paints|drew|painted\ by|sketches|illustrates)\b
""")
SUMMARY = _rx(r"""
    \bsummar\w+ | \btl;?\s?dr\b | \bcondens\w+ | \bshorten\w* | \babridge\w* | \bgist\b | \brecap\b | \bdigest\b | \bnutshell\b | \bprecis\b
  | \b(?:main|key|important|major|essential)\ (?:points?|things?|takeaways?|ideas?|messages?|facts?|bits|parts|findings)\b | \btake-?aways?\b
  | \b(?:in|the)\ short\ (?:of\ it|version)\b | \b(?:say|says|said|it)\ in\ short\b | \bshort(?:er)?\ version\b | \bin\ brief\b
  | \b(?:boil|cut|trim|slim|whittle|strip|pare)\ (?:it|this|that|them|the\ \w+|this\ \w+|down)\b [^.?!]{0,20}?\bdown\b | \bboil\ down\b
  | \bmake\ (?:it|this|that|them)\ (?:\w+\ )?(?:short|shorter|brief|briefer|concise)\b
  | \b(?:just|only)\ the\ (?:highlights|essentials|headlines|basics)\b | \bhighlights\b
  | \b(?:in|to|into)\ (?:about\ |around\ |just\ |under\ |max\ |at\ most\ )?(?:one|two|three|four|five|a\ single|\d+)\ (?:short\ )?(?:sentences?|words|lines|bullets?|paragraphs?|bullet\ points)\b
""")
SUMMARY_NOT = _rx(r"""\b(?:don'?t|do\ not|dont|no|without|not|instead\ of)\ (?:\w+\ ){0,2}(?:a\ )?summar\w+
  | \b(?:say|speak|read|hear|play|put|translate|turn|record|send|narrate|voice|with|of|from|email)\ (?:me\ )?(?:the|that|this|your)\ (?:\w+\ )?(?:summary|recap|gist|digest|short(?:er)?\ version)\b
  | \b(?:write|tell|explain|describe|compose|answer|say|draft|why|how)\b [^.?!]{0,60} \b(?:in|to|with)\ (?:\w+\ )?(?:one|two|three|four|five|a\ single|\d+)\ (?:short\ )?(?:sentences?|words|lines|bullets?|paragraphs?)\b""")
LANG = r"(?:python|java|javascript|typescript|js|sql|html|css|rust|golang|kotlin|swift|php|ruby|bash|powershell|perl|scala|matlab|c\+\+|c\#|react|django|flask|node(?:\.js)?|numpy|pandas|vba|excel\ (?:formula|macro)|arduino|jquery)"
CODE = _rx(rf"""
    (?:^|\W){LANG}(?:$|\W) | \bregex\w* | \bregular\ expression | \b(?:stack\ ?trace|traceback|segfault|compil\w+|debug\w*|refactor\w*|unit\ tests?|for\ loop|while\ loop|recursi\w+|api\ (?:call|endpoint|key)|git\ (?:commit|rebase|merge|push|pull|branch)|dockerfile|cron\ ?job|shell\ script|null\ pointer|syntax\ error|indentation\ error|command\ line|json|yaml)\b
  | \b\w+(?:Error|Exception)\b | ```
  | \b(?:write|fix|make|explain|need|create|give|review|run|my|this|some|the|your|of)\ (?:me\ )?(?:an?\ |the\ |this\ |some\ )?(?:\w+\ )?(?:code|function|script|program|macro|query|snippet|algorithm|class|method)\b
  | \b(?:web\ ?page|web\ ?site|web\ ?app)\b [^.?!]{{0,30}} \b(?:code|button|layout|crash)
""")
CODE_NOT = _rx(r"""\bcode\ of\ (?:conduct|honou?r|practice|ethics|silence) | \b(?:dress|post|postal|zip|area|promo|discount|qr|bar|country|morse|building|door|entry|penal|tax|secret|voucher)\ ?code
  | \b(?:movie|video|film|tv|play|drama|theatre)\ script | \b(?:exercise|training|loyalty|degree|tv|radio|bodily|school|government|fitness|study)\ (?:program|function|class) | \byoga\ class | \bcooking\ class""")
MATH = _rx(r"""
    \b(?:solve|calculat\w+|compute|equations?|probabilit\w+|prime\ number|square\ root|factori[sz]e|derivative|integral|odds|puzzle|riddle|logic\w*|prove|proof)\b
  | \b(?:work\ out|figure\ out)\b [^.?!]{0,40} (?:\d|\b(?:each|share|total|how\ (?:much|many)|cost|sum|average)\b)
  | \b(?:add|sum|total|tot)\ (?:\w+\ ){0,3}up\b | \bhow\ much\ (?:each|would|do\ (?:i|we)\ (?:owe|pay)|is\ (?:left|that))\b | \b(?:each\ (?:pay|owe|share)|split\ (?:it|the\ bill|this|between|evenly))\b
  | \bwhat(?:'s|\ is|s)?\ \d[\d.,]*\s*(?:%|percent|x|\*|/|\+|-|times|plus|minus|divided) | \d\s*[x×*/+^=]\s*\d
  | \b(?:average|percentage|percent\ (?:of|more|less|change|increase)|compound\ interest)\b
""")
NUMBER_Q = _rx(r"\b(?:how\ (?:many|much|long|far|fast|old|soon|often)|what\ (?:time|day|percentage)|which\ (?:is|one\ is)\ (?:cheaper|better\ value|faster|bigger|larger)|when\ (?:will|do|does)|total|left|remain\w*|cheaper|by\ \d+\s*(?:%|percent)|is\ \d+)\b")
WRITE = _rx(r"""
    \b(?:write|compose|draft|invent|come\ up\ with|think\ (?:of|up)|make\ up|tell\ (?:me|us)\ (?:a|an|about|why|how|what|if|whether)|translat\w+|explain\w*|suggest|recommend|brainstorm|(?<!the\ )(?<!that\ )(?:reply|answer)|respond|rewrite|rephrase|reword|proofread|correct|advise|advice|compare|^\W*(?:please\ )?(?:list|name)\ (?:\w+\ ){1,}|continue|describe\ (?:a|an|how|what)|create\ (?:a\ |an\ )?(?:\w+\ )?(?:story|poem|plan|recipe|list|slogan|joke|speech|toast|dialogue|letter|email|post|menu|itinerary|quiz|title|name|caption|tagline))\b
  | \b(?:in|into|to)\ (?:plain\ |simple\ |proper\ )?(?:english|french|german|spanish|italian|portuguese|dutch|polish|turkish|arabic|hindi|japanese|chinese|mandarin|korean|russian|ukrainian|greek|swedish|norwegian|danish|finnish|czech|hungarian|romanian|vietnamese|thai|urdu|bengali|tamil|hebrew|latin|swahili|persian|farsi)\b
  | \bwhat\ (?:do(?:es)?|did)\ (?:it|this|that|they|he|she|the\ \w+)\ (?:mean|want) | \bmeans?\b | \bin\ (?:simple|plain|other)\ (?:words|terms|language) | \bshould\ (?:i|we)\b | \bworr(?:y|ied)\b | \bdo\ (?:i|we)\ (?:need|have)\ to\b | \bis\ (?:it|this|that)\ (?:safe|ok(?:ay)?|fair|normal|legal|legit|a\ scam|a\ good)\b | \bmake\ it\ (?:rhyme|funnier|formal|politer|friendlier|sound) | \bdon'?t\ understand\b
  | \bhow\ do\ you\ say\b | \bgive\ me\ (?:a|an|some|three|five|ten|\d+)\ (?:\w+\ ){0,2}(?:story|poem|recipe|tips?|ideas?|names?|joke|slogan|fact|title|caption|toast|speech|excuse|reasons?|haiku|limerick)s?\b
  | \b(?:a|an)\ (?:\w+\ ){0,2}(?:email|letter|poem|story|haiku|reply|answer|thank[- ]you\ note)\ (?:to|for|about|presenting|saying|telling|based|from)\b
""")
PROMPT = _rx(r"\b(?:write|give|suggest|help\ me|come\ up\ with|draft|improve|need|think\ of)\b [^.?!]{0,50} \bprompts?\b")
RECALL = _rx(r"^\W*(?:remind\ me\b|(?:and\ |so\ |ok(?:ay)?,?\ )?(?:which|what|who|when|where|how)\b[^?]{0,60}\b(?:did|was|were|had|have)\ (?:i|we|you)\b)")
VERBATIM = _rx(r"""\b(?:transcri\w+ | type\ (?:it|this|that|up|out) | typed\ (?:up|out) | (?:is|are|was|were)\ (?:he|she|they|it)\ saying | (?:does|did|do)\ (?:he|she|they|it)\ say | write\ (?:it|this|that)\ (?:down|out|up) | word[- ]for[- ]word | verbatim | full\ text | (?:exact|every)\ words? | into\ (?:text|writing|words) | to\ text | in\ writing | as\ text | subtitles? | written\ (?:version|down|form) | speech[- ]to[- ]text | dictat\w+ | copy )\b""")
# words that say the picture is of writing
WRITING = _rx(r"""
    \b(?:read|reads|says?|written|writing|handwrit\w+|text|texts|words?|sign|signs|label|receipts?|bills?|invoices?|menus?|letters?|documents?|pages?|forms?|screenshots?|screen|scans?|scanned|cards?|captions?|notices?|contracts?|posters?|tickets?|boards?|tables?|whiteboard|notes?|notebook|password|expir\w+|serial|barcode|email|messages?|statement|certificate|prescription|recipe|newspaper|article|timetable|schedule|slides?|leaflet|flyer|brochure|instructions|manual|report|worksheet|homework|spreadsheet|payslip|passport|licen[cs]e|plate\ number|number\ plate|meter|error|digiti[sz]e|translate|transcribe|extract|ocr|sticker|envelope|subtitle|headline|book|verse|memo|paper|exam|quote|plaque|address|phone\ number|price|prices|total|due\ date|deadline)\b
""")
PHOTO_Q = _rx(r"\b(?:describe|what(?:'s|\ is|s)\ (?:in|this|that|happening|going)|who|colou?rs?|look(?:s|ing)?\ like|wearing|breed|animal|plant|flower|bird|room|face|how\ many\ (?:people|cars|dogs|cats|birds)|drawing|painting|view|outfit)\b")

OWN_PICTURE = _rx(rf"\b(?:the|my|this|that)\ (?:\w+\ )?{PICTURE}\b")
POINTS_BACK = _rx(r"\b(?:it|this|that|them|these|those|the\ (?:same|image|picture|photo|clip|video|text|answer|last|first|second|summary|result|translation|story|poem|transcript|description)|same|again|instead|version|another|one)\b")
EDIT = _rx(r"""^\W*(?:(?:nah|no|nope|hmm+|ok(?:ay)?|now|and|but|please|can\ you|could\ you|great|nice|perfect|cool|actually|almost|good|lovely|wait|pls|maybe|yes|still)\b[\s,.!]*)*
    (?:make|change|add|remove|replace|put|lose|try|again|more|less|same|without|with|bigger|smaller|zoom|swap|give|too|use|another|one\ more|darker|brighter|turn|keep|move|drop|get\ rid|redo|do\ it|switch|in|not|different|a\ bit|i\ (?:want|wanted|prefer|meant|like)|it\ should|only|crop|fewer|take|erase|lighter|closer|the\ \w+\ (?:should|is|are|needs?|looks?))\b""")
IS_QUESTION = _rx(r"^\W*(?:(?:and|so|but|ok(?:ay)?|hmm+)\W+)*(?:what|which|who|when|where|why|how|is|are|was|were|do|does|did|should|will)\b")
LOOK_Q = _rx(r"\b(?:how\ many|count|is\ there|are\ there|what\ colou?rs?|what(?:'s|\ is|s)\ (?:in|on|behind|happening)|describe|can\ you\ see|do\ you\ see|does\ it\ (?:look|show|have)|check\ (?:if|that|whether))\b")

CUT = re.compile(r"\s*(?:,?\s*\b(?:and then|then|after that|afterwards?|next|finally|also|once (?:it'?s|its|that'?s|you'?re) (?:done|ready|finished))\b,?|,\s*and\b|\band\b(?!\s+\w+\s*(?:$|[,.?!]))|[;,\n]|[.!?]+(?=\s|$)|\s[-–—]\s)\s*", I)
FILLER = re.compile(r"^((ok(ay)?|great|nice|cool|perfect|lovely|beautiful|amazing|thanks?( you)?|please|pls|looks (good|great|nice|amazing)|love it|awesome|good|wow|yes|sure|hmm+|hi|hello|hey)[\s!.,]*)+$", I)


def _clauses(ask: str) -> list[str]:
    parts = [p.strip() for p in CUT.split(ask) if p and p.strip(" ,.!?")]
    return [p for p in parts if not FILLER.match(p)] or [ask.strip()]


def _search(yes: re.Pattern, no: re.Pattern | None, s: str) -> int | None:
    """Position of the cue, or None. Figurative uses matched by `no` are blanked first."""
    if no is not None:
        s = no.sub(lambda m: " " * len(m.group(0)), s)
    m = yes.search(s)
    return m.start() if m else None


def _text_route(clause: str) -> str | None:
    if _search(SUMMARY, SUMMARY_NOT, clause) is not None:
        return "text.summarization"
    if _search(CODE, CODE_NOT, clause) is not None:
        return "text.coding"
    if MATH.search(clause) or (NUMBER_Q.search(clause) and re.search(r"\d", clause)):
        return "text.reasoning"
    if WRITE.search(clause):
        return "text.chat"
    return None


def _events(clause: str, has_picture: bool, known: bool) -> list[str]:
    """What one clause asks for, in the order it is said. has_picture: a picture exists to work on.
    known: the previous turn is known, so "it" without a picture is something else."""
    if PROMPT.search(clause) or RECALL.search(clause):
        return ["text.chat"]
    found: list[tuple[int, str]] = []
    code = _search(CODE, CODE_NOT, clause) is not None
    text = _text_route(clause)
    if not code:
        motion = _search(MOTION, None, clause)
        clip = _search(CLIP_CUE, CLIP_NOT, clause)
        pic = _search(PIC_CUE, PIC_NOT, clause)
        tts = _search(TTS, TTS_NOT, clause)
        if clip is not None or (motion is not None and has_picture) or (motion is not None and re.search(r"\banimat", clause, I)):
            uses_it = OWN_PICTURE.search(clause) or (has_picture or not known) and (
                motion is not None or POINTS_BACK.search(clause) or re.search(r"\b(?:my|from)\b", clause, I))
            found.append((min(x for x in (clip, motion) if x is not None), "video.i2v" if uses_it else "video.t2v"))
            if pic is not None and re.search(r"\b(?:draw|paint|sketch|illustrate)\b", clause, I) is None:
                pic = None                                  # "turn the picture into a clip"
        if pic is not None:
            found.append((pic, "imagegen.t2i"))
        if tts is not None:
            found.append((tts, "speech.tts"))
    if text:
        m = {"text.summarization": SUMMARY, "text.coding": CODE, "text.reasoning": MATH, "text.chat": WRITE}[text].search(clause)
        pos = m.start() if m else 0
        made = [r for _, r in found]
        # "in English, as audio": the text comes first; "tell me a story": the only event
        if not (text == "text.chat" and any(r != "speech.tts" for r in made) and pos > min(p for p, _ in found)):
            found.append((pos if "speech.tts" not in made else -1, text))
    return [r for _, r in sorted(found)]


def _perceive(ask: str, attachments: list[str], prev: str | None) -> str | None:
    if "audio" in attachments:
        return "speech.asr"
    if "image" in attachments:
        if prev == "vision.ocr_document" and not PHOTO_Q.search(ask):
            return "vision.ocr_document"
        return "vision.ocr_document" if WRITING.search(ask) and not re.match(r"\W*(?:describe|what(?:'s| is|s) in)\b", ask, I) else "vision.vqa"
    return None


def _continue(ask: str, prev: str | None) -> str | None:
    """Route of a turn with no cue of its own, from what the previous turn produced."""
    if prev is None:
        return None
    edit, back, short = EDIT.search(ask), POINTS_BACK.search(ask), len(ask.split()) <= 14
    question = IS_QUESTION.search(ask)
    if prev in ("imagegen.t2i", "vision.vqa") and LOOK_Q.search(ask) and not RECALL.search(ask):
        return "vision.vqa"
    if prev in ("imagegen.t2i", "video.i2v", "video.t2v"):
        return prev if edit and not question else None
    if prev == "text.coding":
        return prev if short and (edit or back or re.search(r"\b(?:line|error|fails?|works?|crash\w*|output|test)\b", ask, I)) else None
    if prev == "text.summarization":
        return prev if short and re.search(r"\b(?:short\w*|long\w*|sentences?|bullets?|words|detail\w*|simpler)\b", ask, I) else None
    if prev == "text.reasoning":
        return prev if re.search(r"\b(?:what|how)\ (?:if|about)\b|\d", ask, I | re.VERBOSE) else None
    if prev == "speech.tts":
        return prev if edit and not question and re.search(r"\b(?:slow\w*|fast\w*|voice|louder|quieter|again|tone|accent)\b", ask, I) else None
    return None


def find_steps(text: str, attachments: list[str] | None = None, prev_route: str | None = None) -> list[tuple[str, str]]:
    att = list(attachments or [])
    ask, pasted = set_aside(text)
    clauses = _clauses(ask)
    has_picture = "image" in att or prev_route in ("imagegen.t2i", "vision.vqa", "video.i2v")
    steps: list[tuple[str, str]] = []
    lead: list[str] = []                      # background said before the first request
    for c in clauses:
        ev = _events(c, has_picture or any(r == "imagegen.t2i" for r, _ in steps), bool(steps or prev_route))
        if not ev and not att and any(r == "imagegen.t2i" for r, _ in steps) and LOOK_Q.search(c):
            ev = ["vision.vqa"]               # a question about the picture just made
        if not ev and not steps and not att and prev_route in ("imagegen.t2i", "video.t2v", "video.i2v"):
            r = _continue(c, prev_route)
            ev = [r] if r else []
        if not ev:
            if steps:
                steps[-1] = (steps[-1][0], f"{steps[-1][1]}. {c}")
            else:
                lead.append(c)
            continue
        c = ". ".join([*lead, c])
        lead = []
        for r in ev:
            if steps and steps[-1][0] == r:   # same model twice in a row is one request
                if c not in steps[-1][1]:
                    steps[-1] = (r, f"{steps[-1][1]}. {c}")
            else:
                steps.append((r, c))
    steps = _tidy(steps, ask)
    first = _perceive(ask, att, prev_route)
    if first:
        steps = _with_attachment(first, steps, ask)
        if len(steps) > 1 and steps[0] == (first, ask):
            steps[0] = (first, _reading_instruction(first, clauses, ask))
    if not steps:
        code = _search(CODE, CODE_NOT, f"{ask}\n{pasted}") is not None or re.search(r"[{};]\s*$|\bdef \w+\(|=>|</\w+>", pasted, re.MULTILINE)
        math = re.search(r"\d", ask) and NUMBER_Q.search(ask)
        steps = [("text.coding" if code else "text.reasoning" if math else _continue(ask, prev_route) or "text.chat", text)]
    elif len(steps) == 1:
        steps = [(steps[0][0], text)]
    if pasted:
        steps = _give_pasted(steps, pasted, text)
    return steps


def _tidy(steps: list[tuple[str, str]], ask: str) -> list[tuple[str, str]]:
    """Order and duplicates across clauses."""
    out: list[tuple[str, str]] = []
    for r, c in steps:
        if r.startswith("text.") and out and out[-1][0].startswith("text."):
            p = out[-1][0]
            # A second text step only when it works on the first one's result.
            chained = POINTS_BACK.search(c) or r != "text.chat"
            if p == "text.chat" or (p == "text.coding" and r != "text.coding") or not chained and p != "text.reasoning":
                keep = r if p == "text.chat" else p
                out[-1] = (keep, f"{out[-1][1]}. {c}")
                continue
        out.append((r, c))
    # Speech said first but made from a text written later ("as audio, write me a ...").
    if len(out) > 1 and out[0][0] == "speech.tts" and out[1][0].startswith("text."):
        out[0], out[1] = out[1], out[0]
    return out


def _with_attachment(first: str, steps: list[tuple[str, str]], ask: str) -> list[tuple[str, str]]:
    routes = [r for r, _ in steps]
    if first == "vision.vqa" and routes and routes[0] == "video.i2v":
        return steps                                            # the clip is made from the photo itself
    if first.startswith("vision.") and routes == ["video.i2v"]:
        return steps
    if routes and routes[0] == first:
        return steps
    if first == "speech.asr" and VERBATIM.search(ask) and all(r == "text.chat" for r in routes):
        if not re.search(r"\btranslat|\b(?:reply|answer|respond)\b", ask, I):
            return [(first, ask)]
    if first == "speech.asr" and not steps:
        bare = len(ask.split()) < 3 or re.search(r"\b(?:again|same|another|next|part)\b", ask, I) and not IS_QUESTION.search(ask)
        return [(first, ask)] if bare else [(first, ask), ("text.chat", ask)]
    if first == "vision.vqa" and routes[:1] == ["text.chat"] and not re.search(
            r"\b(?:write|compose|draft|invent|story|poem|tale|recipe|post|make\ up|come\ up|caption|slogan|email|reply|translat\w+|haiku|ad)\b", steps[0][1], I | re.VERBOSE):
        steps = [(first, steps[0][1]), *steps[1:]]              # "explain what is in this photo"
        return steps
    if first == "vision.vqa" and routes[:1] == ["text.reasoning"] and re.search(r"\bhow many\b", ask, I) and not re.search(r"\d", ask):
        return [(first, steps[0][1]), *steps[1:]]
    if first == "vision.ocr_document" and routes[:1] == ["text.chat"] and VERBATIM.search(steps[0][1]) and not re.search(r"translat", ask, I):
        return [(first, steps[0][1]), *steps[1:]]
    if first == "vision.ocr_document" and routes in ([], ["text.chat"]) and re.search(
            r"\b(?:error|exception|bug|crash\w*|terminal|stack\ ?trace)\b", ask, I) and re.search(r"\b(?:fix|why|solve|wrong|cause\w*)\b", ask, I):
        return [(first, ask), ("text.coding", ask)]
    return [(first, ask), *steps]


def _reading_instruction(first: str, clauses: list[str], ask: str) -> str:
    """What the file-reading step is told when later steps do the rest of the request."""
    if first == "vision.ocr_document":
        return "Read all the text in this image."
    if first == "vision.vqa":
        return clauses[0] if PHOTO_Q.search(clauses[0]) and not _text_route(clauses[0]) else "Describe this image."
    return ask


def _give_pasted(steps: list[tuple[str, str]], pasted: str, text: str) -> list[tuple[str, str]]:
    """The first step works on the pasted text; a lone speech step reads exactly that text."""
    r, c = steps[0]
    if r == "speech.tts":
        return [(r, pasted), *steps[1:]]
    if pasted not in c:
        steps = [(r, f"{c.replace(MARK.strip(), '').strip()}\n\n{pasted}"), *steps[1:]]
    return [(r, c.replace(MARK.strip(), "the quoted text") if c != text else c) for r, c in steps]
