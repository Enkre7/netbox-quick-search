import importlib.util
import pathlib
import unittest

path = pathlib.Path(__file__).parents[1] / "netbox_quick_search" / "query.py"
spec = importlib.util.spec_from_file_location("query", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class SearchParamsTests(unittest.TestCase):
    def test_exact_ipv4(self):
        self.assertEqual(module.search_params("ip", "192.0.2.10"), {"parent": "192.0.2.10/32"})

    def test_exact_ipv6(self):
        self.assertEqual(module.search_params("ip", "2001:0db8::1"), {"parent": "2001:db8::1/128"})

    def test_cidr(self):
        self.assertEqual(module.search_params("ip", "192.0.2.10/24"), {"parent": "192.0.2.0/24"})

    def test_text(self):
        for query in ("192.0.2.", "srv-ad", "invalid/99"):
            self.assertEqual(module.search_params("ip", query), {"q": query})

    def test_other_widgets(self):
        for kind in ("prefix", "device"):
            self.assertEqual(module.search_params(kind, "192.0.2.10"), {"q": "192.0.2.10"})

    def test_prefix_grid_url(self):
        self.assertEqual(module.prefix_grid_url(123), "/plugins/ipam-grid/prefix/123/grid/")
        self.assertEqual(module.prefix_grid_url(721), "/plugins/ipam-grid/prefix/721/grid/")

    def test_scoped_ipv6(self):
        self.assertEqual(module.search_params("ip", "fe80::1%eth0"), {"q": "fe80::1%eth0"})


if __name__ == "__main__":
    unittest.main()
