<div align="center">

# 🚀 Play-store-skill

### From "it builds" to "it's live on Google Play", with your AI agent doing the heavy lifting.

**A checklist-driven skill for launching and updating Android / Expo apps on the Play Store.** It keeps one info
sheet per project, writes your store listing, generates your Play screenshots with code, and walks you through
every Play Console click, while *you* stay in control of what actually gets submitted.

![Claude Code](https://img.shields.io/badge/Claude%20Code-skill-d97757)
![Claude.ai](https://img.shields.io/badge/Claude.ai-upload%20the%20zip-5ee7ff)
![Android](https://img.shields.io/badge/Android-Expo%20%2F%20EAS-3ddc84)
![License](https://img.shields.io/badge/license-MIT-ffd166)

</div>

---

## Why I made this

The first Play Store launch is a maze: sizes, limits, forms, signing keys, "why is Production greyed out?",
"why does the update say *Can't install*?". I went through it with my own apps, wrote down everything that
worked, and turned it into a skill. Now the next launch is a checklist instead of a mystery. These are the
lessons from my real projects, shared so yours go smoother.

## ✨ What it handles

| Stage | What the skill does for you |
|---|---|
| 📝 **Info sheet** | One `PLAYSTORE_INFO.md` per project (name, package, versions, colours, links) so nothing is rebuilt from memory |
| ✍️ **Store listing** | Title, short and full description with the right character counts, release notes, translations plan |
| 🖼️ **Play images** | 512 icon, 1024x500 feature graphic, phone screenshots, all **generated from HTML with code** so they re-render when your app changes |
| 🧩 **Icon family** | App icon, adaptive foreground/background, notification icon and splash from one logo |
| 🏗️ **Builds** | EAS `preview` APK for testing, `production` AAB for Play, with type-check and tests first |
| 🧭 **Play Console** | Exact menu paths for creating a release, the app-content forms and where to find things |
| 🔗 **Share links** | App signing SHA-256 and `assetlinks.json` for deep links that actually verify |
| 🩺 **After launch** | Install base, conversion, uninstall rate and what each number is telling you |
| 🪤 **Known traps** | "Can't install" after a test APK, Production greyed out on new accounts, Data safety mismatches, wording that gets rejected |

### Your safety rails

- It does the **code and file work itself**, but leaves the Play Console clicks to you.
- It **never uploads, submits or starts a build** unless you say so.
- It keeps a **"do not claim"** list so your listing never promises things the app doesn't do.
- Replies stay short: bullets, one decision at a time.

---

## ⚡ Install in 1 minute

### A) Claude Code (recommended)

Copy the `playstore-launch` folder from this repo into your skills folder:

```text
Windows :  %USERPROFILE%\.claude\skills\playstore-launch\
Mac/Linux: ~/.claude/skills/playstore-launch/
```

`SKILL.md` must end up directly inside that folder. Restart Claude Code. Done.

### B) Claude.ai (the website / desktop app)

1. Download **`playstore-launch.zip`** from this repo.
2. Open **Settings → Capabilities → Skills** (menu names move a little between versions) and **upload the zip**.
3. Switch the skill on.

### C) Let your AI agent do it

````text
Install the Play Store launch skill from https://github.com/Jay-Prajapati-IT/Play-store-skill

1. Download or clone the repo to a temporary folder.
2. Read playstore-launch/SKILL.md and tell me in two lines what it does.
3. Copy the playstore-launch folder (the one that contains SKILL.md) into my personal Claude skills folder:
   %USERPROFILE%\.claude\skills\   (Windows)  or  ~/.claude/skills/   (Mac/Linux).
   Do not overwrite anything else there. If a playstore-launch folder already exists, ask me first.
4. Confirm skills/playstore-launch/SKILL.md exists, then tell me to restart my assistant.
Do not change any other settings and do not send my files anywhere.
````

---

## 🗣️ How to use it

Open your assistant **inside your app's project folder** and just say what you want. It wakes up on its own when
you mention the Play Store. Try:

> *"I want to launch my Expo app on Google Play. Start the info sheet."*
> *"Write my store listing: title, short and full description."*
> *"Make the Play screenshots and the feature graphic from my app's screenshots."*
> *"I'm shipping version 1.0.3. What are the steps?"*
> *"Users say 'Can't install' on the update. Why?"*
> *"Set up assetlinks for my share links."*

It first asks what stage you are at (**first launch**, **listing update** or **app update**) and jumps to the
matching checklist.

## 📦 What is in this repo

```text
playstore-launch/
  SKILL.md                          the skill: stages, checklists, traps to avoid
  references/
    app-info-template.md            the PLAYSTORE_INFO.md sheet to fill in
    listing-template.md             title / short / full description + captions template
    play-assets-spec.md             every image size and text limit
    console-steps.md                what to click in Play Console
  scripts/render_html.py            HTML to PNG with headless Edge/Chrome (screenshots, feature graphic)
playstore-launch.zip                the same folder, ready to upload to Claude.ai
```

**Screenshot generator:** `python render_html.py page.html out.png 1080 1920` (use `1024 500` for the feature
graphic). It finds Edge or Chrome on its own; set `BROWSER_PATH` to point at another browser.

## 🧪 Good to know

- The build steps assume **Expo + EAS**, since that is how my apps are built. The listing, images, Play Console and
  post-launch parts work for **any** Android app.
- Play limits change now and then. The skill tells your assistant to re-check Google's help pages when something
  looks off.
- The examples in the templates use a made-up app, *WeatherPal*. Replace them with yours.

---

## 🤝 Feedback and ideas

Hit a Play Console surprise this checklist doesn't cover? Open an issue, I'll add it. More publishing skills for
this collection are coming.

Made by hand by **Jay**. Free to use, change and share under the [MIT license](LICENSE).
