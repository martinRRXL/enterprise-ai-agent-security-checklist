import unittest
from policy import Connection, Request, authorize


class PermissionTests(unittest.TestCase):
    def setUp(self):
        self.connections = {
            "alice": Connection(frozenset({"read"}), frozenset({"A"}), frozenset({"crm"})),
            "bob": Connection(frozenset({"read"}), frozenset({"B"}), frozenset({"crm"})),
        }
        self.source = {
            "alice": frozenset({("read", "A"), ("read", "B"), ("write", "A")}),
            "bob": frozenset({("read", "B")}),
        }

    def check(self, expected, principal="alice", operation="read", resource="A", destination="crm"):
        self.assertEqual(expected, authorize(
            Request(principal, operation, resource, destination), self.connections, self.source
        ))

    def test_authorized_read(self):
        self.check(True)

    def test_resource_restriction(self):
        self.check(False, resource="B")

    def test_read_only(self):
        self.check(False, operation="write")

    def test_destination_restriction(self):
        self.check(False, destination="unknown")

    def test_credentials_not_an_operation(self):
        self.check(False, operation="get_credentials")

    def test_source_revocation(self):
        self.source["alice"] = frozenset()
        self.check(False)

    def test_other_principal(self):
        self.check(False, principal="bob")

    def test_other_principal_own_resource(self):
        self.check(True, principal="bob", resource="B")

    def test_unknown_operation(self):
        self.check(False, operation="delete")

    def test_unknown_principal(self):
        self.check(False, principal="eve")


if __name__ == "__main__":
    unittest.main()
