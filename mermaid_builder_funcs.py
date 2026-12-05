"""مولّد تلقائياً — مكتبة mermaid_builder لـ APL.

مكتبة mermaid_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mermaid_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MERMAID_BUILDER_FUNCS = {
    "ميرميد_بويلدير_تسلسل_دياجرام_ارو_نوع": "mermaid_builder.sequence_diagram.ArrowType",
    "ميرميد_بويلدير_تسلسل_دياجرام_اكتيفاتيون_نمط": "mermaid_builder.sequence_diagram.ActivationMode",
    "ميرميد_بويلدير_تسلسل_دياجرام_بارتيسيبانت": "mermaid_builder.sequence_diagram.Participant",
    "ميرميد_بويلدير_تسلسل_دياجرام_تسلسل_دياجرام": "mermaid_builder.sequence_diagram.SequenceDiagram",
    "ميرميد_بويلدير_تسلسل_دياجرام_تسلسل_دياجرام_أضف_بارتيسيبانت": "mermaid_builder.sequence_diagram.SequenceDiagram.add_participant",
    "ميرميد_بويلدير_تسلسل_دياجرام_تسلسل_دياجرام_أضف_ميساج": "mermaid_builder.sequence_diagram.SequenceDiagram.add_message",
    "ميرميد_بويلدير_تسلسل_دياجرام_تسلسل_دياجرام_أضف_ميساج_بيتوين": "mermaid_builder.sequence_diagram.SequenceDiagram.add_message_between",
    "ميرميد_بويلدير_تسلسل_دياجرام_تسلسل_دياجرام_أضف_نوت": "mermaid_builder.sequence_diagram.SequenceDiagram.add_note",
    "ميرميد_بويلدير_تسلسل_دياجرام_ميساج": "mermaid_builder.sequence_diagram.Message",
    "ميرميد_بويلدير_تسلسل_دياجرام_نوت": "mermaid_builder.sequence_diagram.Note",
    "ميرميد_بويلدير_تسلسل_دياجرام_نوت_بوسيتيون": "mermaid_builder.sequence_diagram.NotePosition",
    "ميرميد_بويلدير_فلوتشارت_تشارت": "mermaid_builder.flowchart.Chart",
    "ميرميد_بويلدير_فلوتشارت_تشارت_أضف_سوبجراف": "mermaid_builder.flowchart.Chart.add_subgraph",
    "ميرميد_بويلدير_فلوتشارت_تشارت_أضف_كلاس_ديف": "mermaid_builder.flowchart.Chart.add_class_def",
    "ميرميد_بويلدير_فلوتشارت_تشارت_أضف_لينك": "mermaid_builder.flowchart.Chart.add_link",
    "ميرميد_بويلدير_فلوتشارت_تشارت_أضف_لينك_بيتوين": "mermaid_builder.flowchart.Chart.add_link_between",
    "ميرميد_بويلدير_فلوتشارت_تشارت_أضف_لينك_ستيل": "mermaid_builder.flowchart.Chart.add_link_style",
    "ميرميد_بويلدير_فلوتشارت_تشارت_أضف_نود": "mermaid_builder.flowchart.Chart.add_node",
    "ميرميد_بويلدير_فلوتشارت_تشارت_أضف_نوديس": "mermaid_builder.flowchart.Chart.add_nodes",
    "ميرميد_بويلدير_فلوتشارت_تشارت_اتاتش_كلاس": "mermaid_builder.flowchart.Chart.attach_class",
    "ميرميد_بويلدير_فلوتشارت_تشارت_برينت": "mermaid_builder.flowchart.Chart.print",
    "ميرميد_بويلدير_فلوتشارت_تشارت_برينت_بودي": "mermaid_builder.flowchart.Chart.print_body",
    "ميرميد_بويلدير_فلوتشارت_تشارت_دير": "mermaid_builder.flowchart.ChartDir",
    "ميرميد_بويلدير_فلوتشارت_سوبجراف": "mermaid_builder.flowchart.Subgraph",
    "ميرميد_بويلدير_فلوتشارت_سوبجراف_برينت": "mermaid_builder.flowchart.Subgraph.print",
    "ميرميد_بويلدير_فلوتشارت_سوبجراف_جلب_يد": "mermaid_builder.flowchart.Subgraph.get_id",
    "ميرميد_بويلدير_فلوتشارت_كلاس_اتاتشمينت": "mermaid_builder.flowchart.ClassAttachment",
    "ميرميد_بويلدير_فلوتشارت_كلاس_ديف": "mermaid_builder.flowchart.ClassDef",
    "ميرميد_بويلدير_فلوتشارت_لينك": "mermaid_builder.flowchart.Link",
    "ميرميد_بويلدير_فلوتشارت_لينك_برينت_ستيل": "mermaid_builder.flowchart.Link.print_style",
    "ميرميد_بويلدير_فلوتشارت_لينك_ستيل": "mermaid_builder.flowchart.LinkStyle",
    "ميرميد_بويلدير_فلوتشارت_لينك_نوع": "mermaid_builder.flowchart.LinkType",
    "ميرميد_بويلدير_فلوتشارت_نود": "mermaid_builder.flowchart.Node",
    "ميرميد_بويلدير_فلوتشارت_نود_جلب_يد": "mermaid_builder.flowchart.Node.get_id",
    "ميرميد_بويلدير_فلوتشارت_نود_ستيل": "mermaid_builder.flowchart.NodeStyle",
    "ميرميد_بويلدير_فلوتشارت_نود_شاب": "mermaid_builder.flowchart.NodeShape",
    "ميرميد_بويلدير_فلوتشارت_نود_شاب_وراب": "mermaid_builder.flowchart.NodeShape.wrap",
}

MERMAID_BUILDER_CONSTS = {
}

IMPORT_MODULES = ['mermaid_builder', 'mermaid_builder.flowchart', 'mermaid_builder.sequence_diagram']
IMPORT_CHECK = r"(?<![\w.])(?:mermaid_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MERMAID_BUILDER_HELP = [
    "# mermaid_builder - مكتبة mermaid_builder للغة APL",
]

_MERMAID_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mermaid_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MERMAID_BUILDER_CONSTS:
        return MERMAID_BUILDER_CONSTS[word]
    if word in MERMAID_BUILDER_FUNCS:
        return MERMAID_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MERMAID_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MERMAID_BUILDER_TOKEN.sub(_mermaid_builder_replace, text)
