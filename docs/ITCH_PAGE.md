# itch.io page kit for VOLTEDGE

Everything to paste into **itch.io → Dashboard → Create new project**.

## Basics

| Field | Value |
|---|---|
| Title | `VOLTEDGE` |
| Project URL | `voltedge` |
| Short description / tagline | `One cut. No mercy. No end. Endless neon arcade action with a CRT glow.` |
| Classification | Games |
| Kind of project | **HTML** (you can play it in the browser) |
| Release status | Released (or In development) |
| Pricing | Free, or "No payments" / "Donate", your call |

## Uploads

| File (from `dist/`) | Settings |
|---|---|
| `VOLTEDGE-web.zip` | ✅ *This file will be played in the browser* |
| `VOLTEDGE-1.0.0-win-portable.exe` (no install, best for itch) | ✅ Windows |
| `VOLTEDGE-mac.zip` | ✅ macOS |
| `VOLTEDGE-1.0.0-linux.AppImage` | ✅ Linux |
| `VOLTEDGE-android.apk` | ✅ Android |

Or let the GitHub workflow push them with butler (set repo secrets `BUTLER_API_KEY` and `ITCH_TARGET = yourname/voltedge`), or by hand:

```bash
butler push dist/VOLTEDGE-web.zip yourname/voltedge:html5 --userversion 1.0.0
butler push dist/VOLTEDGE-mac.zip yourname/voltedge:mac --userversion 1.0.0
```

## Embed options

| Setting | Value |
|---|---|
| Embed in page | Manually set size: **960 × 540** |
| Mobile friendly | ✅ Orientation: **Landscape** |
| Automatically start on page load | ❌ (click to launch keeps audio working) |
| Fullscreen button | ✅ |
| Enable scrollbars | ❌ |
| SharedArrayBuffer support | ❌ (not needed) |

## Details

- **Genre:** Action
- **Tags:** `arcade`, `retro`, `neon`, `synthwave`, `cyberpunk`, `roguelite`, `procedural-generation`, `fast-paced`, `high-score`, `one-hit-kill`, `pixel-art`, `crt`, `controller-support`
- **AI generation disclosure:** answer honestly for your project. The code was written with AI assistance; no AI-generated images or audio files (all art and audio are procedural code).
- **App store links / Community:** optional. Comments are recommended for an arcade game.
- **Average session:** A few minutes
- **Inputs:** Keyboard, Mouse, Xbox controller, Playstation controller, Touchscreen
- **Accessibility:** Configurable (CRT toggle), Subtitles not needed (no dialogue)
- **Languages:** English
- **Made with:** HTML5 (choose "HTML5")

## Images

| Slot | File |
|---|---|
| Cover image (630×500) | `press/itch_cover_630x500.png` |
| Screenshots (in this order) | `02_gameplay.png`, `06_volt_strike.png`, `05_gameplay_vault.png`, `03_level_select.png`, `04_skins.png`, `07_level_clear.png`, `01_title.png` |
| Banner (Edit theme → Banner) | `press/banner_1600x400.png` |
| Background (optional) | `press/keyart_1280x720.png`, set to "fill", 60% dimmed |

## Theme (Edit theme)

| Setting | Value |
|---|---|
| Layout | Embed on left, sidebar on right (or "Wide" for a bigger game) |
| Background | `#06040c` |
| Background 2 (inner column) | `#0d0a1d` |
| Text | `#d8e2ff` |
| Link | `#00f0ff` |
| Button | `#ff2a85` (button text `#ffffff`) |
| Border | `#23264a` |
| Header font | "Press Start 2P" (or "VT323"), size 32 |
| Body font | "Space Mono", size 16 |

## Description (paste into the description editor)

> Tip: the itch editor accepts this Markdown-ish text; use the heading and list buttons if it doesn't format automatically.

---

**You die in one hit. So does everyone else.**

VOLTEDGE drops you into an endless stack of procedurally generated neon rooms. Cut bullets back at whoever fired them, hook across the room, slow time to a crawl, and chain kills into combos while the CRT hums. Every room is new. Every run ends. Your initials go on the board.

### ► MODES
- **ENDLESS RUN**: infinite procedural rooms. 3 lives, a 1UP every 5 rooms, random room modifiers (LOW-G, BLACKOUT, OVERDRIVE) that multiply your score, and a top-10 arcade table.
- **DAILY RUN**: one seeded run per day, the same rooms for everyone.
- **ZEN MODE** (bonus): no death, no clock, enemies never fight back. Just flow.
- **BOSSES**: every 10th room. The Warden, the Hydra gunship and the Halcyon Core.
- **UPGRADES**: pick 1 of 3 perks after every room. Build a different run each time.
- **STORY**: a pixel-art intro and ending told in animated still shots.
- **LEVEL SELECT**: 30 fixed levels with par times. Beat the clock for an **S-RANK**.
- **SKINS**: 10 suits to unlock by going deeper, killing more and ranking higher.

### ► TOOLS OF THE TRADE
- **CUT**: one slash, one kill. Time it right to deflect bullets back at the shooter.
- **ARC HOOK**: grapple to walls, or hook an enemy and yank yourself into the kill.
- **OVERCLOCK**: slow time to read the red laser sights.
- **VOLT STRIKE**: fill the meter with style kills, then chain-teleport through everything on screen.
- Roll through lasers, kick doors into faces, throw bottles, light barrels, bounce off jump pads.
- **STYLE RANK**: climb from D to SSS for a score multiplier. The last kill of each room plays a slow-mo kill cam.

### ► KNOW YOUR ENEMY
Gunners, bruisers, shield bulwarks, ceiling sentries, sniper **drones** and teleporting **blinkers**. From room 8, gold-crowned **elites** react faster and are worth double. 8 sectors, including open arena halls.

### ► FEATURES
- Real CRT filter: curved tube, scanlines, bloom, aperture grille (press **V** to toggle).
- Synthwave soundtrack generated live in the browser.
- Keyboard + mouse, **any controller**, or **touch**.
- Plays in the browser, or download for Windows, macOS, Linux and Android.

### ► CONTROLS
`A/D` move · `W/Space` jump · `Click` cut · `Ctrl` roll · `Q` hook · `Shift` overclock · `F` volt strike · `E` item · `R` retry · `Esc` pause · `V` CRT · `M` sound
Controller: `A` jump · `X` cut · `B` roll · `RB` hook · `RT` overclock · `LB` volt · `Y` item

---
