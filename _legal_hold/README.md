# Legal hold notes (reversible)

This folder records holds and live-only gaps for the 2027-01 legal gate. Nothing here deletes live URLs.

## Active flags

- `LEGAL_HOLD_ANALYTICS` (default `true` in `build.py`): GA4 (`G-TNS68J7G3M`) and the Cloudflare beacon are not fetched until Accept. Set to `false` only with owner approval.

## Live-only content

Cloudflare Pages is sometimes ahead of `main`. On 1 January 2027 the following URLs were live and missing from `main` before this branch:

- `/news/mauricio-pochettino-starts-andrey-santos-manchester-united-sunderland-premier-league/` — P0 fitness claim corrected on this branch; **must be ported to the live generator** before the next Pages publish.
- `/news/xabi-alonso-starts-chizaram-ezenwata-debut-ipswich-chelsea-premier-league/` — official Chelsea sources verified; ported for parity.

Related (not Dec 31, still live with secondary fan-account sourcing as of fetch):

- `/news/roberto-de-zerbi-leaves-omar-marmoush-out-tottenham-bournemouth-premier-league-physical-condition/` — open PR #45 already restores Tottenham/BBC primary sources; do not regress.

## Not held

- General news archive, tactics glossary, leagues hubs.
- Empty `ads.txt` (no AdSense script loaded).
