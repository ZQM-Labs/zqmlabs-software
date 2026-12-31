# zqmlabs-software — source for the ZQM Labs software-platform overview

## Purpose and scope

The static source for software.zqmlabs.com, a public information page describing ZQM Labs software components and their intended handoffs. It is not proof that linked services, backend endpoints, or paid-order fulfillment are deployed or production-ready.

## Status

Active, public source. The site is informational; live service and deployment status must be verified independently.

Source for **software.zqmlabs.com**, the ZQM Labs software-platform overview for its offline-first quest player, JSON quest-pack format, PocketBase-backed services, event tracker, and Stripe fulfillment flow. This repository is a public information site and deploy script, not proof that every linked service or paid order path is production-ready; confirm each service's live status and end-to-end fulfillment evidence separately.

## Layout

- `site/index.html` — the whole site (one self-contained page).
- `deploy.py` — direct-upload deploy to the Cloudflare Pages project
  `software` (direct upload; not git-connected). Usage: `python3 deploy.py site main`.
  **Execution prerequisite:** this script imports Muse's credential helper from
  the fixed path `/opt/muse/skills/custom-connector-setup/bin` and requires the
  `custom.cloudflare` surrogate credential plus the Python `blake3` package.
  It is therefore a Muse-environment deployment helper, not a portable
  standalone uploader. A clean workstation without that helper cannot run it.


## Quickstart

Preview the static page locally without deploying it:

```bash
python3 -m http.server 8000 --directory site
```

Open `http://localhost:8000/`. The page is static; links to the player, backend, tracker, or payment flow do not establish that those services are live or integrated. There is no separate build step or local test suite in this repository.

## Validation

The repository contains `site/index.html` and `deploy.py`; no CI workflow or automated test suite is present in the checked-in tree. Review the page locally and independently verify every linked service, API contract, and checkout/fulfillment claim before publication. A static preview does not prove service availability or end-to-end operation.

## Security

The direct-upload script is a Muse-environment helper, not a portable uploader. It imports the credential helper from `/opt/muse/skills/custom-connector-setup/bin` and requires the `custom.cloudflare` surrogate credential plus Python `blake3`. Keep credentials outside source control and do not hard-code tokens. Treat the page as informational: do not publish secrets, private endpoints, internal service addresses, or claims that expose non-public architecture. Verify that each referenced endpoint is intended for public disclosure.

## Relationships

- **Public studio site:** [zqmlabs-site](https://github.com/ZQM-Labs/zqmlabs-site) is the canonical zqmlabs.com website source.
- **Browser client:** [quest-player](https://github.com/ZQM-Labs/quest-player) documents the standalone player and its limits.
- **Backend references:** [PocketBase cookbook](https://github.com/ZQM-Labs/pocketbase-cookbook) and [Stripe cookbook](https://github.com/ZQM-Labs/stripe-cookbook) document separate backend/payment boundaries; this overview does not implement their integration.

## Maintenance

Maintained independently by ZQM Labs. The page is a single static `site/index.html`; the deployment helper depends on the Muse environment and is not portable to a clean workstation. Recheck service descriptions, API availability, and payment/fulfillment status before changing public platform claims.

## History

Stood up 2026-10-23 as a focused-content host (it previously mirrored
the apex site), scoped to ZQM Labs' own software. Repo created the same
day at Alex's direction so the source survives any single machine.

## License

MIT — see [LICENSE](LICENSE). Third-party software and content retain their own terms.


## ZQM maintainer workflow

ZQM maintainers and authorized agents must complete an institutional-governance pre-flight before every work unit and a post-flight after every outcome, including research, planning, audits, implementation, no-change, blocked, and deferred work. If required context is unavailable, affected work is blocked. The private institutional source is intentionally not linked from this public repository. Preserve the published contribution guidance; material changes use branches and pull requests. Payment/fulfillment actions and deployment are separately approval-gated; this notice does not authorize them.
