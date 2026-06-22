# Security Policy

## Supported Versions

OpenQuantKit is early-stage software. Security fixes are applied to the latest
released minor version.

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |
| < 0.1   | :x:                |

## Reporting a Vulnerability

If you discover a security vulnerability, please **do not open a public issue.**

Instead, report it privately using GitHub's
[private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability)
on this repository, or contact the maintainer directly through the GitHub
profile [@Therealmaxm](https://github.com/Therealmaxm).

Please include:

- A description of the vulnerability and its impact
- Steps to reproduce
- Any suggested remediation, if known

You can expect an initial response within **7 days**. We will keep you informed
as we work on a fix and will credit you (if you wish) once it is resolved.

## Scope & Data Safety Note

OpenQuantKit processes trade data locally on your machine. It does **not**
transmit your data anywhere, and it does not execute trades or connect to
brokerages. Always review CSV files from untrusted sources before importing.

> ⚠️ This is educational software, not financial advice. See the README
> disclaimer.
