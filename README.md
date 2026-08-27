# WorkBuddy 蜡笔小新皮肤 & 主题工厂

面向 macOS WorkBuddy 的**蜡笔小新（クレヨンしんちゃん）皮肤**，以及一个**通用的 WorkBuddy 皮肤生成 skill（主题工厂）**。

- **皮肤**：一个可直接安装的成品主题（小新红 + 短裤黄 + 漫画粗描边 + 硬阴影，多角色装饰）。
- **主题工厂**：一个通用 skill，只需提供「主题色 + 透明 PNG 素材」就能生成任意角色的 WorkBuddy 皮肤。

---

## 仓库内容

```
.
├── theme/                 # 皮肤：CSS / JS / 9 张素材 PNG
├── scripts/               # 皮肤：patch / install / restore 三个脚本
├── install.sh             # 皮肤：一键安装
├── restore.sh             # 皮肤：一键回滚原版
├── package.json           # 依赖 @electron/asar
├── NOTICE.md              # 版权声明（重要，请阅读）
└── theme-factory/         # 通用皮肤生成 skill（主题工厂）
    ├── SKILL.md           # skill 定义与工作流
    ├── scripts/           # 脚手架脚本 scaffold_theme.py
    ├── assets/template/   # 皮肤项目骨架模板
    └── references/        # 素材槽位映射 + 踩坑记录
```

---

## 一、蜡笔小新皮肤

### 效果

- 侧边栏左上角小新头像、顶栏红色渐变、白色图标
- 首页春日部野原家房子主视觉、输入框上方小新+小白追跑贴图、输入框下方五人组
- 「准备中」界面抱礼物的小新（带蹦跳动效）
- 任务完成弹出全家欢呼庆祝图
- AI 澄清态浮出蓝头巾小新

### 安装

要求：macOS + WorkBuddy 安装在 `/Applications/WorkBuddy.app` + Node.js 22.12+。

```bash
git clone <repo-url>
cd <repo-name>
npm ci --ignore-scripts
./install.sh
```

安装后用 **Command + Q** 完全退出 WorkBuddy，再重新打开即可看到皮肤。

> 已验证版本：WorkBuddy 5.3.14（脚本内置关键界面标记校验，若新版 WorkBuddy 改了 UI 结构会主动报错停止，而不是装出视觉错乱的皮肤）。

### 恢复原版

```bash
./restore.sh "$HOME/.workbuddy/backups/workbuddy-shinchan/<时间>/app.asar"
```

### 音效（可选）

准备两个短 wav 放到 `theme/`（`shinchan-cheer.wav` 任务完成、`shinchan-huh.wav` AI 提问），重新 `./install.sh` 即可。未提供时静默跳过，只有视觉生效。

### 安全与回滚

安装不会直接改原包：它先从当前 `app.asar` 构建补丁副本 → 校验 CSS/JS/素材 → 校验界面标记 → 备份原版到 `~/.workbuddy/backups/` → 校验备份 SHA-256 后原子替换。WorkBuddy 升级会覆盖皮肤，升级后重跑 `./install.sh` 即可（不要用旧备份回滚新版本）。

---

## 二、主题工厂 skill（theme-factory/）

一个可复用的 skill，把「蜡笔小新皮肤」参数化成了通用生成器。别人用它只需三样输入：

1. **主题名**（slug，如 `chiikawa`）
2. **主题色**（主色 + 描边色，可选 hover/active/强调色）
3. **透明 PNG 素材**（按 10 个固定槽位命名）

### 用法

把这个 skill 目录复制到 WorkBuddy 的 skill 目录后，用脚手架脚本生成：

```bash
python3 theme-factory/scripts/scaffold_theme.py \
  --slug chiikawa \
  --display-name "Chiikawa" \
  --color-primary "#7FB2E5" \
  --color-ink "#2B2B2B" \
  --assets-dir /path/to/pngs \
  --output ./chiikawa-theme
```

生成 `chiikawa-theme/` 后 `cd` 进去 `./install.sh` 即可安装。详细说明见 `theme-factory/SKILL.md` 和 `theme-factory/references/`。

### 素材槽位（10 个）

| 槽位文件名 | 位置 |
|---|---|
| `{slug}-logo.png` | 侧边栏左上角 logo |
| `friends-row.png` | 首页输入框下方角色组 |
| `home-empty-illustration.png` | 首页主视觉（可带背景） |
| `home-composer-decoration.png` | 输入框右上角贴图 |
| `thinking-pig.png` | 思考/等待装饰 |
| `boing-{slug}.png` | AI 澄清态装饰 |
| `settings-decoration.png` | 设置/用户菜单装饰 |
| `task-complete-celebration.png` | 任务完成庆祝图 |
| `session-loading.png` | 会话生成中指示器（小图） |
| `gift-{slug}.png` | 准备中界面装饰（替代原机器猫） |

---

## 版权声明

蜡笔小新（クレヨンしんちゃん）相关角色形象权利归**原作者臼井仪人先生**及**株式会社双叶社**所有。本仓库素材仅用于**个人、非商业**的界面定制，不代表任何版权方的官方立场或背书。

**代码部分**（安装脚本、CSS、JS、skill 脚手架）以 MIT 许可证发布，允许自由修改和分发；**素材部分不适用 MIT 许可证**。详见 `NOTICE.md`。

## 免责声明

本仓库是个人开发者制作的非官方主题，修改应用资源可能影响代码签名，并会在版本更新后被覆盖。维护者以「按现状」提供，不对任何直接或间接后果承担责任。安装前请自行评估风险。
