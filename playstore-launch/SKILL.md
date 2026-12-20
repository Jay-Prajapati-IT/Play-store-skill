---
name: playstore-launch
description: Take an Android/Expo app from "built" to "live and updated on Google Play". Covers the info sheet to fill in, store listing text (title, short and full description, Hindi/Gujarati-style translations), Play screenshots and feature graphic generated with code, app icon sizes, EAS test APK and production AAB builds, Play Console release, Data safety, App signing SHA-256 for share links/deep links, and post-launch checks. Use this whenever the user mentions Play Store, Play Console, store listing, screenshots, feature graphic, publishing an update, versionCode, AAB, APK for testing, "Can't install" on update, assetlinks, or wants to launch a new app, even if they only name one of these steps.
---

# Play Store launch and update

This skill packages what worked when an Expo / React Native app (EAS builds) went from test builds to Google Play and then shipped its first update. Use it as a checklist and keep one info sheet per project so nothing is rebuilt from memory.

## How to work

1. **Create the info sheet first.** Copy `references/app-info-template.md` into the project as `PLAYSTORE_INFO.md` and fill what you can from the code (`app.json`, `eas.json`, theme file, existing docs). Ask the user only for what is missing. Everything later reads from this sheet, so it stays the single source of truth. Update it after every release (current Play version, status, what is in review).
2. **Find the stage.** Ask or check: first launch, listing update, or app update? Then jump to the matching section below.
3. **Do the code and file steps yourself; leave the Play Console clicks to the user** unless a browser tool is connected and the user asks. Never upload or submit to Play Console without the user saying so. Give them short numbered steps with exact menu names.
4. **Keep replies short and organized.** Store owners are busy: bullets, one decision at a time, no surprise extra features.

## Stage A: first launch checklist

Read `references/play-assets-spec.md` for exact sizes and limits. In order:

1. Info sheet filled (name, package, version, contact email, privacy policy URL, colors, fonts).
2. Listing text written and counted against limits (`references/listing-template.md`).
3. Images: 512x512 icon, 1024x500 feature graphic, 2-8 phone screenshots. Generate with code (see "Images" below) so they can be re-rendered when the app changes.
4. Test build installed on a real phone and checked (EAS `preview` profile, APK).
5. Production build (EAS `production` profile, AAB). EAS bumps `versionCode` itself when `autoIncrement` is on; commit that change.
6. Play Console: app content forms (Data safety, content rating, target audience, ads declaration), then Production release with the AAB and release notes. See `references/console-steps.md`.
7. After approval: App signing SHA-256 into the server's assetlinks if the app uses share links or deep links.

New personal developer accounts may be blocked from Production until a closed test has run (about 12 testers for 14 days). If Production is greyed out, upload the same AAB to Closed testing.

## Stage B: update checklist

1. Bump `version` in `app.json` (user-facing, e.g. 1.0.2). `versionCode` must be higher than any uploaded build; let EAS auto-increment.
2. Commit, then build: `npx eas-cli build -p android --profile production --non-interactive --no-wait`. Watch the build in the background and give the user the `.aab` link when it finishes.
3. User uploads in Play Console (Production, Create new release, upload, release notes, Save, then Publishing overview, Submit for review). Before saying "fine", read their preview screen: bundle version, devices lost (should be 0 everywhere), size change, release notes, rollout percentage.
4. If Managed publishing is on, remind the user to click Publish after approval.
5. Update the info sheet.

## Images

Real screenshots from the running app beat mockups. Generate the framed Play images from HTML so they can be re-rendered:

- Crop the phone status bar off raw screenshots first.
- Build one HTML layout per screenshot (caption on top, phone image below, brand colors, the app's font embedded from a local `.ttf`).
- Render with headless Edge or Chrome using `scripts/render_html.py` (`python render_html.py page.html out.png 1080 1920`).
- Same caption position, font and colors on every image. 4-6 word captions that name the benefit ("Live GMP", "Allotment in 1 tap").
- Check every output by eye before handing it over (clipped text and wrong crops are the usual failures).

Icon family from one logo: 1024 app icon (logo about 70% of width, plain background), adaptive foreground (logo about 55-60% on transparent), adaptive background (plain color), monochrome white notification icon on transparent, splash. Image generators often fake transparency; if they do, remove the background with a proper tool.

## Builds and testing

- `preview` profile gives an installable APK for testing; `production` gives the AAB for Play.
- Run `npx tsc --noEmit` and the project tests before any build.
- A test APK is signed with the EAS upload key, Play-delivered builds with Play's app signing key. Android refuses to update one over the other, so a phone with the test APK shows "Can't install" in the Play Store. Uninstall the test APK, then install from Play. Real users who installed from Play are not affected.
- Never start a build unless the user says to; they may still have updates to add.

## Share links and deep links

Android App Links need the server's `/.well-known/assetlinks.json` to list the SHA-256 of every key the installed app may be signed with: the EAS upload key (read it from the test APK) for test builds and Play's **App signing key certificate** for store installs. In the new Play Console it is under **Protected with Play, then Play Store protection, then App signing** (it also shows ready-made Digital Asset Links JSON at the bottom of that page). Verify with Google's `digitalassetlinks.googleapis.com/v1/assetlinks:check`; Google caches the old file for up to an hour. Phones check links at install time, so reinstall after changing the file.

## After launch

- Play Console app dashboard: **Install base** under Test and release is the share of active devices on the newest version; Statistics has installs by version. Numbers lag 1-2 days.
- Listing conversion, first opens vs installs, uninstall rate and rating count tell you where growth is stuck (first opens below about 50% of installs means onboarding or notification-permission problems).
- Reply to reviews within a day. Add translated listings (Hindi, Gujarati and others for India) as a separate task.

## Mistakes to avoid

- Sending anything to Play Console, or running a build, without the user asking.
- Setting a git author only for one commit when the machine has none: reuse the repo's existing author via `-c user.name=... -c user.email=...`; never change global config.
- A port already used by another project: do not kill the other project's server; start yours on another port.
- Claiming features in marketing copy that are not shipped, or investment-advice style wording in finance apps. Keep a short "do not claim" list in the info sheet.
