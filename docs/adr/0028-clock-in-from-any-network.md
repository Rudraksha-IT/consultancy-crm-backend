---
status: accepted
date: 2026-11-30
---

# Clock in from any network

Decided 2026-11-30 by the product owner, built in tickets 02 and 03 of `work/2026-11-30-clock-in-anywhere`. Supersedes ADR 0004.

## Context

- ADR 0004 allowed clock-in only from an Office Network: the address Cloudflare saw, passed from Next.js to Django as `X-Client-IP` and compared with the office's saved addresses. Work From Home dates (spec 131-133) let other Staff skip the check on approved days.
- At the first office it refused real staff at their desks. The server logs of 28-30 Nov 2026 show five clock-ins refused as "not on an office network" (four within 40 seconds) and only three that worked. Phones on mobile data, IPv6 addresses and an office address that changes made the check unreliable.

## Decision

1. **Clock-in and clock-out work from any network** for every Staff member who may clock (every active Staff member; never a Platform Admin). Times still come from the server clock only.
2. **No client address is used.** The Next.js server no longer sends `X-Client-IP`, and Django no longer reads any client-address header. Next.js still drops any `X-Client-IP`, `X-Forwarded-For`, `X-Real-IP` or `Forwarded` the browser sent, so Django never sees one. `CLIENT_IP_SOURCE` and `DEV_CLIENT_IP` are gone.
3. **Office Networks and Work From Home are removed**, with their screens, endpoints and stored data (Office Networks, Work From Home dates, their notifications and the "Home" flag on Work Sessions). Past Work Sessions keep their times.
4. **Nothing about where someone was is stored or logged**, as before.

## Consequences

- Anyone may clock in from home or anywhere else; the office relies on trust until a stronger check comes.
- A later decision may add a way to prove a clock-in happened at the office (an installed clock-in app, or an attendance machine), controlled by the Platform Admin per office. It will be a new ADR, not a return of ADR 0004.
- ADR 0004 stays in this folder with its status "superseded by 0028".
