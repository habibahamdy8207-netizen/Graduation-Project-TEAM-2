# VulnBank Penetration Test — DEPI Graduation Project

Web application penetration test of **VulnBank** (`https://vulnbank.org/`), a deliberately
vulnerable online banking platform, carried out as the graduation project for the
**Digital Egypt Pioneers Initiative (DEPI) — Vulnerability Analyst & Penetration Tester Track**.

- **Group code:** CAI5_ISS3_S6
- **Instructor:** Ahmad Ashraf
- **Team 2:** Dareen Hassan, Menna Shaaban, Danah Mohammed, Habiba Hamdy
- **Target:** `https://vulnbank.org/`
- **Assessment type:** Web Application Penetration Test (Grey/Black Box)
- **Report date:** 02/12/2026

> ⚠️ **Scope notice:** All testing and all scripts in this repo target the single
> authorized scope above (`vulnbank.org`), an intentionally vulnerable training
> application. Nothing here should be run against systems you do not own or do not
> have explicit written permission to test.

## Deliverables

| File | Description |
|---|---|
| [`VulnBank_Pentesting_Report (final).pdf`](./VulnBank_Pentesting_Report%20%28final%29.pdf) | Full pentest report — 69 findings (30 Critical, 20 High, 16 Medium, 2 Low, 1 Informational), each with CVSS v3.1 rating, reproduction steps and remediation guidance |
| [`infographic.png`](./infographic.png) | One-page visual summary of the engagement and key findings |
| `Discovered_paths.py` | Sensitive path / file discovery scanner |
| `PIN.py` | Werkzeug debug console PIN calculator |
| `ato_exploit.py` | Automated account takeover exploit chain |
| `MCLauto.py` | GraphQL query-complexity (batch alias) load tester |

## Summary of findings

The assessment identified **69 vulnerabilities**: full authentication bypass via SQL
injection, a forgeable JWT implementation (weak secret, `alg:none`, `jku` and `kid`
header abuse), remote code execution as root through an exposed Werkzeug debug
console, a publicly accessible `.env` file leaking production secrets, mass-assignment
privilege escalation, and direct balance manipulation through negative-amount and
race-condition flaws, among others. See the report for the complete list and CVSS
scoring per finding.

## Automation scripts

These scripts were written to reproduce specific findings from the report. Each is
hard-coded to the engagement's scope and needs its target/token/wordlist updated
before use elsewhere.

### `Discovered_paths.py`
Walks a wordlist of paths against a target host and flags which ones resolve (`200`),
are blocked (`403`), or are missing (`404`) — used for the sensitive-file and endpoint
discovery work in the report (e.g. the exposed `.env` file).

```bash
pip install requests
python Discovered_paths.py https://vulnbank.org/ wordlist.txt
```
`wordlist.txt` is a plain text file, one path per line (`#` lines are ignored) — e.g. a
list from SecLists or your own.

### `PIN.py`
Recomputes the Werkzeug debugger console PIN from the public/private seed values used
by Flask's PIN-generation algorithm (machine id, module name, app path, UUID, MAC
address, etc.), supporting Finding 5.15 (Werkzeug Debug Console RCE). Edit the
`probably_public_bits` / `private_bits` lists with the values gathered during
reconnaissance, then run:

```bash
python PIN.py
```

### `ato_exploit.py`
Chains Finding 5.4 (Unauthenticated Account Takeover via API Version Confusion and PIN
Leakage) end to end: requests a password-reset PIN through the legacy `/api/v1/forgot-password`
endpoint (which leaks the PIN in `debug_info`), then submits it to
`/api/v3/reset-password` to set a new password for the target account.

```bash
pip install requests
python ato_exploit.py
```
Update `TARGET_URL`, `TARGET_USER` and `NEW_PASSWORD` at the top of the script first.

### `MCLauto.py`
Supports Finding 6.16 (Missing Complexity Limiting on `/graphql`). Sends batches of
aliased `transactionSummary` queries of increasing size (10 → 1000) and times each
response, to demonstrate the lack of query-cost/complexity limiting on the GraphQL
endpoint.

```bash
pip install requests
python MCLauto.py
```
Set `TOKEN` to a valid JWT for an authenticated session first.

## Disclaimer

This work was produced for educational purposes as part of a DEPI training
engagement against a target that was explicitly in scope for testing. The scripts are
provided as-is to document and reproduce the findings in the accompanying report —
not as general-purpose attack tooling.
