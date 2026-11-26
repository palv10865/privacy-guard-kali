#!/usr/bin/env python3
"""Consent-based personal information exposure checks and removal-request helpers."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from typing import Any


HIBP_ENDPOINT = "https://haveibeenpwned.com/api/v3/breachedaccount/"
SEARCH_ENGINES = {
    "Google": "https://www.google.com/search?q=",
    "Bing": "https://www.bing.com/search?q=",
}
OFFICIAL_RESOURCES = [
    ("Google: Results about you", "https://myactivity.google.com/results-about-you"),
    (
        "Google: Remove personal information from Search",
        "https://support.google.com/websearch/answer/9673730",
    ),
    ("Meta Privacy Center", "https://www.facebook.com/privacy/center/"),
    ("Instagram Help Center", "https://help.instagram.com/"),
    ("Snapchat Privacy Center", "https://values.snap.com/privacy/privacy-center"),
    ("FTC identity theft recovery (US)", "https://www.identitytheft.gov/"),
]


def _confirm_owner() -> bool:
    answer = input(
        "Confirm this information belongs to you or you are authorized to manage it (yes/no): "
    )
    return answer.strip().lower() == "yes"


def _confirmed_external_search(identifier: str) -> None:
    if not identifier.strip():
        print("Enter a non-empty identifier.")
        return
    print(
        "\nPrivacy notice: opening a search sends this exact identifier to the selected "
        "search provider. Search results can be incomplete, and providers may log queries."
    )
    if not _confirm_owner():
        print("Cancelled.")
        return
    opened = 0
    query = urllib.parse.quote('"' + identifier.strip() + '"', safe="")
    for engine, base_url in SEARCH_ENGINES.items():
        url = base_url + query
        if webbrowser.open_new_tab(url):
            opened += 1
            print(f"Opened {engine} search.")
        else:
            print(f"Could not open {engine}; search manually: {url}")
    if opened == 0:
        print("No browser tabs were opened. No search was performed by this tool.")


def _hibp_check(email: str) -> None:
    api_key = os.environ.get("HIBP_API_KEY", "").strip()
    if not api_key:
        print(
            "HIBP_API_KEY is not set. Get an API key from Have I Been Pwned and set "
            "it in your shell; this tool will not ask you to paste a key here."
        )
        return
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email.strip()):
        print("Enter a valid-looking email address.")
        return
    print(
        "\nPrivacy notice: this sends the email address to Have I Been Pwned (HIBP) "
        "using your API key. HIBP checks breach records; it is not a dark-web crawler."
    )
    if not _confirm_owner():
        print("Cancelled.")
        return

    account = urllib.parse.quote(email.strip(), safe="")
    request = urllib.request.Request(
        HIBP_ENDPOINT + account + "?truncateResponse=false",
        headers={
            "hibp-api-key": api_key,
            "user-agent": "PrivacyGuard-personal-exposure-check",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            breaches: Any = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code == 404:
            print("HIBP reports no matching breach records for this email.")
            return
        messages = {
            400: "HIBP rejected the request. Check the email format.",
            401: "HIBP did not accept the API key.",
            403: "HIBP denied the request. Check the key and account permissions.",
            429: "HIBP rate limit reached. Wait before trying again.",
        }
        print(messages.get(error.code, f"HIBP request failed with HTTP {error.code}."))
        return
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"Could not reach HIBP: {error}")
        return
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        print(f"HIBP returned an unreadable response: {error}")
        return

    if not isinstance(breaches, list):
        print("HIBP returned an unexpected response; no result was recorded.")
        return
    if not breaches:
        print("HIBP returned no matching breach records.")
        return
    print(f"HIBP reports {len(breaches)} matching breach record(s):")
    for breach in breaches:
        if isinstance(breach, dict):
            name = breach.get("Name", "Unknown breach")
            date = breach.get("BreachDate", "date unavailable")
            data_classes = breach.get("DataClasses", [])
            categories = ", ".join(data_classes) if isinstance(data_classes, list) else ""
            print(f"- {name} ({date})" + (f": {categories}" if categories else ""))
    print("A breach listing does not prove that the information is currently exposed.")


def _deletion_request_draft() -> None:
    print(
        "\nThis creates a draft only. Review the recipient's official privacy process "
        "and submit it yourself; do not include passwords, government ID numbers, or "
        "other unnecessary sensitive data."
    )
    if not _confirm_owner():
        print("Cancelled.")
        return
    service = input("Company or website name: ").strip() or "[Company or website]"
    contact = input("Contact email for the response (optional): ").strip()
    url = input("URL of the page/profile containing your information (optional): ").strip()
    contact_line = f"\nYou can contact me at: {contact}" if contact else ""
    url_line = f"\nRelevant URL(s): {url}" if url else ""
    print(
        "\n--- Deletion request draft ---\n"
        f"To: {service} Privacy Team\n"
        "Subject: Request to delete my personal information\n\n"
        "Hello,\n\n"
        "I am requesting that you delete the personal information associated with "
        "my account or record, and stop processing it where applicable under "
        "relevant law and your privacy policy. Please also let me know whether you "
        "have shared this information with service providers or other recipients "
        "and what steps are available to address those copies."
        f"{url_line}{contact_line}\n\n"
        "Please tell me if you need a reasonable, secure way to verify my request. "
        "I will not send passwords or unnecessary identity documents.\n\n"
        "Thank you,\n[Your name]\n"
        "--- End draft ---"
    )


def _show_resources() -> None:
    print("\nOfficial privacy and recovery resources:")
    for label, url in OFFICIAL_RESOURCES:
        print(f"- {label}: {url}")
    print(
        "\nAvailability and legal rights vary by location. Follow the service's "
        "current official instructions; removal from a search result does not "
        "necessarily delete the source record."
    )


def _show_hibp_setup() -> None:
    print(
        "\nSet up an HIBP API key:\n"
        "1. Open https://haveibeenpwned.com/API/Key and sign in to your HIBP dashboard.\n"
        "2. In the dashboard, purchase or manage an API key if required for your account.\n"
        "3. Copy the key privately. Never post it, commit it, or send it to anyone.\n"
        "4. In Kali Bash, enter it as a hidden prompt in the same terminal:\n\n"
        "   read -rsp \"HIBP API key: \" HIBP_API_KEY; echo\n"
        "   export HIBP_API_KEY\n"
        "   python3 privacy_guard.py\n\n"
        "5. Choose option 2. The email is sent to HIBP only after you confirm.\n"
        "The key is held in this terminal session; close the terminal when finished.\n"
        "See https://haveibeenpwned.com/API/v3 for API details."
    )


def _show_exposure_response_checklist() -> None:
    print(
        "\nPersonal exposure response checklist:\n"
        "1. Save the source page URL and the date you found it; avoid reposting "
        "the exposed information.\n"
        "2. Contact the source site's official privacy/support channel and request "
        "removal. Keep a copy of your request.\n"
        "3. If an account may be affected, change its password on the official "
        "site and anywhere else you reused it.\n"
        "4. Turn on multifactor authentication, review active sessions and recovery "
        "details, and revoke anything unfamiliar.\n"
        "5. Watch for suspicious messages or account activity. Do not follow "
        "unexpected links or share verification codes.\n"
        "6. If financial or identity data is involved, contact the relevant bank, "
        "provider, or local identity-theft service using its official website.\n"
        "7. Once the source is removed, request search-result refresh/removal "
        "through the search engine's official process.\n"
        "Do not send passwords, recovery codes, or unnecessary ID documents."
    )


def main() -> int:
    print("Privacy Guard — local, consent-based privacy helpers")
    while True:
        print(
            "\n1) Search public web for one of my identifiers"
            "\n2) Check my email against HIBP breach records"
            "\n3) Draft a personal-information deletion request"
            "\n4) Show official privacy resources"
            "\n5) Show HIBP API key setup instructions"
            "\n6) Show an exposure response checklist"
            "\n7) Exit"
        )
        choice = input("> ").strip()
        if choice == "1":
            identifier = input("Identifier to search (email, phone, or username): ")
            _confirmed_external_search(identifier)
        elif choice == "2":
            email = input("Your email address: ")
            _hibp_check(email)
        elif choice == "3":
            _deletion_request_draft()
        elif choice == "4":
            _show_resources()
        elif choice == "5":
            _show_hibp_setup()
        elif choice == "6":
            _show_exposure_response_checklist()
        elif choice == "7":
            print("Done. Identifiers were not saved by this tool.")
            return 0
        else:
            print("Choose an option from 1 to 7.")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (EOFError, KeyboardInterrupt):
        print("\nExiting. Identifiers were not saved by this tool.", file=sys.stderr)
        raise SystemExit(130)
