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
    text = re.sub(r"\btl;\s?dr\b", "tldr", text, flags=I)
    paras = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    pasted: list[str] = []
    if len(paras) > 1:
        ask = min((0, len(paras) - 1), key=lambda i: len(paras[i].split()))
        pasted = [p for i, p in enumerate(paras) if i != ask]
        text = paras[ask]
    quotes = [m.group(0)[1:-1] for m in QUOTED.finditer(text)]
    text = QUOTED.sub(MARK, text)
    m = re.search(r":[ \t]*\n\s*(?=\S)", text) or SAYS.search(text)
    if m and len(text[m.end():].split()) >= 6 and "⟦" not in text[m.end():]:
        quotes.append(text[m.end():].strip())
        text = text[:m.end()].rstrip(" :") + MARK
    return text.strip(), "\n\n".join(quotes + pasted).strip()


# ------------------------------------------------------------------ cues
PICTURE = r"(?:image|picture|pic|illustration|drawing|painting|logo|icon|poster|photo|photograph|wallpaper|sketch|portrait|cartoon|sticker|avatar|artwork|banner|mascot\ picture|cover\ art|book\ cover|visual|depiction|doodle|comic|flyer|collage|album\ cover|cover|background|backdrop|mural|mockup|clip\ ?art|emoji|invitation|line\ art|watercolou?r)s?"
CLIP = r"(?:video|vid|clip|mp4|moving\ (?:scene|image)|loop|footage|animation|gif|movie|film|reel|time-?lapse|drone\ shot)s?"
MAKE = r"(?:make|create|generate|produce|render|design|give|get|need|want|like|show|build|do|see|turn|need|after|send|have|provide)"
TEXT_THING = r"(?:prompt|caption|script|story|poem|essay|description|title|idea|plan|email|text)s?"

TTS = _rx(r"""
    \b(?:read|say|speak|recite|narrate|play|sing|announce|pronounce)\b [^.?!]{0,60}? \b(?:aloud|out\ loud|loud)\b
  | \b(?:aloud|out\ loud)\b
  | \bread\ (?:it|this|that|them|these|those|(?:the|my|your|this|that)\ [\w' -]{1,30}?)\ (?:out|back|to)\b
  | \bread\ (?:me|us|him|her|out)\b
  | \b(?:say|speak|narrate|voice|recite|pronounce)\ (?:it|this|that|them|the\ (?:answer|result|summary|text|translation|line|poem|story))\b
  | \b(?:hear|listen\ to)\ (?:it|this|that|them|how|the|your|what)\b (?!.{0,20}\b(?:recording|attached))
  | \b(?:by\ ear|spoken(?!\ (?:in|by|on|at))|voice-?\ ?over|narrat(?:ion|ed|e|or))\b
  | \b(?:make|give|create|turn|record|as|into|send|want|need|get|produce|generate|export|like|with|in|do)\b [^.?!]{0,45}?
      \b(?:audio|mp3|wav|voice|sound\ file|spoken|podcast)\b (?!\ (?:memo|recording|note)s?\ (?:into|to|as|i|from|attached))
  | \brecord\ (?:it|this|that|the|a|an|me|my)\b
  | \b(?:by|with\ (?:a\ |your\ )?)\ ?voice\b | \b(?:pronounce|recite|narrate)\b
  | ^\W*(?:please\ )?speak\b | \b(?:has|needs|have|want)\ (?:it\ )?to\ be\ (?:sound|audio|spoken)\b
  | \b(?:short|quick|brief|little)\ (?:audio|spoken)\ \w+
  | \btext[- ]to[- ]speech\b
""")
TTS_NOT = _rx(r"""\b(?:in|from|of|on|to|hear|play)\ (?:this|the|that|my|his|her|attached|your)\ (?:attached\ |short\ |long\ )?(?:audio|voice|recording|podcast)
  | \b(?:reading|speaking|singing|talking|reads)\ (?:[\w']+\ ){0,3}(?:aloud|out\ loud)\ (?:to|at|in|on)\b
  | \b(?:she|he|they|daughter|son|mum|mom|dad|wife|husband|friend|boss|teacher|i)\ (?:just\ )?(?:read|reads|recorded|said|sang|spoke)\b [^,.?!]*
  | \b(?:active|passive)\ voice | \btone\ of\ voice | \bbrand\ voice | \bvoice\ (?:of|assistant|actor|recognition)""")
