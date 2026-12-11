# Copyright (c) 2026, thinkNXG and contributors
# For license information, please see license.txt

"""thinkNXG product names and links used by thinkNXG Insights.

Keep user-facing names and URLs here instead of hardcoding them. The frontend
keeps its copy in `frontend/src2/branding.ts`.
"""

PRODUCT_NAME = "thinkNXG Insights"
CLOUD_NAME = "thinkNXG Cloud"
CLOUD_URL = "https://thinknxgcloud.com"
WEBSITE_URL = "https://thinknxg.com"
PRODUCT_URL = "https://thinknxg.com/insights"
SUPPORT_URL = "https://thinknxg.com/thinkdesk"
FORUM_URL = "https://discuss.thinknxg.com"
REPOSITORY_URL = "https://github.com/thinknxg/thinkNXG-Insights"

# docs.thinknxg.com has no Insights space yet, so docs links go to the product
# page. Pages with no thinkNXG equivalent keep their upstream address.
DOCS_URL = PRODUCT_URL
MIGRATION_GUIDE_URL = "https://docs.frappe.io/insights/articles/migrate-from-v2-to-v3"


def get_cloud_site_dashboard_url(site: str) -> str:
    return f"{CLOUD_URL}/dashboard/sites/{site}"


def get_advisories_url(org_name: str) -> str:
    """Security advisories of the Insights repository the site's release came from."""
    if (org_name or "").lower() == "thinknxg":
        return f"{REPOSITORY_URL}/security/advisories"
    return f"https://github.com/{org_name}/insights/security/advisories"
