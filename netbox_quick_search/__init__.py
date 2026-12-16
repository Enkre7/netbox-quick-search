from netbox.plugins import PluginConfig


class QuickSearchConfig(PluginConfig):
    name = "netbox_quick_search"
    verbose_name = "Quick Search"
    description = "IP, prefix and device search dashboard widgets"
    version = "0.1.6"
    base_url = "quick-search"
    min_version = "4.5.0"

    def ready(self):
        super().ready()
        from . import widgets


config = QuickSearchConfig
