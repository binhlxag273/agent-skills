"""Test cho check_public.py. Mẫu bí mật được ghép lúc chạy để chính file này không bị quét ra."""

import unittest

from check_public import forbidden_terms, scan_line


def rules(line: str, forbidden: list[str] | None = None) -> list[str]:
    return [rule for rule, _ in scan_line(line, forbidden or [])]


class CheckPublicTest(unittest.TestCase):
    def test_secrets_are_caught_and_masked(self) -> None:
        fake = "gh" + "p_" + "a" * 36
        found = scan_line(f"GITHUB {fake}", [])
        self.assertIn("token GitHub", [r for r, _ in found])
        self.assertTrue(all(fake not in shown for _, shown in found))
        self.assertIn("khoá riêng", rules("-----BEGIN OPENSSH " + "PRIVATE KEY-----"))
        self.assertIn("token bot Telegram", rules("123456789:" + "A" * 35))

    def test_secret_fields_take_only_names_or_placeholders(self) -> None:
        self.assertEqual(rules('password = "secret://db-example-password"'), [])
        self.assertEqual(rules('"ORCH_OPERATOR_TOKEN": "${ORCH_OPERATOR_TOKEN}"'), [])
        self.assertEqual(rules('"env": { "ORCH_OPERATOR_TOKEN": "<token vận hành>" }'), [])
        self.assertIn("giá trị bí mật ghi thẳng", rules('password = "' + "hunter" + '2"'))

    def test_only_loopback_and_documentation_addresses(self) -> None:
        self.assertEqual(rules('"http://127.0.0.1:50061"'), [])
        self.assertEqual(rules("máy 192.0.2.10"), [])
        self.assertIn("địa chỉ IP", rules("máy " + "10.1.2" + ".3"))
        self.assertEqual(rules("phiên bản 1.4.2"), [])

    def test_only_example_and_tool_domains(self) -> None:
        self.assertEqual(rules('public = "app.example.com"'), [])
        self.assertEqual(rules('image = "ghcr.io/acme/web:1.4.2"'), [])
        self.assertEqual(rules("xem SKILL.md và plugin.json"), [])
        self.assertIn("tên miền không phải ví dụ", rules('public = "shop.realcorp' + '.vn"'))

    def test_forbidden_terms_come_from_the_environment(self) -> None:
        terms = forbidden_terms("  Benh-Vien-X \n\n")
        self.assertEqual(terms, ["benh-vien-x"])
        self.assertIn("từ cấm (FORBIDDEN_TERMS)", rules("service benh-vien-x-api", terms))
        self.assertEqual(forbidden_terms(None), [])


if __name__ == "__main__":
    unittest.main()
