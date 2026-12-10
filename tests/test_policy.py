import unittest

from gsi.security.policy import PermissionPolicy


class PermissionPolicyTests(unittest.TestCase):
    def test_default_allows_read_and_tests(self):
        policy = PermissionPolicy()
        self.assertTrue(policy.check("read_project").allowed)
        self.assertTrue(policy.check("run_tests").allowed)

    def test_default_denies_external_write(self):
        policy = PermissionPolicy()
        decision = policy.check("external_write")
        self.assertFalse(decision.allowed)
        self.assertIn("human approval", decision.reason)

    def test_custom_allowlist(self):
        policy = PermissionPolicy({"read_project"})
        self.assertTrue(policy.check("read_project").allowed)
        self.assertFalse(policy.check("run_tests").allowed)


if __name__ == "__main__":
    unittest.main()