CLIP_CUE = _rx(rf"""
    \b{MAKE}\b [^.?!]{{0,60}}? \b{CLIP}\b
  | \b(?:as|into|in)\ (?:an?\ |a\ short\ )?(?:\w+\ )?{CLIP}\b
  | \b(?:short|quick|brief|\d+[- ]?s(?:ec(?:ond)?s?)?|looping|slow[- ]motion)\ (?:\w+\ )?{CLIP}\b
  | \bfilm\ (?:me|a|an)\b | \bfilm-?if(?:y|ied)\b
  | ^\W*(?:an?\ |some\ )?(?:[\w-]+\ ){0,3}?{CLIP}\ (?:of|where|showing|with)\b
  | \b{CLIP}\ (?:please|pls)\b | \bmp4\b | \btime[ -]?lapse\b
""")
CLIP_NOT = _rx(rf"""\b(?:audio|sound|voice|spoken)\ clips?\b | \b(?:script|storyboard|title|caption|idea|name|description|outline|editor|editing|format|codec|call|game|policy|card|conference|about\ (?:the|a|my))s?\b [^.?!]{{0,25}} \b{CLIP}\b
  | \b{CLIP}\ (?:script|title|caption|idea|name|description|outline|editor|editing|file|format|codec|call|game|policy|card|conference|size)s?\b
  | \b(?:recommend|watch|watched|watching|favou?rite|saw|upload\w*|download\w*)\b""")
MOVE_VERBS = r"(?:mov\w+|swim\w*|fly\w*|flies|danc\w+|walk\w*|run\w*|blink\w*|wav(?:e|ing)|spin\w*|driv\w+|roll\w*|jump\w*|flicker\w*|sway\w*|fall\w*|flap\w*|smil\w+|turn\ around|rotat\w+|float\w*|drift\w*|rain\w*|burn\w*|glow\w*|zoom\w*|pan|flow\w*|bounc\w+|sail\w*|gallop\w*|breath\w+|wag\w*|nod\w*|rise|rising|div(?:e|ing)|sparkl\w+|blow\w*|blast\w*|sweep\w*|whirl\w*|twirl\w*|shimmer\w*|crash\w*|open(?:s|ing)|come\ alive|come\ to\ life)"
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
  | ^\W*(?:an?|some|two|three|the)\ (?:[\w-]+\ ){{0,4}}?{PICTURE}\ (?:of|for|to|with|showing|where|please|in)\b
  | ^\W*(?:an?|some)\ (?:[\w-]+\ ){{0,3}}{PICTURE}\W*$
  | ^\W*(?:[\w-]+\ ){{0,2}}{PICTURE}\ (?:of|for)\ (?:an?|my|our|the)\b
  | ^\W*(?:in\ )?(?:watercolou?r|oil\ paint(?:ing)?|pencil|charcoal|pixel[- ]art|pastel|gouache|ink|photo-?realistic|anime|line\ art|low[- ]poly|3d\ render)(?:\ (?:style|please|drawing))?\W*$
  | \b(?:now|then|ahead\ and)\ (?:generate|create|make|render)\ (?:it|that|the\ (?:image|picture))\b
