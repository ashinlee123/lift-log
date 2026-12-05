# 健力日誌 (lift-log)

Offline-first PWA for a powerlifting log, served by GitHub Pages at
https://ashinlee123.github.io/lift-log/. Everything is in `index.html`
(vanilla JS, no build). Records live in the phone's localStorage and sync to
the owner's Google Sheet through the Apps Script in `Code.gs`.

## Every release must update BOTH copies

The owner uses the app on the phone and also keeps a Claude artifact copy:
https://claude.ai/artifact/N5Epth1yGT58Vtd6zfu2zm
Any change must ship to both so they stay the same version.

1. Edit `index.html`.
2. `python3 tools/bump_version.py` — bumps BUILD in index.html, version.json and the
   service-worker cache name together (the phone shows an update banner when
   version.json changes).
3. Commit and push to `main`; wait until https://ashinlee123.github.io/lift-log/version.json
   serves the new build.
4. `python3 tools/build_artifact.py <scratch>/lift-log-claude.html`, then publish that file
   to the artifact URL above (Artifact tool, `url` set to it).
5. Tell the owner the new version number; the 指南 page footer shows it in both copies.

Commit as `ashinlee123 <ashinlee123@users.noreply.github.com>`.
