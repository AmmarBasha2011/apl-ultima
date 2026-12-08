"""مولّد تلقائياً — مكتبة ultima لـ APL.

مكتبة ultima للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ultima، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ULTIMA_FUNCS = {
    "ولتيما_ارجس_ارجس": "ultima.args.Args",
    "ولتيما_ارجس_ارجس_كانونيز": "ultima.args.Args.canonize",
    "ولتيما_باكيند_باكيند": "ultima.backend.Backend",
    "ولتيما_باكيند_باكيند_بارس_ن_وركيرس": "ultima.backend.Backend.parse_n_workers",
    "ولتيما_باكيند_باكيند_ديسيرياليز": "ultima.backend.Backend.deserialize",
    "ولتيما_باكيند_باكيند_سيرياليز": "ultima.backend.Backend.serialize",
    "ولتيما_باكيند_باكيند_شوتدون": "ultima.backend.Backend.shutdown",
    "ولتيما_باكيند_ثريدينج_باكيند": "ultima.backend.ThreadingBackend",
    "ولتيما_باكيند_ثريدينج_باكيند_بارس_ن_وركيرس": "ultima.backend.ThreadingBackend.parse_n_workers",
    "ولتيما_باكيند_جلب_باكيند": "ultima.backend.get_backend",
    "ولتيما_باكيند_مولتيبروسيسينج_باكيند": "ultima.backend.MultiprocessingBackend",
    "ولتيما_باكيند_مولتيبروسيسينج_باكيند_بارس_ن_وركيرس": "ultima.backend.MultiprocessingBackend.parse_n_workers",
    "ولتيما_باكيند_مولتيبروسيسينج_باكيند_ديسيرياليز": "ultima.backend.MultiprocessingBackend.deserialize",
    "ولتيما_باكيند_مولتيبروسيسينج_باكيند_سيرياليز": "ultima.backend.MultiprocessingBackend.serialize",
    "ولتيما_باكيند_مولتيبروسيسينج_باكيند_شوتدون": "ultima.backend.MultiprocessingBackend.shutdown",
    "ولتيما_باكيند_مولتيبروسيسينج_سباون_باكيند": "ultima.backend.MultiprocessingSpawnBackend",
    "ولتيما_باكيند_مولتيبروسيسينج_فورك_باكيند": "ultima.backend.MultiprocessingForkBackend",
    "ولتيما_باكيند_مولتيبروسيسينج_فوركسيرفير_باكيند": "ultima.backend.MultiprocessingForkserverBackend",
    "ولتيما_باكيند_ينلين_باكيند": "ultima.backend.InlineBackend",
    "ولتيما_باكيند_ينلين_باكيند_بارس_ن_وركيرس": "ultima.backend.InlineBackend.parse_n_workers",
    "ولتيما_بفر_بوفيريد_فوتور_ريسولفير": "ultima.bfr.BufferedFutureResolver",
    "ولتيما_بفر_بوفيريد_فوتور_ريسولفير_تيرمينات": "ultima.bfr.BufferedFutureResolver.terminate",
    "ولتيما_بفر_بوفيريد_فوتور_ريسولفير_لوجير": "ultima.bfr.BufferedFutureResolver.logger",
    "ولتيما_بفر_كيد_فوتور": "ultima.bfr.KeyedFuture",
    "ولتيما_وتيلس_باتشيس": "ultima.utils.batches",
    "ولتيما_وتيلس_تزامن_كاونتير": "ultima.utils.SyncCounter",
    "ولتيما_وتيلس_تزامن_كاونتير_جلب_التالي_قيمة": "ultima.utils.SyncCounter.get_next_value",
    "ولتيما_وتيلس_كلاس_لوجير": "ultima.utils.class_logger",
    "ولتيما_وركفورك_وركفورك": "ultima.workforce.Workforce",
    "ولتيما_وركفورك_وركفورك_دو_واحد": "ultima.workforce.Workforce.do_one",
    "ولتيما_وركفورك_وركفورك_سوبميت": "ultima.workforce.Workforce.submit",
    "ولتيما_وركفورك_وركفورك_شوتدون": "ultima.workforce.Workforce.shutdown",
    "ولتيما_وركفورك_وركفورك_طبّق": "ultima.workforce.Workforce.map",
    "ولتيما_وركفورك_وركفورك_لوجير": "ultima.workforce.Workforce.logger",
    "ولتيما_وركفورك_ولتيماب": "ultima.workforce.ultimap",
    "ولتيما_ينلين_ينلين_فوتور": "ultima.inline.InlineFuture",
    "ولتيما_ينلين_ينلين_فوتور_نتيجة": "ultima.inline.InlineFuture.result",
    "ولتيما_ينلين_ينلين_يكسيكوتور": "ultima.inline.InlineExecutor",
    "ولتيما_ينلين_ينلين_يكسيكوتور_سوبميت": "ultima.inline.InlineExecutor.submit",
}

ULTIMA_CONSTS = {
    "ولتيما_باكيند_ثريدينج_باكيند_NAME": "ultima.backend.ThreadingBackend.NAME",
    "ولتيما_باكيند_مولتيبروسيسينج_باكيند_NAME": "ultima.backend.MultiprocessingBackend.NAME",
    "ولتيما_باكيند_مولتيبروسيسينج_سباون_باكيند_NAME": "ultima.backend.MultiprocessingSpawnBackend.NAME",
    "ولتيما_باكيند_مولتيبروسيسينج_سباون_باكيند_كونتيكست": "ultima.backend.MultiprocessingSpawnBackend.CONTEXT",
    "ولتيما_باكيند_مولتيبروسيسينج_فورك_باكيند_NAME": "ultima.backend.MultiprocessingForkBackend.NAME",
    "ولتيما_باكيند_مولتيبروسيسينج_فورك_باكيند_كونتيكست": "ultima.backend.MultiprocessingForkBackend.CONTEXT",
    "ولتيما_باكيند_مولتيبروسيسينج_فوركسيرفير_باكيند_NAME": "ultima.backend.MultiprocessingForkserverBackend.NAME",
    "ولتيما_باكيند_مولتيبروسيسينج_فوركسيرفير_باكيند_كونتيكست": "ultima.backend.MultiprocessingForkserverBackend.CONTEXT",
    "ولتيما_باكيند_ينلين_باكيند_NAME": "ultima.backend.InlineBackend.NAME",
    "ولتيما_بفر_بوفيريد_فوتور_ريسولفير_SYNC_مهلة": "ultima.bfr.BufferedFutureResolver.SYNC_TIMEOUT",
}

IMPORT_MODULES = ['ultima', 'ultima.args', 'ultima.backend', 'ultima.bfr', 'ultima.inline', 'ultima.utils', 'ultima.workforce']
IMPORT_CHECK = r"(?<![\w.])(?:ultima)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ULTIMA_HELP = [
    "# ultima - مكتبة ultima للغة APL",
]

_ULTIMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ultima_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ULTIMA_CONSTS:
        return ULTIMA_CONSTS[word]
    if word in ULTIMA_FUNCS:
        return ULTIMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ULTIMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ULTIMA_TOKEN.sub(_ultima_replace, text)
