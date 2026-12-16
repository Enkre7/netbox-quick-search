from ipaddress import ip_address, ip_interface

MIN_QUERY_LENGTH = 2
MAX_QUERY_LENGTH = 128
RESULT_LIMIT = 10


def search_params(kind, query):
    if kind == "ip":
        try:
            if "/" in query:
                return {"parent": str(ip_interface(query).network)}
            host = ip_address(query)
            if getattr(host, "scope_id", None):
                return {"q": query}
            return {"parent": f"{host}/{host.max_prefixlen}"}
        except ValueError:
            pass
    return {"q": query}


def prefix_grid_url(prefix_id):
    return f"/plugins/ipam-grid/prefix/{int(prefix_id)}/grid/"