""")
PIC_NOT = _rx(rf"""
    \b(?:draw|drew|drawing)\ (?:\w+\ ){{0,2}}(?:conclusions?|line|attention|inspiration|lessons?|parallels?|comparisons?|from|on|up|out|the\ curtains?|blanks?|a\ blank|a\ crowd|strength|lots|a\ salary)\b
  | \bconclusions?\b [^.?!]{{0,20}} \bdraw\b
  | \bpaints?\ (?:me\ )?a\ (?:\w+\ )?picture\ of\ (?:the|how|what|life|our|my|where)\b
  | \b(?:big(?:ger)?|full|whole|clear(?:er)?|overall)\ picture\b | \bget\ the\ picture\b | \bpicture\ (?:this|yourself)\b
  | \b(?:how\ (?:to|do\ i|can\ i|should\ i|do\ you)|learn(?:ing)?(?:\ to)?|better\ at|teach\ me|tips\ (?:for|on)|practi[sc]e|hobby)\b [^.?!]{{0,30}} \b(?:draw|paint|sketch|illustrat)\w*
  | \bpaint\ (?:my|the|our)\ (?:\w+\ )?(?:room|wall|walls|house|fence|kitchen|bedroom|door|car|ceiling|shed|hallway|bathroom|fireplace)\b
  | \b(?:drawing|painting|sketching|photo(?:graphy)?)\ (?:class|lesson|course|club|teacher|tutor|app|software|exhibition)(?:es|s)?\b
  | \b(?:image|picture|photo)\ (?:format|file|size|resolution|editor|frame|compression|library)\b
  | \b(?:who|when|where|why)\b [^.?!]{{0,30}} \b(?:paint|draw|drew|sketch)\w*
  | \b(?:draws|paints|drew|painted\ by|sketches|illustrates)\b
""")
SUMMARY = _rx(r"""
    \bsummar\w+ | \btl;?\s?dr\b | \bcondens\w+ | \bshorten\w* | \babridge\w* | \bgist\b | \brecap\b | \bdigest\b | \bnutshell\b | \bprecis\b
  | \b(?:main|key|important|major|essential)\ (?:points?|things?|takeaways?|ideas?|messages?|facts?|bits|parts|findings)\b | \btake-?aways?\b
  | \bcliff'?s?\ ?notes\b | \b(?:a|the)\ (?:quick\ |short\ )?(?:brief|rundown|run-through|overview|round-?up|synopsis|outline)\ (?:of|on)\b
  | \bwhat\ (?:did|have)\ i\ miss\w*\b | \bcatch\ me\ up\b | \bshort\ (?:audio|spoken|written)\ version\b
  | \b(?:in|the)\ short\ (?:of\ it|version)\b | \b(?:say|says|said|it)\ in\ short\b | \bshort(?:er)?\ version\b | \bin\ brief\b
  | \b(?:boil|cut|trim|slim|whittle|strip|pare)\ (?:it|this|that|them|the\ \w+|this\ \w+|down)\b [^.?!]{0,20}?\bdown\b | \bboil\ down\b
  | \bmake\ (?:it|this|that|them)\ (?:\w+\ )?(?:short|shorter|brief|briefer|concise)\b
  | \b(?:just|only)\ the\ (?:highlights|essentials|headlines|basics)\b | \bhighlights\b
  | \b(?:in|to|into)\ (?:about\ |around\ |just\ |under\ |max\ |at\ most\ )?(?:one|two|three|four|five|a\ single|\d+)\ (?:short\ )?(?:sentences?|words|lines|bullets?|paragraphs?|bullet\ points)\b
