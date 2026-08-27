# WorkBuddy 主题工厂（skill）

一个通用的 WorkBuddy 皮肤生成 skill：输入「主题名 + 主题色 + 透明 PNG 素材」，生成一个可安装的完整 WorkBuddy 皮肤项目。

## 这是什么

本目录是一个 WorkBuddy **skill**。它把「蜡笔小新皮肤」（本仓库根目录）参数化成了一个通用生成器——保留了完整的 patch/install/restore 安装管线、皮肤 CSS 骨架、装饰槽位映射，只把主题名和颜色变成可配置项。

## 安装这个 skill

把本目录复制到 WorkBuddy 的用户 skill 目录：

```bash
cp -R theme-factory ~/.workbuddy/skills/workbuddy-theme-factory
```

之后在 WorkBuddy 对话中说「帮我做一个 XX 的 WorkBuddy 皮肤」，并附上主题色和透明 PNG，它就会调用这个 skill。

## 直接使用脚手架（不装 skill 也行）

```bash
python3 scripts/scaffold_theme.py \
  --slug chiikawa \
  --display-name "Chiikawa" \
  --color-primary "#7FB2E5" \
  --color-ink "#2B2B2B" \
  --assets-dir /path/to/pngs \
  --output ./chiikawa-theme
```

生成后 `cd chiikawa-theme && ./install.sh` 安装。

## 目录结构

```
theme-factory/
├── SKILL.md                 # skill 定义（给 AI 读的触发条件 + 工作流）
├── scripts/
│   └── scaffold_theme.py    # 脚手架：从模板生成新主题
├── assets/
│   └── template/            # 皮肤项目骨架模板（含占位符）
└── references/
    ├── slot-mapping.md      # 9 个素材槽位 + 颜色 token 表
    └── pitfalls.md          # 踩坑记录（选择器、状态 class、DevTools 拿不到等）
```

## 详细文档

- `SKILL.md` —— skill 的完整工作流说明
- `references/slot-mapping.md` —— 素材槽位映射和颜色 token
- `references/pitfalls.md` —— 已知 UI 选择器、状态 class 映射、踩坑记录
