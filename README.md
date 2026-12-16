# NetBox Quick Search

A NetBox plugin for quickly finding IP addresses, prefixes, and devices directly from the dashboard.

## Features

- **Quick IP Search**: search by IP address, DNS name, description, or CIDR.
- **Prefix Search**: search for prefixes and open their IP grid directly.
- **Device Search**: search for devices by name, serial number, or asset tag.

Results appear as you type and link to NetBox object details. Searches respect NetBox permissions. The **Grille IP** button requires the [NetBox IPAM Grid](https://github.com/Enkre7/netbox-prefix-gridview) plugin.

## Installation

For a standard NetBox installation:

```bash
git clone https://github.com/Enkre7/netbox-quick-search.git /opt/netbox_quick_search_source
/opt/netbox/venv/bin/python -m pip install /opt/netbox_quick_search_source
```

Add the plugin to the existing list in `/opt/netbox/netbox/netbox/configuration.py`:

```python
PLUGINS = [
    "netbox_quick_search",
]
```

Keep any existing plugins. Add the following line to `/opt/netbox/local_requirements.txt`:

```text
/opt/netbox_quick_search_source
```

Apply the configuration:

```bash
cd /opt/netbox/netbox
/opt/netbox/venv/bin/python manage.py check && systemctl restart netbox netbox-rq
```

## Usage

Unlock the dashboard and add the three widgets using **Add Widget**.

The [dashboard_config.py.example](dashboard_config.py.example) file provides a sample default dashboard. Adapt its contents in `configuration.py`. Existing saved dashboards are not replaced automatically.

## Updating

```bash
git -C /opt/netbox_quick_search_source pull --ff-only
/opt/netbox/venv/bin/python -m pip install --upgrade --force-reinstall /opt/netbox_quick_search_source
cd /opt/netbox/netbox
/opt/netbox/venv/bin/python manage.py check && systemctl restart netbox netbox-rq
```
