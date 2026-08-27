# Pitfalls & known selectors

Hard-won findings from building the Shin-chan theme. Read before touching selectors or debugging a "didn't visually change" report.

## Compiled class names carry hash suffixes

WorkBuddy bundles CSS-Modules output. Source class names are hashed, e.g.:

| Source name | Compiled class in DOM |
|---|---|
| `headerIcon` | `_headerIcon_11ei8_43` |
| `headerIconHideable` | `_headerIconHideable_11ei8_51` |
| `statusIcon` | `_statusIcon_11ei8_426` |
| `statusIconSpin` | `_statusIconSpin_11ei8_438` |

Match them with **attribute substring selectors**, never exact class names: `[class*="headerIcon"]`, `[class*="statusIconSpin"]`.

Some class names are *not* hashed (global/dynamic): `conversation-item`, `conversation-agent-card`, `conversation-list-*`, `data-conversation-id`, and the status classes (`status-success`, `status-error`, …). These are plain strings concatenated in JSX.

## Session list structure (verified via decompilation)

```
<div data-conversation-id="..." class="conversation-item">   ← one row per session
  <div class="... conversation-agent-card ...">               ← the card
    <div class="... header ...">
      <span class="_headerIcon_... status-xxx">               ← status icon container
        <span class="_statusIcon_... _statusIconSpin_...">    ← the spinner (only when working)
          <LoaderIcon/>                                       ← green spinner
```

- `data-conversation-id` is the **most reliable anchor** for "a session row" — it is a data attribute present on every session row and never hashed.
- `conversation-item` / `conversation-pinned-item` is the wrapper class of that same row. It is the session list row, **not** a "todo menu". The confusion arose because its hover rule uses `var(--wb-todo-menu-bg-hover)` — that is just a shared variable name, not proof of a todo menu.

## Status class mapping (`STATUS_CLASS_MAP`)

| Status | Class on `headerIcon` | Icon |
|---|---|---|
| `planning` / `working` / `running` | `status-success` | green `LoaderIcon` (spins) |
| `pending` | `status-warning` | yellow pending icon |
| `completed` | `status-completed` | grey check |
| `failed` / `error` / `terminated` / `killed` | `status-error` | red error icon |
| `archived` | `status-secondary` | grey |

Note the counter-intuitive part: **`status-success` means "in progress", not "done"** — it is the green working spinner.

The only reliable "working" signal at the icon level is `statusIconSpin` (rotation class), which is set only when `WORKING_STATUSES.has(status)` is true (working/planning/running). Use `:has([class*="statusIconSpin"])` to detect "currently generating" without mis-hitting completed/failed rows.

## Anchor selection rule (the #1 lesson)

**Pick the anchor from WorkBuddy's own CSS/JS, never guess.** If a native rule already targets the element you care about, that class is confirmed to exist at runtime. Example: the native rule `.conversation-agent-card [class*="headerIcon"]:has([class*="statusIcon"]) { display: inline-flex !important }` proves `conversation-agent-card` and `headerIcon` exist — anchor on those.

Three mistakes made in sequence, in order of "looked right but was wrong":
1. Used `.conversation-list-tab-row` as the session row — it is actually the **todo/tab menu**.
2. Used `.conversation-item:has(...)` and concluded `conversation-item` was a todo menu because of the `--wb-todo-menu-*` variable — it is actually the session row (see above).
3. Assumed `status-success` meant "completed" — it means "working".

## Runtime inspection is usually impossible

- `Cmd+Option+I` often does nothing (WorkBuddy disables the default DevTools shortcut).
- The Electron processes listen on localhost ports (e.g. 18488, 58xxx) but those are **not** CDP endpoints (`/json` returns Not Found / No mapping).
- `ps aux` and `osascript` System Events are blocked by macOS permissions (`operation not permitted`, `-609`).

Consequence: prefer selectors proven by WorkBuddy's own CSS/JS, and when a change "didn't visually apply", verify by extracting `shinchan-skin.css` back out of the installed `app.asar` (via `@electron/asar`) and checking the rule text — that confirms whether the patch landed, even when you can't see the DOM.

## Other gotchas

- **`* { color: white !important }`** on the top bar also bleeds onto injected elements (e.g. a toggle button's text). Any color set on a self-injected child needs `!important` and higher specificity than the wildcard rule.
- **Negative `top` values** (`top: -90px`) rely on ancestors having `overflow: visible`; session/chat views may clip them while the home page shows them. Prefer positive offsets or `position: fixed` for out-of-container stickers.
- **`originalSha256 == patchedSha256`** in the install receipt is a known display quirk when Electron/macOS re-signs or re-touches the asar; it does not mean the patch failed. Extract the CSS/JS from the installed asar to confirm real content.
- **`npm ci` requires an existing lockfile.** The template ships without one; the first `install.sh` run does `npm install --ignore-scripts` to generate `node_modules` + lockfile, then later runs use `npm ci`.
- The installer cleans only `*-skin.css` / `*-skin.js` between runs; leftover PNGs from removed slots stay in the asar as harmless dead files unless the patch script is extended to prune them.
