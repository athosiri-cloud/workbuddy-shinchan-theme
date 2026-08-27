# Asset slots & color tokens

The scaffold maps character/decoration PNGs onto ten fixed UI slots. Each slot is referenced by a hardcoded `url("./<name>.png")` inside `skin.css` and listed in `install.sh`'s asset array.

## Asset slots

| Slot file (after slug substitution) | UI position | Notes |
|---|---|---|
| `{slug}-logo.png` | Sidebar top-left logo (replaces the WorkBuddy logo) | Transparent, ~1:1 |
| `friends-row.png` | Home, below the composer — a horizontal row of characters | Transparent, wide strip |
| `home-empty-illustration.png` | Home header hero (replaces the native welcome art) | May keep a full background (scene image) |
| `home-composer-decoration.png` | Composer top-right sticker | Transparent |
| `thinking-pig.png` | Thinking/waiting decoration above the input | Transparent; the `pig` in the name is vestigial — put any thinking/decoration art here |
| `boing-{slug}.png` | AI clarification/waiting decoration | Transparent |
| `settings-decoration.png` | Settings / user-menu decoration | Transparent |
| `task-complete-celebration.png` | Task-complete celebration popup | Transparent |
| `session-loading.png` | In-progress indicator next to a session title in the list | Small transparent sticker |
| `gift-{slug}.png` | "Preparing workspace" mascot (replaces the native robot mascot) | Transparent |

Only `{slug}-logo.png`, `boing-{slug}.png`, and `gift-{slug}.png` carry the slug; the rest are fixed names. Missing slots are safe — the skin installs without those decorations.

## Color tokens (Design Tokens block at the top of `skin.css`)

After scaffolding the variables are named `--{prefix}-*`. The template defaults (Shin-chan palette) are:

| Token | Default | Role |
|---|---|---|
| `--{prefix}-red` | `#E23434` | Primary (top bar, primary buttons) |
| `--{prefix}-red-hover` | `#C42020` | Primary hover |
| `--{prefix}-red-active` | `#A61818` | Primary active |
| `--{prefix}-yellow` | `#FFD54A` | Accent / highlight / active selection |
| `--{prefix}-yellow-soft` | `#FFF3C4` | Soft accent (hover backgrounds) |
| `--{prefix}-yellow-deep` | `#E6B93A` | Accent hover |
| `--{prefix}-cream` | `#FFFBEE` | Main background |
| `--{prefix}-cream-secondary` | `#FFF7DC` | Sidebar background |
| `--{prefix}-white` | `#FFFFFF` | Cards / inputs |
| `--{prefix}-pink` | `#FFB6C7` | Secondary accent (optional) |
| `--{prefix}-pink-deep` | `#E88BA0` | Secondary accent hover |
| `--{prefix}-action-blue` | `#1F5FBF` | Focus / interactive accent |
| `--{prefix}-action-blue-hover` | `#164A9E` | Focus hover |
| `--{prefix}-sky-blue` | `#7EC8E3` | Decorative (optional) |
| `--{prefix}-dino-green` | `#8BC34A` | Success / decorative |
| `--{prefix}-dino-green-deep` | `#5A9E2F` | Success hover |
| `--{prefix}-ink` | `#1A1613` | Outline / border color (the "black edge") |
| `--{prefix}-shadow` | `rgba(26,22,19,0.9)` | Hard shadow |
| `--{prefix}-text` | `#2B1F16` | Primary text |
| `--{prefix}-text-secondary` | `#6E5A48` | Secondary text |
| `--{prefix}-text-tertiary` | `#9A8570` | Muted text |
| `--{prefix}-border-width` | `2.5px` | Cartoon outline width |
| `--{prefix}-radius` | `14px` | Corner radius |

The scaffold's `--color-*` flags cover only the five most impactful tokens (`red`, `red-hover`, `red-active`, `yellow`, `ink`). For a full custom palette, edit the remaining tokens in `theme/<slug>-skin.css` by hand after scaffolding.

The same tokens are remapped onto VSCode variables (`--vscode-*`) and WorkBuddy variables (`--wb-*`) in the same block — changing the `--{prefix}-*` values propagates to the whole app automatically.
