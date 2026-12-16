import os
from copy import deepcopy

from django.db import transaction
from extras.models import Dashboard

APPLY = os.environ.get("NETBOX_DASHBOARD_APPLY") == "1"
LAYOUT = [('netbox_quick_search.QuickIPSearchWidget', 'Quick IP Search', (0, 0, 12, 2), (0, 0, 12, 4)),
 ('netbox_quick_search.QuickPrefixSearchWidget', 'Prefix Search', (0, 2, 6, 2), (0, 4, 6, 4)),
 ('netbox_quick_search.QuickDeviceSearchWidget', 'Device Search', (6, 2, 6, 2), (6, 4, 6, 4)),
 ('extras.ObjectListWidget', os.environ.get('NETBOX_DASHBOARD_SITES_TITLE', 'Sites'), (0, 4, 12, 4), (0, 8, 12, 4)),
 ('extras.ObjectCountsWidget', 'Organization', (0, 8, 4, 2), (0, 12, 4, 2)),
 ('extras.ObjectCountsWidget', 'IPAM', (4, 8, 4, 2), (4, 12, 4, 2)),
 ('extras.BookmarksWidget', 'Bookmarks', (8, 8, 4, 4), (8, 12, 4, 4)),
 ('extras.ObjectCountsWidget', 'DCIM', (0, 10, 4, 2), (0, 14, 4, 2)),
 ('extras.ObjectCountsWidget', 'Virtualization', (4, 10, 4, 2), (4, 14, 4, 2)),
 ('extras.ObjectListWidget', 'Change Log', (0, 12, 12, 3), (0, 16, 12, 3))]


def resized_layout(layout, config):
    if len(layout) != len(LAYOUT):
        return None
    remaining = {(cls, title, *old): new for cls, title, old, new in LAYOUT}
    updated = deepcopy(layout)
    for item in updated:
        widget = config.get(str(item.get("id")), {})
        key = (widget.get("class"), widget.get("title"),
               item.get("x"), item.get("y"), item.get("w"), item.get("h"))
        new = remaining.pop(key, None)
        if new is None:
            return None
        item.update(zip(("x", "y", "w", "h"), new))
    return updated if not remaining else None


matched = skipped = 0
with transaction.atomic():
    dashboards = Dashboard.objects.filter(user__is_active=True).order_by("pk")
    if APPLY:
        dashboards = dashboards.select_for_update()
    for dashboard in dashboards:
        updated = resized_layout(dashboard.layout, dashboard.config)
        if updated is None:
            skipped += 1
            continue
        matched += 1
        if APPLY:
            dashboard.layout = updated
            dashboard.save(update_fields=["layout"])
print(f"{'Updated' if APPLY else 'Would update'}: {matched}; skipped: {skipped}")
