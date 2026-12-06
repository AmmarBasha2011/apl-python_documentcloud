"""مولّد تلقائياً — مكتبة python_documentcloud لـ APL.

مكتبة documentcloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية documentcloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_DOCUMENTCLOUD_FUNCS = {
    "دوكومينتكلاود_أساس_API_ريسولتس": "documentcloud.base.APIResults",
    "دوكومينتكلاود_أساس_API_ضبط": "documentcloud.base.APISet",
    "دوكومينتكلاود_أساس_API_ضبط_أضف": "documentcloud.base.APISet.add",
    "دوكومينتكلاود_أساس_API_ضبط_ألحق": "documentcloud.base.APISet.append",
    "دوكومينتكلاود_أساس_API_ضبط_مدّد": "documentcloud.base.APISet.extend",
    "دوكومينتكلاود_أساس_أساس_API_كلينت": "documentcloud.base.BaseAPIClient",
    "دوكومينتكلاود_أساس_أساس_API_كلينت_احذف": "documentcloud.base.BaseAPIClient.delete",
    "دوكومينتكلاود_أساس_أساس_API_كلينت_جلب": "documentcloud.base.BaseAPIClient.get",
    "دوكومينتكلاود_أساس_أساس_API_كلينت_قائمة": "documentcloud.base.BaseAPIClient.list",
    "دوكومينتكلاود_أساس_أساس_API_كلينت_كل": "documentcloud.base.BaseAPIClient.all",
    "دوكومينتكلاود_أساس_أساس_API_وبجيكت": "documentcloud.base.BaseAPIObject",
    "دوكومينتكلاود_أساس_أساس_API_وبجيكت_احذف": "documentcloud.base.BaseAPIObject.delete",
    "دوكومينتكلاود_أساس_أساس_API_وبجيكت_بوت": "documentcloud.base.BaseAPIObject.put",
    "دوكومينتكلاود_أساس_أساس_API_وبجيكت_ساف": "documentcloud.base.BaseAPIObject.save",
    "دوكومينتكلاود_أساس_تشيلد_API_كلينت": "documentcloud.base.ChildAPIClient",
    "دوكومينتكلاود_أساس_تشيلد_API_كلينت_قائمة": "documentcloud.base.ChildAPIClient.list",
    "دوكومينتكلاود_ادون_أساس_أضف_عند": "documentcloud.addon.BaseAddOn",
    "دوكومينتكلاود_ادون_أساس_أضف_عند_سيند_ميل": "documentcloud.addon.BaseAddOn.send_mail",
    "دوكومينتكلاود_ادون_أضف_عند": "documentcloud.addon.AddOn",
    "دوكومينتكلاود_ادون_أضف_عند_تشارج_كريديتس": "documentcloud.addon.AddOn.charge_credits",
    "دوكومينتكلاود_ادون_أضف_عند_جلب_دوكومينت_عدد": "documentcloud.addon.AddOn.get_document_count",
    "دوكومينتكلاود_ادون_أضف_عند_جلب_دوكومينتس": "documentcloud.addon.AddOn.get_documents",
    "دوكومينتكلاود_ادون_أضف_عند_حمّل_شغّل_بيانات": "documentcloud.addon.AddOn.load_run_data",
    "دوكومينتكلاود_ادون_أضف_عند_حمّل_يفينت_بيانات": "documentcloud.addon.AddOn.load_event_data",
    "دوكومينتكلاود_ادون_أضف_عند_ستور_شغّل_بيانات": "documentcloud.addon.AddOn.store_run_data",
    "دوكومينتكلاود_ادون_أضف_عند_ستور_يفينت_بيانات": "documentcloud.addon.AddOn.store_event_data",
    "دوكومينتكلاود_ادون_أضف_عند_ضبط_بروجريس": "documentcloud.addon.AddOn.set_progress",
    "دوكومينتكلاود_ادون_أضف_عند_ضبط_ميساج": "documentcloud.addon.AddOn.set_message",
    "دوكومينتكلاود_ادون_أضف_عند_وبلود_ملف": "documentcloud.addon.AddOn.upload_file",
    "دوكومينتكلاود_ادون_سوفت_وقت_اوت_أضف_عند": "documentcloud.addon.SoftTimeOutAddOn",
    "دوكومينتكلاود_ادون_سوفت_وقت_اوت_أضف_عند_جلب_دوكومينتس": "documentcloud.addon.SoftTimeOutAddOn.get_documents",
    "دوكومينتكلاود_ادون_سوفت_وقت_اوت_أضف_عند_ريرون_ادون": "documentcloud.addon.SoftTimeOutAddOn.rerun_addon",
    "دوكومينتكلاود_ادون_سوفت_وقت_اوت_أضف_عند_سوفت_مهلة": "documentcloud.addon.SoftTimeOutAddOn.soft_timeout",
    "دوكومينتكلاود_ادون_سوفت_وقت_اوت_أضف_عند_كلينوب": "documentcloud.addon.SoftTimeOutAddOn.cleanup",
    "دوكومينتكلاود_ادون_كرون_أضف_عند": "documentcloud.addon.CronAddOn",
    "دوكومينتكلاود_انوتاتيونس_انوتاتيون": "documentcloud.annotations.Annotation",
    "دوكومينتكلاود_انوتاتيونس_انوتاتيون_كلينت": "documentcloud.annotations.AnnotationClient",
    "دوكومينتكلاود_انوتاتيونس_انوتاتيون_كلينت_إنشاء": "documentcloud.annotations.AnnotationClient.create",
    "دوكومينتكلاود_انوتاتيونس_لوكاتيون": "documentcloud.annotations.Location",
    "دوكومينتكلاود_بروجيكتس_بروجيكت": "documentcloud.projects.Project",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_أضف_دوكومينتس": "documentcloud.projects.Project.add_documents",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_امسح_دوكومينتس": "documentcloud.projects.Project.clear_documents",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_جلب_دوكومينت": "documentcloud.projects.Project.get_document",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_ساف": "documentcloud.projects.Project.save",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_كلينت": "documentcloud.projects.ProjectClient",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_كلينت_إنشاء": "documentcloud.projects.ProjectClient.create",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_كلينت_جلب": "documentcloud.projects.ProjectClient.get",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_كلينت_جلب_حسب_تيتل": "documentcloud.projects.ProjectClient.get_by_title",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_كلينت_جلب_حسب_يد": "documentcloud.projects.ProjectClient.get_by_id",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_كلينت_جلب_ور_إنشاء_حسب_تيتل": "documentcloud.projects.ProjectClient.get_or_create_by_title",
    "دوكومينتكلاود_بروجيكتس_بروجيكت_كلينت_كل": "documentcloud.projects.ProjectClient.all",
    "دوكومينتكلاود_تولبوكس_جراوبير": "documentcloud.toolbox.grouper",
    "دوكومينتكلاود_تولبوكس_جلب_يد": "documentcloud.toolbox.get_id",
    "دوكومينتكلاود_تولبوكس_ريكويستس_إعادة_محاولة_سيسيون": "documentcloud.toolbox.requests_retry_session",
    "دوكومينتكلاود_تولبوكس_ميرج_ديكتس": "documentcloud.toolbox.merge_dicts",
    "دوكومينتكلاود_تولبوكس_هل_ورل": "documentcloud.toolbox.is_url",
    "دوكومينتكلاود_دوكومينتس_دوكومينت": "documentcloud.documents.Document",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_بروسيس": "documentcloud.documents.Document.process",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_باج_بوسيتيون_جسون_ورل": "documentcloud.documents.Document.get_page_position_json_url",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_باج_نص_ورل": "documentcloud.documents.Document.get_page_text_url",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_بدف_ورل": "documentcloud.documents.Document.get_pdf_url",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_جسون_نص_ورل": "documentcloud.documents.Document.get_json_text_url",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_فول_نص_ورل": "documentcloud.documents.Document.get_full_text_url",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_يرورس": "documentcloud.documents.Document.get_errors",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_يماج_ورل": "documentcloud.documents.Document.get_image_url",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_جلب_يماج_ورل_قائمة": "documentcloud.documents.Document.get_image_url_list",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_كلينت": "documentcloud.documents.DocumentClient",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_كلينت_اسيت_جلب": "documentcloud.documents.DocumentClient.asset_get",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_كلينت_سيرتش": "documentcloud.documents.DocumentClient.search",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_كلينت_قائمة": "documentcloud.documents.DocumentClient.list",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_كلينت_وبلود": "documentcloud.documents.DocumentClient.upload",
    "دوكومينتكلاود_دوكومينتس_دوكومينت_كلينت_وبلود_ديريكتوري": "documentcloud.documents.DocumentClient.upload_directory",
    "دوكومينتكلاود_دوكومينتس_مينتيون": "documentcloud.documents.Mention",
    "دوكومينتكلاود_سيكتيونس_سيكتيون": "documentcloud.sections.Section",
    "دوكومينتكلاود_سيكتيونس_سيكتيون_كلينت": "documentcloud.sections.SectionClient",
    "دوكومينتكلاود_سيكتيونس_سيكتيون_كلينت_إنشاء": "documentcloud.sections.SectionClient.create",
    "دوكومينتكلاود_كلينت_دوكومينت_كلاود": "documentcloud.client.DocumentCloud",
    "دوكومينتكلاود_كلينت_دوكومينت_كلاود_ريكويست": "documentcloud.client.DocumentCloud.request",
    "دوكومينتكلاود_ورجانيزاتيونس_ورجانيزاتيون": "documentcloud.organizations.Organization",
    "دوكومينتكلاود_ورجانيزاتيونس_ورجانيزاتيون_كلينت": "documentcloud.organizations.OrganizationClient",
    "دوكومينتكلاود_وسيرس_وسير": "documentcloud.users.User",
    "دوكومينتكلاود_وسيرس_وسير_كلينت": "documentcloud.users.UserClient",
}

PYTHON_DOCUMENTCLOUD_CONSTS = {
    "دوكومينتكلاود_بروجيكتس_BULK_LIMIT": "documentcloud.projects.BULK_LIMIT",
    "دوكومينتكلاود_بروجيكتس_PER_PAGE_MAX": "documentcloud.projects.PER_PAGE_MAX",
    "دوكومينتكلاود_دوكومينتس_BULK_LIMIT": "documentcloud.documents.BULK_LIMIT",
    "دوكومينتكلاود_دوكومينتس_افتراضي_USER_AGENT": "documentcloud.documents.DEFAULT_USER_AGENT",
    "دوكومينتكلاود_كونستانتس_AUTH_URI": "documentcloud.constants.AUTH_URI",
    "دوكومينتكلاود_كونستانتس_BASE_URI": "documentcloud.constants.BASE_URI",
    "دوكومينتكلاود_كونستانتس_BULK_LIMIT": "documentcloud.constants.BULK_LIMIT",
    "دوكومينتكلاود_كونستانتس_PER_PAGE_MAX": "documentcloud.constants.PER_PAGE_MAX",
    "دوكومينتكلاود_كونستانتس_RATE_LIMIT": "documentcloud.constants.RATE_LIMIT",
    "دوكومينتكلاود_كونستانتس_RATE_بيريود": "documentcloud.constants.RATE_PERIOD",
    "دوكومينتكلاود_كونستانتس_مهلة": "documentcloud.constants.TIMEOUT",
}

IMPORT_MODULES = ['documentcloud', 'documentcloud.addon', 'documentcloud.annotations', 'documentcloud.base', 'documentcloud.client', 'documentcloud.constants', 'documentcloud.documents', 'documentcloud.organizations', 'documentcloud.projects', 'documentcloud.sections', 'documentcloud.toolbox', 'documentcloud.users']
IMPORT_CHECK = r"(?<![\w.])(?:documentcloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_DOCUMENTCLOUD_HELP = [
    "# python_documentcloud - مكتبة documentcloud للغة APL",
]

_PYTHON_DOCUMENTCLOUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_documentcloud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_DOCUMENTCLOUD_CONSTS:
        return PYTHON_DOCUMENTCLOUD_CONSTS[word]
    if word in PYTHON_DOCUMENTCLOUD_FUNCS:
        return PYTHON_DOCUMENTCLOUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_DOCUMENTCLOUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_DOCUMENTCLOUD_TOKEN.sub(_python_documentcloud_replace, text)
