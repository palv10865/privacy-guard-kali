import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import privacy_guard


class PrivacyGuardTests(unittest.TestCase):
    def test_search_requires_owner_confirmation(self):
        with patch("builtins.input", return_value="no"), patch(
            "privacy_guard.webbrowser.open_new_tab"
        ) as open_tab:
            with redirect_stdout(io.StringIO()):
                privacy_guard._confirmed_external_search("person@example.com")
        open_tab.assert_not_called()

    def test_hibp_does_not_send_without_key(self):
        with patch.dict("os.environ", {}, clear=True), patch(
            "privacy_guard.urllib.request.urlopen"
        ) as urlopen:
            with redirect_stdout(io.StringIO()):
                privacy_guard._hibp_check("person@example.com")
        urlopen.assert_not_called()

    def test_deletion_request_is_draft_only(self):
        answers = iter(["yes", "Example Service", "", "https://example.test/profile"])
        with patch("builtins.input", side_effect=lambda _="": next(answers)):
            output = io.StringIO()
            with redirect_stdout(output):
                privacy_guard._deletion_request_draft()
        self.assertIn("Request to delete my personal information", output.getvalue())
        self.assertIn("https://example.test/profile", output.getvalue())

    def test_hibp_setup_does_not_request_or_print_key(self):
        output = io.StringIO()
        with redirect_stdout(output):
            privacy_guard._show_hibp_setup()
        self.assertIn("haveibeenpwned.com/API/Key", output.getvalue())
        self.assertIn("read -rsp", output.getvalue())
        self.assertNotIn("HIBP_API_KEY=", output.getvalue())

    def test_exposure_checklist_contains_account_recovery_steps(self):
        output = io.StringIO()
        with redirect_stdout(output):
            privacy_guard._show_exposure_response_checklist()
        self.assertIn("multifactor authentication", output.getvalue())
        self.assertIn("official website", output.getvalue())


if __name__ == "__main__":
    unittest.main()
