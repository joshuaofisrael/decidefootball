# Legal gate report — decidefootball.com (2027-01-01)

Branch: `legal-gate-2027-01` · Draft PR only · Do not merge · Do not deploy · Cloudflare untouched.

## Overlapping open PRs

| PR | Title | Base ← Head | Note |
|---|---|---|---|
| [#45](https://github.com/joshuaofisrael/decidefootball/pull/45) | Restore published stories and add a sourced substitutions guide | `main` ← `cursor/quality-restore-and-guides-9a4f` | Pending; restores live archive + Marmoush primary sources |
| [#46](https://github.com/joshuaofisrael/decidefootball/pull/46) | Rebrand as IFAB laws and competition formats lookup | `#45` branch ← `cursor/rules-lookup-rebrand-b74d` | Pending; **stacked on #45** |
| Also open | #44 tactics lab, #43 content depth, #42 restore published | various | Lower overlap with this accuracy/consent gate |

This gate branches from current `main`, not from #45/#46.

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved / owner |
|---|---|---|---|---|---|---|---|
| decidefootball.com | https://decidefootball.com/news/mauricio-pochettino-starts-andrey-santos-manchester-united-sunderland-premier-league/ | Dec 31 manager/player-fitness story stated Mount missed for a fitness issue using secondary reporting; no official club/presser confirmation found | P0 | Live HTML 2027-01-01: “Sports Mole reported that Mount missed out because of a fitness issue”; sources Chris Wheeler X + Sports Mole + Sky; `manutd.com` news URLs HTTP 403 | Ported corrected article to repo: fitness claim labelled **Reported**; medical certainty removed; correction note + `CORRECTIONS_LOG.md`; timestamped links kept | Build OK; link check on changed page sources HTTP 200 for Sports Mole & Sky; Man Utd still 403 | Live Pages still serves pre-correction HTML until owner ports/publishes — **Joshua**. Official Man Utd text not readable via bot — **qualified editor** re-check when club page accessible |
| decidefootball.com | https://decidefootball.com/news/xabi-alonso-starts-chizaram-ezenwata-debut-ipswich-chelsea-premier-league/ | Live-only Dec 31 selection story | P0 (accuracy check) | Chelsea X + chelseafc.com Alonso comments + match report | Verified official links; ported as **Announced**; no unsupported fitness invention | Chelsea URLs fetched 200 on check | Live/repo parity until publish — **Joshua** |
| decidefootball.com | sitewide (`index.html` et al.) | GA4 `G-TNS68J7G3M` and Cloudflare beacon loaded with no Accept/Reject gate | P0 | Live home + repo `build.py` unconditional `gtag/js` + beacon | Consent banner; scripts load only after Accept; Reject/GPC keep off; Cookie settings withdraw; Consent Mode defaults denied; `page_location` stripped | Playwright consent test (US + EEA-like + GPC) — see below | Certified CMP still absent if personalised ads added later — **Joshua**. Real geo-IP not simulated |
| decidefootball.com | `/privacy/` (repo vs live) | Repo privacy claimed ads may show + Google-certified CMP; live said no ads; neither matched gated behaviour | P1 | Repo `build.py` privacy string vs live privacy fetch 2027-01-01 | Privacy rewritten to match gated GA4/CF, no AdSense, equal Accept/Reject, GPC | Privacy link + text assertions in legal-pages check | Counsel review of privacy wording — **counsel** |
| decidefootball.com | `/terms/`, `/editorial-policy/`, `/image-policy/` | Fantasy/betting disclaimer weak; announced/reported/confirmed not explicit; crests/photos/footage rights not spelled out | P1 | Short terms; image policy lacked crest/footage ban | Terms “Not advice” + IP; editorial labels; image policy + `license-manifest.csv` | Legal-pages check pass | Brand/DBA/trademark clearance — **counsel** |
| decidefootball.com | `/fantasy`, `/fpl`, … | Former fantasy surfaces | P1 | Live `/fantasy/` → 404 page | `_redirects` 404 mappings; terms disclaimer | Path listed in redirects file | Confirm Pages honors `_redirects` on next approved deploy — **Joshua** |
| decidefootball.com | article images / logo / icon | Rights inventory | P1 | All article images figcaptioned AI-generated; no crest/photo/footage files in `assets/img` | `license-manifest.csv` (65 rows); AI labels retained | Manifest present; spot-check captions | AI vendor/commercial licence paperwork **none found** in repo — **Joshua** |
| decidefootball.com | https://decidefootball.com/news/roberto-de-zerbi-leaves-omar-marmoush-out-tottenham-bournemouth-premier-league-physical-condition/ | Live still cites GF_PULSE / FootyBriefX fan accounts for fitness quotes | monitor | Live fetch 2027-01-01 | Not rewritten on this branch (not Dec 31); #45 already has Tottenham/BBC sources | Noted only | Land #45 or port — **Joshua** |
| decidefootball.com | `/about/`, `/contact/`, `/newsletter/` | Operator naming / contact | no finding | LLC named on about/privacy/terms after rebuild; contact `hello@decidefootball.com` | LLC line in footer | Legal-pages check | Monitored inbox process — **Joshua** |
| decidefootball.com | AdSense / ads.txt | Unverified ads | no finding | `ads.txt` empty; no `adsbygoogle` on live home | Left empty; privacy says no ads | Consent test: no pagead/doubleclick before/after reject | If ads enabled: certified CMP — **Joshua** |
| decidefootball.com | Home + 2 key pages a11y | WCAG target | monitor | axe-core automated only | axe run on `/`, Dec 31 corrected article, `/privacy/` | `/privacy/` **no finding** (0 violations). Home: pre-existing `link-in-text-block` (card titles). Article: pre-existing `.tag` contrast + source-list `target-size` | Manual keyboard/screenreader — **qualified engineer**; automation ≠ conformance |

## Tests run

| Test | Result |
|---|---|
| `python3 build.py` | `built 83` |
| Consent Playwright (local US, EEA-like de-DE/Berlin, GPC) | **Pass**: zero `gtag/js` / `google-analytics` / `beacon.min` / ads requests before Accept and after Reject; GPC blocks Accept. Live baseline still loads GA4+beacon with no banner. Details: `tests/consent_results.json`. Real geo-IP not simulated; Sec-GPC header alone is not readable in static JS — `navigator.globalPrivacyControl` honored. |
| axe-core (home, Dec 31 article, privacy) | privacy: 0; home: link-in-text-block; article: color-contrast + target-size on pre-existing tag/source UI — `tests/a11y_results.json` |
| Legal pages check | `legal_pages_check: 0 issues` |
| Link check (changed pages) | Sports Mole 200, Sky 200, Chelsea 200, X posts 200, Man Utd news **403** — `tests/link_check_results.json` |
| License manifest | `license-manifest.csv` (65 rows) |

### Unverified / residual

- No claim of zero risk or legal compliance.
- Live Cloudflare Pages remains ahead until an approved publish.
- Man Utd official wording for Mount unavailability not retrieved (HTTP 403).
- AI illustration model/provider licence: none found in repo.
- Google-certified CMP: not deployed (acceptable while no personalised EEA ads).
