import os
from pprint import pformat

from extras.models import Dashboard

username = os.environ["NETBOX_DASHBOARD_USER"]
dashboard = Dashboard.objects.get(user__username=username)
widgets = []
for item in dashboard.layout:
    config = dashboard.config[str(item["id"])]
    widgets.append({
        "widget": config["class"],
        "width": item["w"],
        "height": item["h"],
        "x": item.get("x"),
        "y": item.get("y"),
        "title": config.get("title"),
        "color": config.get("color"),
        "config": config.get("config", {}),
    })
if not widgets:
    raise SystemExit("The selected dashboard is empty.")
print("DEFAULT_DASHBOARD = " + pformat(widgets, sort_dicts=False, width=100))
