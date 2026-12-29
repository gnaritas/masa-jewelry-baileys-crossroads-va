# DEPLOY — Masa Jewelry (Baileys Crossroads / Falls Church VA)

Card t_a3008add · built 2026-12-28 · slug `masa-jewelry-baileys-crossroads-va`

## Live targets
- Demo (pitch URL, canonical): https://masa-jewelry-baileys-crossroads-va.firstdayopen.com
  (wildcard-router, fleet-3 service eccdd8a1; map entry commit e4878d5; router healthz mapped:188)
- Service origin (fallback / funnel canonical): https://masa-jewelry-baileys-crossroads-va-production.up.railway.app
- Railway: fleet-1 project 5be9a2cb-4597-48ed-9368-e8fb587aa71b, service 8a32c2da-67c9-4dff-a8e3-d3aa2647ac86,
  domain e1b3c819-7bfc-46ec-b7db-10fecbed3acb (targetPort 8080), env production f96cf84f-dc58-422f-af76-fa6d5e9e79e1
- GitHub: https://github.com/gnaritas/masa-jewelry-baileys-crossroads-va (public)
- lane.db: deploys + services rows recorded; export/verify IDENTICAL x5 (188 slugs)

## Redeploy
    cd ~/.hermes/projects/websites/sites/masa-jewelry-baileys-crossroads-va
    # token env via scratch loader (harness redactor eats inline $(cat)):
    python3 ~/.hermes/profiles/websites/cache/scratch/railway_run.py railway up -d -y \
      -p 5be9a2cb-4597-48ed-9368-e8fb587aa71b -e production -s masa-jewelry-baileys-crossroads-va

## Pages (9)
/ · /collections · /necklaces-chains · /rings-bracelets-earrings · /about · /contact · /privacy · /thanks · /404
sitemap/robots/favicon/style/og.png/pixel.gif all live. Demo noindex: meta on every page + X-Robots-Tag header.

## Facts base (rule 3 — verified only, sources on card t_a3008add)
Address 5900-A Leesburg Pike, Glen Forest Shopping Center, Falls Church (Bailey's Crossroads) VA 22041;
Middle Eastern gold: necklaces, rings, bracelets, earrings, pendants, chains from Lebanon/Jordan/Turkey;
offshoot of Dearborn Jewelry & Gold Factory (MI+TX); opened 2026-12-24 (IG post); IG @masajewelrydmv;
phone (703) 373-2362 (TikTok snippet + IG post); marketing director Ahmed Suleiman (Annandale Today).
OMITTED (unknown): hours, prices, owner names.

## Photos (photos-first, ruling 2026-12-03)
GBP harvest 2026-12-28: 5 photos, receipt photos/photos_receipt.json (matched "Masa Jewelry by Dearborn
Jewelry & Gold Factory", addr match). Vision-checked all 5 (MASA JEWELLERS box, MASA bags, showroom,
gold trays — no foreign signage). Injected 4 (a1c63c8), resized 2+3 under 150KB. NOTE: build_pages.py
regeneration WIPES the injected gallery block — re-run shop_photos_inject.py after any regen.

## Funnel
server.js clone of plantology lineage: bare OPEN/CLICK/CONTACT console.log lines, qOf(req) URLSearchParams,
/open 43B gif, contact POST → Brevo htmlContent/textContent → 303 /thanks (proven 303 at deploy).
BREVO_API_KEY fingerprint cffe2fd403422f54 == plantology live var.
