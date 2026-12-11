# Setup (one-time)

Three connections: DataForSEO, Google Search Console, and Google Analytics 4. Budget ~15 minutes.

## How the connections work (the model)
- **Search Console + Analytics 4** → connect with **Google Cloud** (one OAuth project, steps below). This is what powers the audit's index, keyword, traffic and conversion data.
- **Google Business Profile** → the audit *reads* it for free via **DataForSEO** (no GMB access or developer approval needed, that's how `gbp.py` works). For the *delivery* phase (posting, pulling Instagram into GBP, frequent updates), connect the client's GBP through **Zernio** (https://zernio.com/googlebusiness), it handles GBP posting + Instagram→GBP reposting + data without you becoming a Google API developer.

So: GSC + GA4 = Google Cloud OAuth; GBP audit = DataForSEO (read); GBP automation = Zernio (write/post).

---

## 1. DataForSEO
1. Create an account at https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f and add credit.
2. Copy your API login + password from **API Access**.
3. Put them in `.env` (`DATAFORSEO_USERNAME`, `DATAFORSEO_PASSWORD`).

DataForSEO powers Lighthouse, ranked keywords, competitor discovery, and backlink/authority data.

---

## 2. Google Cloud project (shared by GSC + GA4)
You need one Google Cloud project with the right APIs on and an OAuth client.

1. Go to https://console.cloud.google.com → create a project (e.g. `local-seo-audit`).
2. **Enable these APIs** (APIs & Services → Library, search + Enable each):
   - Google Search Console API
   - Google Analytics Data API
   - Google Analytics Admin API
3. **OAuth consent screen** → External → add your own email as a **Test user**.
4. **Credentials → Create credentials → OAuth client ID → Desktop app.** Download the JSON.
5. Save the downloaded file somewhere stable, e.g.:
   ```bash
   mkdir -p ~/.config/local-seo-audit
   cp ~/Downloads/client_secret_*.json ~/.config/local-seo-audit/ga4-client-secret.json
   cp ~/Downloads/client_secret_*.json ~/.config/local-seo-audit/gsc-client-secret.json
   ```
   (The same OAuth client works for both; the scripts keep separate token files.)

> Important: the Google account you authorize with must have access to the **client's** GSC property and GA4 property (ask the client to add you as a user, or use your own account if you manage them).

---

## 3. Authorize Search Console
The first GSC call opens a browser for consent. To authorize and list your properties:
```bash
python scripts/gsc_audit.py --property sc-domain:theirsite.com --recon
```
If you haven't built a GSC token yet, generate one the same way GA4 does (the included `gsc_auth.py` reads `GSC_TOKENS` / `GSC_CLIENT_SECRET`). Find the exact property string by listing sites, `gsc_auth.list_properties()`.

---

## 4. Authorize GA4
```bash
python scripts/ga4_auth.py
```
- A browser opens → sign in → approve. (If you see "app isn't verified", click **Advanced → Continue**, it's your own project.)
- On success it lists every GA4 property you can access. Copy the `properties/NNNNNNN` id for the client.
- The token is saved (with a refresh token) so you won't be asked again.

---

## You're ready
Confirm everything works:
```bash
python scripts/ga4_audit.py --property properties/NNNNNNN --out /tmp/ga4.json
python scripts/dfs_intel.py --domain theirsite.com --location 2036 --keywords "service city" --out /tmp/dfs.json
```
`--location` is the DataForSEO location code (2036 = Australia, 2840 = USA, 2826 = UK). Then run the full audit per SKILL.md.
