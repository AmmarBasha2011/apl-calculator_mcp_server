"""مولّد تلقائياً — مكتبة calculator_mcp_server لـ APL.

مكتبة main للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية main، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CALCULATOR_MCP_SERVER_FUNCS = {
    "مين_أضف": "main.add",
    "مين_بوير": "main.power",
    "مين_ديفيد": "main.divide",
    "مين_سوبتراكت": "main.subtract",
    "مين_مولتيبلي": "main.multiply",
    "مين_مين": "main.main",
}

CALCULATOR_MCP_SERVER_CONSTS = {
}

IMPORT_MODULES = ['main']
IMPORT_CHECK = r"(?<![\w.])(?:main)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CALCULATOR_MCP_SERVER_HELP = [
    "# calculator_mcp_server - مكتبة main للغة APL",
]

_CALCULATOR_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _calculator_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CALCULATOR_MCP_SERVER_CONSTS:
        return CALCULATOR_MCP_SERVER_CONSTS[word]
    if word in CALCULATOR_MCP_SERVER_FUNCS:
        return CALCULATOR_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CALCULATOR_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CALCULATOR_MCP_SERVER_TOKEN.sub(_calculator_mcp_server_replace, text)
