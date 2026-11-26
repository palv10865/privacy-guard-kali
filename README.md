# Privacy Guard

A small Python CLI for checking your own public exposure and preparing privacy
requests. It is designed to run locally on Kali Linux or any system with Python
3.10+. It does not store a profile, scrape social networks, access illicit
markets, or submit removal requests on your behalf.

## Run

```bash
python3 privacy_guard.py
```

The public-web option opens exact-match searches in Google and Bing. Search
providers receive the identifier, and may log it; the tool asks for
authorization and displays that disclosure before opening any browser tabs.
Search results are not exhaustive.

The breach-check option uses the Have I Been Pwned (HIBP) API. It requires an
API key from HIBP, supplied through the `HIBP_API_KEY` environment variable.
The email is sent to HIBP when you explicitly confirm. HIBP checks known breach
records; it does not search the dark web or prove information is currently
exposed. Keep the key private.

Deletion requests are drafts printed in the terminal. Review each recipient's
official privacy process and submit requests yourself. A removal from a search
engine does not necessarily remove information from the original website.
The included resources are starting points, not a guarantee of eligibility or
removal.

## Safety and limitations

- Use only identifiers that belong to you or that you are authorized to manage.
- No bulk lookups, credential searches, dark-web crawling, or automated contact
  with third parties are provided.
- Never provide passwords, recovery codes, or unnecessary identity documents.
- If an account may be compromised, change its password using the official
  service, enable multifactor authentication, and revoke unknown sessions.
- No tool can remove every copy or guarantee permanent deletion across the
  internet. Contact the source site and relevant privacy regulator where
  appropriate.

## Tests

```bash
python3 -m unittest -v
```
