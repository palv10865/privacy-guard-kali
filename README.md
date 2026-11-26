# Privacy Guard

Privacy Guard is a small, consent-based command-line helper for checking your
own public exposure and preparing privacy requests. It runs locally on Kali
Linux and other systems with Python 3.10 or later.

![Privacy Guard workflow: search, check, and take action](docs/privacy-guard-overview.svg)

It does not store a profile, scrape social networks, access illicit markets,
crawl the dark web, or submit removal requests on your behalf.

## Features

1. **Public web search** — Opens exact-match searches in Google and Bing for
   an email, phone number, or username you enter.
2. **Email breach check** — Checks a supplied email with the Have I Been Pwned
   (HIBP) API using your own API key.
3. **Deletion-request draft** — Prints a request you can review and send to a
   website or service yourself.
4. **Official resources** — Lists privacy, search-removal, and recovery links.

## Requirements

- Kali Linux or another Linux, macOS, or Windows system
- Python 3.10 or newer
- Internet access for web searches and the optional HIBP check
- A web browser for the search option
- An HIBP API key only if you want to use the breach-check feature

There are no third-party Python packages to install.

## Install on Kali Linux

Open a terminal and install Git and Python if needed:

```bash
sudo apt update
sudo apt install -y git python3
```

Clone the repository and enter its folder:

```bash
git clone https://github.com/palv10865/privacy-guard-kali.git
cd privacy-guard-kali
```

Check that Python is available:

```bash
python3 --version
```

Python 3.10 or newer is recommended. No `pip install` step is required.

## Run

From the repository folder:

```bash
python3 privacy_guard.py
```

Choose a menu item by entering its number. To run the included tests:

```bash
python3 -m unittest -v
```

## How to use

### 1. Search public web

Choose **1**, then enter your email, phone number, or username. Confirm that
the identifier belongs to you or that you are authorized to check it. Before
opening search tabs, the program explains that the exact identifier will be
sent to Google and Bing; confirm again to continue.

Search engines may log search queries. Results can be incomplete, and a search
result is not proof that the source page is unsafe or that all copies have
been found.

### 2. Check an email against known breach records

HIBP provides the breach-check service; the tool does not include an API key.
Get your own key from [Have I Been Pwned](https://haveibeenpwned.com/API/Key),
then set it in the current terminal session. In Bash:

```bash
read -rsp "HIBP API key: " HIBP_API_KEY
echo
export HIBP_API_KEY
python3 privacy_guard.py
```

Choose **2**, enter your email, and confirm the disclosure. The email is sent
to HIBP for this check. Do not paste your key into chat, a command-line
argument, or a public file. Close the terminal when done to clear the
session-only environment variable.

HIBP checks its available breach records; it is not a dark-web crawler. A
matching record does not establish that the data is still exposed, and no
match does not prove that the email has never been exposed.

### 3. Prepare a deletion request

Choose **3** and confirm you are authorized to make the request. Enter the
service name, and optionally the page URL and a contact email. The request is
printed in the terminal for you to review. Submit it using the recipient's
official privacy or support process; Privacy Guard does not transmit it.

Only provide information necessary to identify the record. Do not send
passwords, recovery codes, or unnecessary identity documents. Data-protection
rights and verification requirements vary by location and service.

### 4. Find official resources

Choose **4** to print links to platform privacy centers, search-result
removal information, and an identity-theft recovery resource.

## Privacy and safety

- Check only your own information or information you are authorized to manage.
- Search queries and HIBP checks disclose the identifier to that external
  provider. Review the provider's privacy policy before continuing.
- Identifiers are not written to a local profile or saved by this program.
- No bulk lookups, credential searches, dark-web access, or automated
  third-party contact are provided.
- If an account may be compromised, change its password on the official
  service, enable multifactor authentication, and revoke unfamiliar sessions.
- Search-result removal does not necessarily delete the original source.
  Contact the source site and, where appropriate, a relevant privacy regulator.
- No tool can guarantee removal of every copy or permanent deletion across the
  internet.

## Contributing

Bug reports and carefully scoped improvements are welcome. Keep new checks
consent-based, disclose external data sharing, and avoid collecting or storing
unnecessary personal information. Run the tests before submitting changes:

```bash
python3 -m unittest -v
```

## License

No license has been added yet. Until a license is provided, reuse and
redistribution permissions are not granted by this repository.
