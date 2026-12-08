"""مولّد تلقائياً — مكتبة hatch_regex_commit لـ APL.

مكتبة hatch_regex_commit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hatch_regex_commit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HATCH_REGEX_COMMIT_FUNCS = {
    "هاتش_ريجيكس_كوميت_جيت_جيت": "hatch_regex_commit.git.Git",
    "هاتش_ريجيكس_كوميت_جيت_جيت_أضف_مسار": "hatch_regex_commit.git.Git.add_path",
    "هاتش_ريجيكس_كوميت_جيت_جيت_اسيرت_نونديرتي": "hatch_regex_commit.git.Git.assert_nondirty",
    "هاتش_ريجيكس_كوميت_جيت_جيت_تاج": "hatch_regex_commit.git.Git.tag",
    "هاتش_ريجيكس_كوميت_جيت_جيت_كوميت": "hatch_regex_commit.git.Git.commit",
    "هاتش_ريجيكس_كوميت_جيت_جيت_لاتيست_تاج_معلومات": "hatch_regex_commit.git.Git.latest_tag_info",
    "هاتش_ريجيكس_كوميت_جيت_جيت_هل_وسابل": "hatch_regex_commit.git.Git.is_usable",
    "هاتش_ريجيكس_كوميت_فيرسيون_ساورك_ريجيكس_كوميت_ساورك": "hatch_regex_commit.version_source.RegexCommitSource",
    "هاتش_ريجيكس_كوميت_فيرسيون_ساورك_ريجيكس_كوميت_ساورك_ضبط_فيرسيون": "hatch_regex_commit.version_source.RegexCommitSource.set_version",
    "هاتش_ريجيكس_كوميت_هوكس_هاتش_ريجيستير_فيرسيون_ساورك": "hatch_regex_commit.hooks.hatch_register_version_source",
    "هاتش_ريجيكس_كوميت_يكسيبتيونس_جيت_نوت_افيلابل_استثناء": "hatch_regex_commit.exceptions.GitNotAvailableException",
    "هاتش_ريجيكس_كوميت_يكسيبتيونس_هاتش_ريجيكس_كوميت_استثناء": "hatch_regex_commit.exceptions.HatchRegexCommitException",
    "هاتش_ريجيكس_كوميت_يكسيبتيونس_وركينج_ديريكتوري_هل_ديرتي_استثناء": "hatch_regex_commit.exceptions.WorkingDirectoryIsDirtyException",
}

HATCH_REGEX_COMMIT_CONSTS = {
    "هاتش_ريجيكس_كوميت_فيرسيون_ساورك_ريجيكس_كوميت_ساورك_بلوجين_NAME": "hatch_regex_commit.version_source.RegexCommitSource.PLUGIN_NAME",
}

IMPORT_MODULES = ['hatch_regex_commit', 'hatch_regex_commit.exceptions', 'hatch_regex_commit.git', 'hatch_regex_commit.hooks', 'hatch_regex_commit.version_source']
IMPORT_CHECK = r"(?<![\w.])(?:hatch_regex_commit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HATCH_REGEX_COMMIT_HELP = [
    "# hatch_regex_commit - مكتبة hatch_regex_commit للغة APL",
]

_HATCH_REGEX_COMMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hatch_regex_commit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HATCH_REGEX_COMMIT_CONSTS:
        return HATCH_REGEX_COMMIT_CONSTS[word]
    if word in HATCH_REGEX_COMMIT_FUNCS:
        return HATCH_REGEX_COMMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HATCH_REGEX_COMMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HATCH_REGEX_COMMIT_TOKEN.sub(_hatch_regex_commit_replace, text)
