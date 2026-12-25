# Changelog

What changed in each release of the DNS Core integration, newest first.

Each release has a section headed `## <version> — <date>`, where the version
is the one in `custom_components/dnscore/manifest.json`. When a release
reaches `main`, the Release workflow publishes its section as the GitHub
release's notes, and the Marketplace shows them before an update. Changes
that are not released yet go under `## Unreleased`. CONTRIBUTING.md has the
steps.

## Unreleased

- Nothing changes in Home Assistant. The integration's own tests run again:
  they now use the Bluetooth library version that Home Assistant uses.

## 0.1.1 — 2026-12-03

- **A fallback resolver no longer counts as a failing upstream.** DNS Core
  asks a fallback only when every main resolver has failed. If the fallback
  fails then too, its count of failures in a row stays until the next such
  moment, which can be days away, so a node's Upstreams showed a problem
  while nothing was wrong. Upstreams now counts the main resolvers only, as
  DNS Core's own health check does; its `upstreams` attribute is how many
  main resolvers the node has.
- Ready for Home Assistant 2027.12, which removes `UNDEFINED` and
  `UndefinedType`: the integration no longer uses them.

## 0.1.0 — 2026-12-01

The first release.

- **Monitoring** of a DNS Core cluster over its HTTPS admin API, with each
  node read directly:
  - per node: queries, and how many were blocked, cached and forwarded;
    queries per second; the blocked ratio; the cache's entries and hit
    rate; average processing time; forwarded latency (p90); upstream
    timeouts; SERVFAIL answers; the settings' state; the version and when
    it started; memory on the boards;
  - per node, as problems: online, serving, leader, blocking in effect,
    upstreams, and health (DNS Core 0.95.0 or later);
  - for the cluster: members online, the leader and election term, blocked
    per second and the blocked ratio, the blocklist (size, when built and
    checked), the certificate (expiry and renewal), and shared settings.
- **Control**: a switch that turns blocking on and off, a `pause_blocking`
  action that turns it off for a while, a button that refreshes the
  blocklist, and a button per node that flushes its cache.
- **Setup**: sign in once with the cluster's OTA password. Home Assistant
  makes an API token with only the rights it needs and keeps no password.
  The DNS Core app for Home Assistant (DNS Core 0.95.0 or later) is
  discovered on its own. If the token stops working, Home Assistant asks
  you to sign in again.
- **Diagnostics** with tokens, names and addresses removed.
- DNS Core's icon and logo.
- **Only members count.** A new board the cluster hears but has not yet
  joined or adopted is not counted in members online, does not mark the
  cluster's shared settings as a problem, and is not read as a node.
- **An upstream counts as failing after three failed queries in a row**, as
  DNS Core's own health check judges it. A single failure, which DNS Core
  retries within minutes, no longer shows a problem.
