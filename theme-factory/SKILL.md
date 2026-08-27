---
name: workbuddy-theme-factory
description: Generate a complete macOS WorkBuddy (Electron) custom skin/theme project from a theme name, a color palette, and transparent PNG assets. Scaffolds the full patcher/installer pipeline (patch/install/restore scripts, skin.css, notify.js) from a bundled template. Use this when a user wants to create, generate, or build a WorkBuddy skin/theme/主题/皮肤 from scratch, or turn character artwork (e.g. Chiikawa, Shin-chan) into an installed WorkBuddy theme.
description_zh: WorkBuddy 主题/皮肤工厂
description_en: WorkBuddy theme factory
disable: false
agent_created: true
---

# WorkBuddy theme factory

Generate a complete, installable WorkBuddy skin project from three inputs: a theme name, a color palette, and transparent PNG assets.

## When to use

Use this when the user wants to create a WorkBuddy skin/theme from scratch, or turn a set of character/illustration images into an installed theme. Typical triggers: "帮我做一个 XX 的 WorkBuddy 皮肤", "generate a WorkBuddy theme for <character>", "把这个角色做成皮肤".

The bundled template is derived from a working Shin-chan theme and produces a project with the exact same patching pipeline (asar patch + atomic replace + backup + restore). It targets macOS WorkBuddy (`/Applications/WorkBuddy.app`).

## Workflow

### 1. Gather the three inputs

Ask for, or infer, exactly three things:

- **Theme name / slug** — a lowercase hyphen identifier used for file names and package name (e.g. `chiikawa`, `shinchan`, `lipu`).
- **Color palette** — at minimum a primary color (top bar / buttons) and an outline ("ink") color. Optional: primary hover/active, an accent highlight. If the user only says "确认主题色" (confirm the theme color), ask for the primary color and outline color specifically.
- **Transparent PNG assets** — the character/decoration images. For how to clean/verify them (alpha, background removal, edge-connected flood fill), load the `workbuddy-theme-asset-preparation` skill and follow it. Do NOT embed user JavaScript; the theme is CSS + a fixed notify.js scaffold.

Map the PNGs to the ten fixed slots documented in `references/slot-mapping.md`. Read that file before mapping assets.

### 2. Scaffold the project

Run the bundled generator script:

```bash
python3 /Users/xiruizuo/.workbuddy/skills/workbuddy-theme-factory/scripts/scaffold_theme.py \
  --slug <slug> \
  --display-name "<display name>" \
  [--prefix <css-prefix>] \
  [--color-primary "#RRGGBB"] \
  [--color-primary-hover "#RRGGBB"] \
  [--color-primary-active "#RRGGBB"] \
  [--color-accent "#RRGGBB"] \
  [--color-ink "#RRGGBB"] \
  [--assets-dir /path/to/pngs] \
  [--output /path/to/output]
```

- `--slug` and `--display-name` are required.
- `--prefix` defaults to the slug; it becomes the CSS variable prefix (`--<prefix>-red`, `--<prefix>-ink`, …).
- Color flags are optional; omitted ones keep the template default. Only the primary and ink colors matter most for a distinct look.
- `--assets-dir` copies PNGs that are already named after their slot into `theme/`. Missing slots are reported and safe to leave empty (the skin still installs; those decorations simply won't appear).
- Output defaults to `./<slug>-theme`.

Use the managed Python runtime for the script (see the runtime rules in the environment); the script only needs the standard library.

### 3. Verify before installing

- Confirm every referenced asset slot is either present in `theme/` or intentionally omitted.
- Confirm the generated `install.sh` asset list matches the PNGs actually present.
- Confirm the color block at the top of `theme/<slug>-skin.css` uses the user's palette (edit the Design Tokens manually for any token the flags didn't cover).
- For a first-time scaffold, prefer installing into the user's real WorkBuddy only after they confirm the output looks right. The install patches `/Applications/WorkBuddy.app/Contents/Resources/app.asar` and backs up the original.

### 4. Install

```bash
cd <output> && ./install.sh
```

Then tell the user to **Cmd+Q fully quit WorkBuddy and reopen** — the running Electron processes hold the old asar, so the skin only appears after a full restart. To revert: `./restore.sh <backup app.asar path>`.

## Pitfalls (high-signal, read before doing anything fancy)

- **Never hardcode UI selectors blindly.** WorkBuddy's compiled class names carry hash suffixes (e.g. `_headerIcon_11ei8_43`); match them with attribute substring selectors (`[class*="headerIcon"]`). Read `references/pitfalls.md` for the full list of known selectors and the mistakes already made.
- **Pick the anchor class from WorkBuddy's own rules**, not by guessing. If a native CSS rule already targets the element (e.g. `.conversation-agent-card [class*="headerIcon"]`), that class is confirmed to exist at runtime — use it as the anchor.
- **DevTools may be disabled** (`Cmd+Option+I` may do nothing) and the Electron CDP port may be closed; runtime DOM inspection is often impossible. Prefer selectors proven by WorkBuddy's own CSS/JS over experimental ones.
- The install script requires Node.js ≥ 22 and `@electron/asar`; it installs the dependency itself on first run via `npm ci`.
- An `originalSha256 == patchedSha256` in the install receipt is a known display quirk and does not mean the patch failed; verify the actual asar content instead.

## References

- `references/slot-mapping.md` — the ten asset slots and the full color token table.
- `references/pitfalls.md` — known UI selectors, status class mapping, and the mistakes to avoid.
