"""مولّد تلقائياً — مكتبة gh_pr_rev_md لـ APL.

مكتبة gh_pr_rev_md للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gh_pr_rev_md، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GH_PR_REV_MD_FUNCS = {
    "غ_بر_ريف_مد_إعداد_حمّل_إعداد": "gh_pr_rev_md.config.load_config",
    "غ_بر_ريف_مد_جيت_وتيلس_جيت_بارسينج_خطأ": "gh_pr_rev_md.git_utils.GitParsingError",
    "غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري": "gh_pr_rev_md.git_utils.GitRepository",
    "غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_بارس_ريموت_ورل": "gh_pr_rev_md.git_utils.GitRepository.parse_remote_url",
    "غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_جلب_ريبوسيتوري_معلومات": "gh_pr_rev_md.git_utils.GitRepository.get_repository_info",
    "غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_جلب_ريموت_ورل": "gh_pr_rev_md.git_utils.GitRepository.get_remote_url",
    "غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_جلب_كورينت_برانتش": "gh_pr_rev_md.git_utils.GitRepository.get_current_branch",
    "غ_بر_ريف_مد_جيت_وتيلس_ريموت_معلومات": "gh_pr_rev_md.git_utils.RemoteInfo",
    "غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_API_خطأ": "gh_pr_rev_md.github_client.GitHubAPIError",
    "غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_كلينت": "gh_pr_rev_md.github_client.GitHubClient",
    "غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_كلينت_جد_بر_حسب_برانتش": "gh_pr_rev_md.github_client.GitHubClient.find_pr_by_branch",
    "غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_كلينت_جلب_بر_ريفيو_كومينتس": "gh_pr_rev_md.github_client.GitHubClient.get_pr_review_comments",
    "غ_بر_ريف_مد_فورماتير_فورمات_تيميستامب": "gh_pr_rev_md.formatter.format_timestamp",
    "غ_بر_ريف_مد_فورماتير_فورمات_كومينتس_اس_ماركدون": "gh_pr_rev_md.formatter.format_comments_as_markdown",
    "غ_بر_ريف_مد_كلي_بارس_بر_ورل": "gh_pr_rev_md.cli.parse_pr_url",
    "غ_بر_ريف_مد_كلي_جلب_كورينت_برانتش_بر_ورل": "gh_pr_rev_md.cli.get_current_branch_pr_url",
    "غ_بر_ريف_مد_كلي_جلب_كورينت_برانتش_بر_ورل_سوبروسيس": "gh_pr_rev_md.cli.get_current_branch_pr_url_subprocess",
    "غ_بر_ريف_مد_كلي_جلب_كورينت_برانتش_بر_ورل_ناتيف": "gh_pr_rev_md.cli.get_current_branch_pr_url_native",
    "غ_بر_ريف_مد_كلي_جينيرات_فيلينام": "gh_pr_rev_md.cli.generate_filename",
}

GH_PR_REV_MD_CONSTS = {
    "غ_بر_ريف_مد_كلي_جيثوب_TOKEN_URL": "gh_pr_rev_md.cli.GITHUB_TOKEN_URL",
}

IMPORT_MODULES = ['gh_pr_rev_md', 'gh_pr_rev_md.cli', 'gh_pr_rev_md.config', 'gh_pr_rev_md.formatter', 'gh_pr_rev_md.git_utils', 'gh_pr_rev_md.github_client']
IMPORT_CHECK = r"(?<![\w.])(?:gh_pr_rev_md)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GH_PR_REV_MD_HELP = [
    "# gh_pr_rev_md - مكتبة gh_pr_rev_md للغة APL",
]

_GH_PR_REV_MD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gh_pr_rev_md_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GH_PR_REV_MD_CONSTS:
        return GH_PR_REV_MD_CONSTS[word]
    if word in GH_PR_REV_MD_FUNCS:
        return GH_PR_REV_MD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GH_PR_REV_MD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GH_PR_REV_MD_TOKEN.sub(_gh_pr_rev_md_replace, text)
