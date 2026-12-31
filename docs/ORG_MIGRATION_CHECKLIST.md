# GitHub Organization & Zero-Downtime Migration Checklist (`really-fast-software`)

1. Organization live at **`https://github.com/really-fast-software`**.
2. Public foundational repos pushed:
   - `really-fast-software/.github` (public) — org profile README (`profile/README.md`), org-wide bot-diagnosable Issue Forms (`.github/ISSUE_TEMPLATE/`), and `CONTRIBUTING.md` (issues welcome, external PRs closed).
   - `really-fast-software/reallyfast-design` (public) — shared Craft Design System (`tokens.json` → `rf_design` + `tokens.css`).
   - `really-fast-software/reallyfastsoftware.com` (public) — consumer homepage, `/how-it-works/`, and `/llms.txt` deployed on Cloudflare Workers Static Assets.
3. Optional repo transfers from `seconds-0/` (1-click in GitHub Settings → Transfer; GitHub auto-redirects old `seconds-0/*` URLs):
   - `seconds-0/reallyfastlayout` → `really-fast-software/reallyfastlayout`
   - `seconds-0/reallyfastpdf` → `really-fast-software/reallyfastpdf`
   - `seconds-0/reallyfastpdf-releases` → `really-fast-software/reallyfastpdf-releases`
   - `seconds-0/reallyfastlayout-releases` → `really-fast-software/reallyfastlayout-releases` (update `updater.blood`, `latest.json`, `install.sh`, and Homebrew cask immediately after transfer)
   - `seconds-0/reallyfast-feedback` & `seconds-0/reallyfast-inbox` (install GitHub App/token on `really-fast-software` first, update Worker `GITHUB_OWNER`, redeploy, and smoke-test `/api/reports`)
