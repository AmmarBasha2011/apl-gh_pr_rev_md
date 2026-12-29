Last updated: 2026-12-08

# مكتبة gh_pr_rev_md للغة APL

مكتبة gh_pr_rev_md للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gh_pr_rev_md`.

## التثبيت

```
عمار مكتبة تحميل gh_pr_rev_md
```

أو من داخل مشروعك:

```apl
استورد gh_pr_rev_md
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gh_pr_rev_md`، فلازم تكون متسطبة:

```
pip install gh-pr-rev-md
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 19، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `غ_بر_ريف_مد_إعداد_حمّل_إعداد` | `gh_pr_rev_md.config.load_config` | دالة |
| `غ_بر_ريف_مد_جيت_وتيلس_جيت_بارسينج_خطأ` | `gh_pr_rev_md.git_utils.GitParsingError` | دالة |
| `غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري` | `gh_pr_rev_md.git_utils.GitRepository` | دالة |
| `غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_بارس_ريموت_ورل` | `gh_pr_rev_md.git_utils.GitRepository.parse_remote_url` | دالة |
| `غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_جلب_ريبوسيتوري_معلومات` | `gh_pr_rev_md.git_utils.GitRepository.get_repository_info` | دالة |
| `غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_جلب_ريموت_ورل` | `gh_pr_rev_md.git_utils.GitRepository.get_remote_url` | دالة |
| `غ_بر_ريف_مد_جيت_وتيلس_جيت_ريبوسيتوري_جلب_كورينت_برانتش` | `gh_pr_rev_md.git_utils.GitRepository.get_current_branch` | دالة |
| `غ_بر_ريف_مد_جيت_وتيلس_ريموت_معلومات` | `gh_pr_rev_md.git_utils.RemoteInfo` | دالة |
| `غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_API_خطأ` | `gh_pr_rev_md.github_client.GitHubAPIError` | دالة |
| `غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_كلينت` | `gh_pr_rev_md.github_client.GitHubClient` | دالة |
| `غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_كلينت_جد_بر_حسب_برانتش` | `gh_pr_rev_md.github_client.GitHubClient.find_pr_by_branch` | دالة |
| `غ_بر_ريف_مد_جيثوب_كلينت_جيت_هوب_كلينت_جلب_بر_ريفيو_كومينتس` | `gh_pr_rev_md.github_client.GitHubClient.get_pr_review_comments` | دالة |
| `غ_بر_ريف_مد_فورماتير_فورمات_تيميستامب` | `gh_pr_rev_md.formatter.format_timestamp` | دالة |
| `غ_بر_ريف_مد_فورماتير_فورمات_كومينتس_اس_ماركدون` | `gh_pr_rev_md.formatter.format_comments_as_markdown` | دالة |
| `غ_بر_ريف_مد_كلي_بارس_بر_ورل` | `gh_pr_rev_md.cli.parse_pr_url` | دالة |
| `غ_بر_ريف_مد_كلي_جلب_كورينت_برانتش_بر_ورل` | `gh_pr_rev_md.cli.get_current_branch_pr_url` | دالة |
| `غ_بر_ريف_مد_كلي_جلب_كورينت_برانتش_بر_ورل_سوبروسيس` | `gh_pr_rev_md.cli.get_current_branch_pr_url_subprocess` | دالة |
| `غ_بر_ريف_مد_كلي_جلب_كورينت_برانتش_بر_ورل_ناتيف` | `gh_pr_rev_md.cli.get_current_branch_pr_url_native` | دالة |
| `غ_بر_ريف_مد_كلي_جينيرات_فيلينام` | `gh_pr_rev_md.cli.generate_filename` | دالة |
| `غ_بر_ريف_مد_كلي_جيثوب_TOKEN_URL` | `gh_pr_rev_md.cli.GITHUB_TOKEN_URL` | ثابت |
