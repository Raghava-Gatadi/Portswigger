# PortSwigger Web Security Academy Labs

Python exercises for practicing authentication vulnerabilities and SQL injection in PortSwigger Web Security Academy labs.

These are individual learning scripts. They contain lab-specific URLs, request data, and response assumptions, so they are not a general-purpose scanner or a single runnable application.

## Lab index

| Folder | Contents |
| --- | --- |
| [Authentication exercises](Authentication%20vulns/) | Username enumeration, password attacks, session cookies, MFA behavior, and password reset |
| [SQL injection exercises](SQLi/) | Column discovery, UNION queries, database metadata, blind conditions/errors/delays, and XML-based exercises |
| [SQLi helper module](SQLi/sqli.py) | Shared request and response-parsing helpers |

## Using an exercise

1. Start the matching lab in your own Web Security Academy session.
2. Read the chosen script and replace expired lab URLs and session-specific values.
3. Install only the dependencies imported by that script in a virtual environment. Most use `requests`; selected helpers also use `beautifulsoup4`.
4. Run that individual script against your authorized lab and inspect the response.

Scripts are not exercised as part of this documentation update. There is no pinned dependency manifest or automated regression suite in the repository.

## Related repositories

The 12 authentication scripts also exist in [auth-vulnerabilities-scripts](https://github.com/Raghava-Gatadi/auth-vulnerabilities-scripts). Their file contents matched during the November 2026 organization audit. This collection provides the broader authentication + SQLi index.

Use these exercises only in labs and environments where you have permission.

[Browse the full project catalog](https://github.com/Raghava-Gatadi/Raghava-Gatadi/blob/main/PROJECTS.md).