""")
SUMMARY_NOT = _rx(r"""\b(?:don'?t|do\ not|dont|no|without|not|instead\ of)\ (?:\w+\ ){0,2}(?:a\ )?summar\w+
  | \b(?:say|speak|read|hear|play|put|translate|turn|record|send|narrate|voice|with|of|from|email)\ (?:me\ )?(?:the|that|this|your)\ (?:\w+\ )?(?:summary|recap|gist|digest|short(?:er)?\ version)\b
  | \b(?:write|tell|explain|describe|compose|answer|say|draft|why|how)\b [^.?!]{0,60} \b(?:in|to|with)\ (?:\w+\ )?(?:one|two|three|four|five|a\ single|\d+)\ (?:short\ )?(?:sentences?|words|lines|bullets?|paragraphs?)\b""")
# "In one sentence, what is X known for?" asks for a short answer, not a summary.
SHORT_ANSWER = _rx(r"""^\W*in\ (?:one|two|three|a\ single|\d+)\ (?:short\ )?(?:sentences?|words|lines),?\ (?=(?:what|who|why|how|where|when|which)\b
    (?![^.?!]*\b(?:this|it|article|text|report|email|document|above)\b))""")
LANG = r"(?:python|java|javascript|typescript|js|sql|html|css|rust|golang|kotlin|swift|php|ruby|bash|powershell|perl|scala|matlab|c\+\+|c\#|react|django|flask|node(?:\.js)?|numpy|pandas|vba|excel\ (?:formula|macro)|arduino|jquery)"
CODE = _rx(rf"""
    \bformula\b [^.?!]{{0,60}} \b(?:column|cell|sheet|excel|row)s?\b | \b(?:excel|sheets|spreadsheet)\b [^.?!]{{0,60}} \bformula\b |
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
  | \b(?:profit|worked\ out\ (?:right|correctly)|total\ (?:them|it|these|those)|in\ (?:celsius|fahrenheit|kilos?|pounds|miles|kilomet\w+|euros|dollars|litres|ounces|cups|grams))\b
  | \bper\ (?:month|week|year|day|person|head|hour|night)\ (?:over|for|if|between)\b
  | \b(?:average|percentage|percent\ (?:of|more|less|change|increase)|compound\ interest)\b
""")
NUMBER_Q = _rx(r"\b(?:how\ (?:many|much|long|far|fast|old|soon|often)|what\ (?:time|day|percentage)|which\ (?:is|one\ is)\ (?:cheaper|better\ value|faster|bigger|larger)|when\ (?:will|do|does)|total|left|remain\w*|cheaper|by\ \d+\s*(?:%|percent)|is\ \d+)\b")
WRITE = _rx(r"""
    \b(?:write|compose|draft|invent|come\ up\ with|think\ (?:of|up)|make\ up|tell\ (?:me|us|him|her|them|(?:my|the|our)\ \w+)\ (?:a|an|the|about|why|how|what|if|whether)|translat\w+|[uü]bersetz\w*|tradu\w+|explain\w*|suggest|recommend|brainstorm|(?<!the\ )(?<!that\ )(?:reply|answer)(?!\ (?:by|with|as|in)\b)|respond|rewrite|rephrase|reword|proofread|correct|advise|advice|compare|^\W*(?:please\ )?(?:list|name)\ (?:\w+\ ){1,}|continue|describe\ (?:a|an|how|what)|create\ (?:a\ |an\ )?(?:\w+\ )?(?:story|poem|plan|recipe|list|slogan|joke|speech|toast|dialogue|letter|email|post|menu|itinerary|quiz|title|name|caption|tagline))\b
  | \b(?:in|into|to)\ (?:plain\ |simple\ |proper\ )?(?:english|welsh|irish|catalan|filipino|tagalog|punjabi|gujarati|malay|indonesian|icelandic|croatian|serbian|bulgarian|slovak|afrikaans|french|german|spanish|italian|portuguese|dutch|polish|turkish|arabic|hindi|japanese|chinese|mandarin|korean|russian|ukrainian|greek|swedish|norwegian|danish|finnish|czech|hungarian|romanian|vietnamese|thai|urdu|bengali|tamil|hebrew|latin|swahili|persian|farsi)\b
  | \bwhat\ (?:do(?:es)?|did)\ (?:it|this|that|they|he|she|the\ \w+)\ (?:mean|want) | \bmeans?\b | \bin\ (?:simple|plain|other)\ (?:words|terms|language) | \bshould\ (?:i|we)\b | \bworr(?:y|ied)\b | \bdo\ (?:i|we)\ (?:need|have)\ to\b | \bis\ (?:it|this|that)\ (?:safe|ok(?:ay)?|fair|normal|legal|legit|a\ scam|a\ good)\b | \bmake\ it\ (?:rhyme|funnier|formal|politer|friendlier|sound) | \bdon'?t\ understand\b
  | \bhow\ do\ you\ say\b | \bgive\ me\ (?:a|an|some|three|five|ten|\d+)\ (?:\w+\ ){0,2}(?:story|poem|recipe|tips?|ideas?|names?|joke|slogan|fact|title|caption|toast|speech|excuse|reasons?|haiku|limerick)s?\b
  | \b(?:a|an)\ (?:\w+\ ){0,2}(?:email|letter|poem|story|haiku|reply|answer|thank[- ]you\ note)\ (?:to|for|about|presenting|saying|telling|based|from)\b
""")
PROMPT = _rx(r"\b(?:write|give|suggest|help\ me|come\ up\ with|draft|improve|need|think\ of)\b [^.?!]{0,50} \bprompts?\b")
LETTER = _rx(r"""\b(?:write|draft|compose|send|prepare|make|and|then|,)\ (?:me\ |up\ )?(?:an?|the|some|my)\ (?:[\w'-]+\ ){0,3}?(?:emails?|messages?|letters?|notes?|posts?|tweets?|texts?|captions?|replies|reply|announcements?|listings?|invitations?|cards?|reviews?|essays?|articles?|stor(?:y|ies)|poems?|speech|release\ notes)\b | ^\W*an?\ (?:[\w'-]+\ ){0,2}(?:email|message|letter|note|poem|story|caption)\ (?:to|for|about|that)\b""")
RECALL = _rx(r"^\W*(?:remind\ me\b|(?:and\ |so\ |ok(?:ay)?,?\ )?(?:which|what|who|when|where|how)\b[^?]{0,60}\b(?:did|was|were|had|have)\ (?:i|we|you)\b)")
VERBATIM = _rx(r"""\b(?:transcri\w+ | type\ (?:it|this|that|up|out) | the\ text\ of | typed\ (?:up|out) | what(?:'s|\ is|\ are|\ was|s)?\ (?:he|she|they|it)\ saying | what\ (?:does|did|do)\ (?:he|she|they|it)\ say | write\ (?:it|this|that)\ (?:down|out|up) | word[- ]for[- ]word | verbatim | full\ text | (?:exact|every)\ words? | into\ (?:text|writing|words) | to\ text | in\ writing | as\ text | subtitles? | written\ (?:version|down|form) | speech[- ]to[- ]text | dictat\w+ | copy )\b""")
# words that say the picture is of writing
WRITING = _rx(r"""
    \b(?:read|reads|says?|written|writing|handwrit\w+|text|texts|words?|sign|signs|label|receipts?|bills?|invoices?|menus?|letters?|documents?|pages?|forms?|screenshots?|screen|scans?|scanned|cards?|captions?|notices?|contracts?|posters?|tickets?|boards?|tables?|whiteboard|notes?|notebook|password|expir\w+|serial|barcode|email|messages?|statement|certificate|prescription|recipe|newspaper|article|timetable|schedule|slides?|leaflet|flyer|brochure|instructions|manual|report|worksheet|homework|spreadsheet|payslip|passport|licen[cs]e|plate\ number|number\ plate|meter|error|digiti[sz]e|translate|transcribe|extract|ocr|sticker|envelope|subtitle|headline|book|verse|memo|paper|exam|quote|plaque|code|terms|conditions|small\ print|group\ chat|crossword|street\ sign|\w*schild|address|phone\ number|price|prices|total|due\ date|deadline)\b
""")
PHOTO_Q = _rx(r"\b(?:describe|what(?:'s|\ is|s)\ (?:in|this|that|happening|going)|who|colou?rs?|look(?:s|ing)?\ like|wearing|breed|animal|plant|flower|bird|room|face|how\ many\ (?:people|cars|dogs|cats|birds)|drawing|painting|view|outfit)\b")

OWN_PICTURE = _rx(rf"\b(?:the|my|this|that)\ (?:\w+\ )?{PICTURE}\b")
POINTS_BACK = _rx(r"\b(?:it|this|that|them|these|those|the\ (?:same|image|picture|photo|clip|video|text|answer|last|first|second|summary|result|translation|story|poem|transcript|description)|same|again|instead|version|another|one)\b")
EDIT = _rx(r"""^\W*(?:(?:nah|no|nope|hmm+|ok(?:ay)?|now|and|but|please|can\ you|could\ you|great|nice|perfect|cool|actually|almost|good|lovely|wait|pls|maybe|yes|still)\b[\s,.!]*)*
    (?:make|change|add|remove|replace|put|lose|try|again|more|less|same|without|with|bigger|smaller|zoom|swap|give|too|use|another|one\ more|darker|brighter|turn|keep|move|drop|get\ rid|redo|do\ it|switch|in|not|different|a\ bit|i\ (?:want|wanted|prefer|meant|like)|it\ should|only|crop|fewer|take|erase|lighter|closer|the\ \w+\ (?:should|is|are|needs?|looks?))\b""")
NO_FILE = _rx(r"^\W*(?:please\ |can\ you\ |could\ you\ )*transcribe\ (?:my|this|the)\b | \b(?:in|describe)\ (?:this|the\ attached|my)\ (?:photo|picture|image)\b")
IS_QUESTION = _rx(r"^\W*(?:(?:and|so|but|ok(?:ay)?|hmm+)\W+)*(?:what|which|who|when|where|why|how|is|are|was|were|do|does|did|should|will)\b")
LOOK_Q = _rx(r"\b(?:how\ many|count|is\ there|are\ there|what\ (?:colou?rs?|breed|kind|type|sort|animal|flower)|what(?:'s|\ is|s)\ (?:in|on|behind|happening)|describe|can\ you\ see|do\ you\ see|does\ it\ (?:look|show|have)|check\ (?:if|that|whether))\b")

CUT = re.compile(r"\s*(?:,?\s*\b(?:and then|then|after that|afterwards?|next|finally|also|once (?:it'?s|its|that'?s|you'?re) (?:done|ready|finished))\b,?|,\s*and\b|\band\b(?!\s+\w+\s*(?:$|[,.?!]))|[;,:\n](?!\d)|[.!?]+(?=\s|$)|\s[-–—]\s)\s*", I)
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
    if LETTER.search(clause) and not re.search(rf"(?:^|\W){LANG}(?:$|\W)", clause, I | re.VERBOSE):
        return "text.chat"
    if _search(CODE, CODE_NOT, clause) is not None:
        return "text.coding"
    if MATH.search(clause) or (NUMBER_Q.search(clause) and re.search(r"\d", clause)):
        return "text.reasoning"
    if WRITE.search(clause):
        return "text.chat"
    return None


def _events(clause: str, has_picture: bool, known: bool, just_made: bool = False, back: bool = False) -> list[str]:
    """What one clause asks for, in the order it is said. has_picture: a picture exists to work on.
    just_made: this same turn made one. back: the request as a whole points back to something.
    known: the previous turn is known, so "it" without a picture is something else."""
    if PROMPT.search(clause) or RECALL.search(clause):
        return ["text.chat"]
    found: list[tuple[int, str]] = []
    text = _text_route(clause)
    code = text == "text.coding"
    if not code:
        motion = _search(MOTION, None, clause)
        clip = _search(CLIP_CUE, CLIP_NOT, clause)
        pic = _search(PIC_CUE, PIC_NOT, clause)
        tts = _search(TTS, TTS_NOT, clause)
        if clip is not None or (motion is not None and has_picture) or (motion is not None and re.search(r"\banimat", clause, I)):
            uses_it = OWN_PICTURE.search(clause) or just_made or not known and re.search(
                r"\b(?:turn|make|animate|bring)\ (?:it|this|that|them)\b", clause, I | re.VERBOSE) or has_picture and (back or 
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


def _starts_from_lead(ev: list[str], clause: str) -> bool:
    return ev[1] in ("speech.tts", "imagegen.t2i", "video.i2v") and ev[0] != ev[1]


def _implied(ev: list[str], lead: list[str], clause: str, prev: str | None) -> list[str]:
    """A first request with no cue of its own, given away by the clause after it:
    "325 fahrenheit in celsius, say it out loud"; "create a paper boat, then animate it"."""
    said = ". ".join(lead)
    if ev[0] == "video.i2v" and prev not in ("imagegen.t2i", "vision.vqa", "video.i2v") and MOTION.search(clause) and re.search(
            r"\b(?:create|make|generate|design|imagine|picture|scene|draw|paint)\b", said, I):
        return ["imagegen.t2i"]
    if ev[0] == "speech.tts" and prev is None and (said.endswith("?") or IS_QUESTION.search(said) or re.search(r"\d", said)):
        return ["text.reasoning" if re.search(r"\d", said) else "text.chat"]
    return []


def _perceive(ask: str, attachments: list[str], prev: str | None) -> str | None:
    ask = LETTER.sub(" ", ask)                # "write a caption" says nothing about what the photo shows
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
    clauses = _clauses(SHORT_ANSWER.sub("", ask))
    has_picture = "image" in att or prev_route in ("imagegen.t2i", "vision.vqa", "video.i2v")
    steps: list[tuple[str, str]] = []
    lead: list[str] = []                      # background said before the first request
    back = bool(POINTS_BACK.search(ask))
    for c in clauses:
        made = any(r == "imagegen.t2i" for r, _ in steps)
        ev = _events(c, has_picture or made, bool(steps or prev_route), made, back)
        if made and not att and LOOK_Q.search(c) and not set(ev) - {"text.chat", "text.reasoning"}:
            ev = ["vision.vqa"]               # a question about the picture just made
        if ev and not steps and lead and not att:
            ev = _implied(ev, lead, c, prev_route) + ev
            if len(ev) > 1 and ev[0] != ev[1] and ev[0] in ("text.chat", "text.reasoning", "imagegen.t2i") and _starts_from_lead(ev, c):
                steps.append((ev[0], ". ".join(lead)))
                lead, ev = [], ev[1:]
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
    if not steps and not att and NO_FILE.search(ask) and prev_route is None:
        steps = [("speech.asr" if re.search(r"\btranscri", ask, I) else "vision.vqa", ask)]      # the engine then asks for the file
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
            if p != "text.chat" and r == "text.chat" and LETTER.search(f"and {c}"):
                out.append((r, c))
                continue
            if p == "text.coding" and r == "text.summarization" and POINTS_BACK.search(c):
                out.append((r, c))                              # "write the function, then summarize it"
                continue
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
    new_picture = "imagegen.t2i" in routes and re.search(r"\b(?:re-?draw|draw|paint|sketch|new|into\s+an?)\b", ask, I)
    if first.startswith("vision.") and not new_picture and not {"vision.ocr_document", "text.chat", "speech.tts"} & set(routes) and (
            _search(MOTION, None, ask) is not None or re.search(rf"\b{MOVE_VERBS}\b", ask, I | re.VERBOSE)
            and re.search(r"\b(?:loop|seconds?|clip|video|gif|could\ (?:it|they|he|she)|picture|photo|drawing)\b", ask, I | re.VERBOSE)
            and not re.match(r"\W*(?:what|who|which|where|is|are|does|do|how|describe)\b", ask, I)):
        return [("video.i2v", ask)]
    if first == "vision.vqa" and routes and routes[0] == "video.i2v":
        return steps                                            # the clip is made from the photo itself
    if first.startswith("vision.") and routes == ["video.i2v"]:
        return steps
    if routes and routes[0] == first:
        return steps
    if first == "speech.asr" and VERBATIM.search(ask) and all(r == "text.chat" for r in routes):
        if not re.search(r"\btranslat|\b(?:reply|answer|respond)\b", ask, I) and not re.search(r"\bin [A-Z][a-z]+\b", ask):
            return [(first, ask)]
    if first == "speech.asr" and routes == ["speech.tts"] and re.search(r"\b(?:question|answer|reply|respond|asks?)\b", ask, I):
        return [(first, ask), ("text.chat", ask), *steps]
    if first == "speech.asr" and not steps:
        bare = len(ask.split()) < 3 or re.search(r"\b(?:again|same|another|next|part)\b", ask, I) and not IS_QUESTION.search(ask)
        return [(first, ask)] if bare else [(first, ask), ("text.chat", ask)]
    if first == "vision.vqa" and routes[:1] == ["text.chat"] and not re.search(
            r"\b(?:write|compose|draft|invent|story|poem|tale|recipe|post|make\ up|come\ up|caption|slogan|email|reply|translat\w+|haiku|ad)\b", steps[0][1], I | re.VERBOSE):
        steps = [(first, steps[0][1]), *steps[1:]]              # "explain what is in this photo"
        return steps
    if first == "vision.vqa" and routes[:1] == ["text.reasoning"] and re.search(r"\bhow many\b", ask, I) and not re.search(r"\d", ask):
        return [(first, steps[0][1]), *steps[1:]]
    if first == "vision.ocr_document" and routes[:1] == ["text.chat"] and VERBATIM.search(steps[0][1]) and not re.search(
            r"(?i:translat)|\bin [A-Z][a-z]+\b", ask):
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
