# Play Console steps (what the owner clicks)

Menu names shift between Console versions. If something is missing, use the search box, or open the left menu by hovering the icon.

## Create a production release
1. Open the app, then **Test and release, then Production, then Create new release**.
2. Upload the `.aab` (EAS production build). Release name `<version> (<versionCode>)`, for example `1.0.2 (3)`. It is only a label.
3. Paste release notes (max 500 characters per language).
4. **Next**, then read the preview page: new bundle version, "devices no longer supported" should be 0 everywhere, size change, release notes, rollout percentage (100% is fine for small apps).
5. **Save**, then **Publishing overview, then Submit changes for review**. Wait for "Changes in review". Do not click "Remove changes".
6. If Managed publishing is on, click **Publish** after approval.

## Store listing changes
**Grow users, then Store presence, then Main store listing** (and Custom listings for translations). Updated text and images go through review with the next submission.

## App content forms (first launch)
Data safety, content rating, target audience, ads declaration, app access, privacy policy URL, news/health/finance declarations where they apply. The Data safety answers must match the app and every SDK in it (analytics, crash reporting, push).

## Where things are
- **Install base and version split:** app dashboard, Test and release card, and the Statistics bar-chart page (installs by app version).
- **App signing key (SHA-256):** **Protected with Play, then Play Store protection, then App signing**. Copy "App signing key certificate" SHA-256, not the Upload key.
- **Crashes / ANR / rating:** Monitor and improve card on the dashboard.
- **Contact email shown on the store page:** Store settings.

## Typical blockers
- Production greyed out on a new personal account: run a closed test first.
- "Can't install" on a phone that had the test APK: uninstall and install from Play.
- Update shows "in review" for days: normal for first releases; wait for the email.
