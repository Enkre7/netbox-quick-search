from django.template.loader import render_to_string
from django.urls import reverse
from extras.dashboard.widgets import DashboardWidget, register_widget


class QuickSearchWidget(DashboardWidget):
    kind = None
    permission = None
    placeholder = None
    height = 4

    def render(self, request):
        if not request.user.is_authenticated or not request.user.has_perm(self.permission):
            return render_to_string(
                "netbox_quick_search/unavailable.html", request=request
            )
        return render_to_string(
            "netbox_quick_search/widget.html",
            {
                "widget_id": self.id,
                "placeholder": self.placeholder,
                "search_url": reverse(
                    "plugins:netbox_quick_search:search", args=[self.kind]
                ),
            },
            request=request,
        )


@register_widget
class QuickIPSearchWidget(QuickSearchWidget):
    default_title = "Quick IP Search"
    description = "Search IP addresses by IP, DNS name, description or CIDR"
    kind = "ip"
    permission = "ipam.view_ipaddress"
    placeholder = "IP address, DNS name, description or CIDR..."
    width = 12


@register_widget
class QuickPrefixSearchWidget(QuickSearchWidget):
    default_title = "Prefix Search"
    description = "Search prefixes by network, IP or description"
    kind = "prefix"
    permission = "ipam.view_prefix"
    placeholder = "Prefix, IP address or description..."
    width = 6


@register_widget
class QuickDeviceSearchWidget(QuickSearchWidget):
    default_title = "Device Search"
    description = "Search physical devices by name, serial or asset tag"
    kind = "device"
    permission = "dcim.view_device"
    placeholder = "Device name, serial, asset tag..."
    width = 6
