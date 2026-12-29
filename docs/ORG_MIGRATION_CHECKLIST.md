# GitHub Organization & Zero-Downtime Migration Checklist (`reallyfastsoftware`)

## 1. Create the Organization (Web UI — ~30s)
1. Open https://github.com/account/organizations/new
2. Choose Free plan, Organization account name: **`reallyfastsoftware`** (verified available on 2026-12-29), contact email, personal/business account.
3. Optional CLI scope refresh if automating org repos/transfers from terminal:
   ```sh
   gh auth refresh -s admin:org
   ```

## 2. Bootstrap New Public Org Repositories (Zero Risk)
1. `reallyfastsoftware/.github` (public) — copy `docs/GITHUB_ORG_PROFILE_README.md` to `profile/README.md`.
2. `reallyfastsoftware/reallyfast-design` (public) — push `~/Code/reallyfast-design`, then flip `rfl_app` and `rfp_app` `rf_design` dep URL to `https://github.com/reallyfastsoftware/reallyfast-design`.
3. `reallyfastsoftware/reallyfastsoftware.com` (public) — push `~/Code/reallyfastsoftware.com` and attach Cloudflare Pages/Workers custom domain `reallyfastsoftware.com` + `www.reallyfastsoftware.com` redirect.

## 3. Zero-Downtime Transfer Order for Existing Suite Repos (from `seconds-0`)
> **Important:** Do NOT transfer `reallyfast-inbox` or `reallyfastpdf-releases` before updating GitHub App installations & Worker env vars!

1. **Private app source repos (low risk):**
   - Transfer `seconds-0/reallyfastlayout` → `reallyfastsoftware/reallyfastlayout`
   - Transfer `seconds-0/reallyfastpdf` → `reallyfastsoftware/reallyfastpdf`
   - Update local git remotes (`git remote set-url origin https://github.com/reallyfastsoftware/<repo>.git`).
2. **Feedback relay (`feedback.reallyfastsoftware.com`):**
   - Install the feedback GitHub App (or update fine-grained PAT) on the `reallyfastsoftware` org FIRST.
   - Transfer `seconds-0/reallyfast-feedback` → `reallyfastsoftware/reallyfast-feedback`.
   - Transfer `seconds-0/reallyfast-inbox` → `reallyfastsoftware/reallyfast-inbox`.
   - Immediately update `reallyfast-feedback` Worker `GITHUB_OWNER=reallyfastsoftware` + `apps.json` repo slugs, redeploy Worker, and smoke-test `POST /api/reports` + `/api/reports/poll`.
3. **Public releases & auto-update feeds:**
   - Transfer `seconds-0/reallyfastpdf-releases` → `reallyfastsoftware/reallyfastpdf-releases` (GitHub auto-redirects old `seconds-0/reallyfastpdf-releases` URLs as long as no repo of that name is recreated under `seconds-0`).
   - Create `reallyfastsoftware/reallyfastlayout-releases` (public) when ready for public Really Fast Layout DMG/Sparkle downloads.
