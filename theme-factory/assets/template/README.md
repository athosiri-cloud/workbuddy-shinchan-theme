# WorkBuddy 蜡笔小新皮肤

面向 macOS WorkBuddy 的蜡笔小新（クレヨンしんちゃん）风格皮肤。

> 本文件是「主题工厂 skill」的模板 README，生成新主题时其中的「蜡笔小新」会被替换为你的主题名。

包含：
- 卡通粗描边设计（黑色 2.5px 描边 + 硬阴影，模拟漫画格）
- 主题色多色点缀
- 侧边栏左上角角色头像、首页主视觉、输入框装饰
- 「准备中」界面角色动效
- AI 澄清态装饰、任务完成庆祝图

当前已验证版本：WorkBuddy 5.3.14。

## 安装

要求：
- macOS
- WorkBuddy 安装在 `/Applications/WorkBuddy.app`
- Node.js 22.12 或更高版本

```bash
npm ci --ignore-scripts
./install.sh
```

安装后用 **Command + Q** 完全退出 WorkBuddy，再重新打开。

## 恢复原版

```bash
./restore.sh "$HOME/.workbuddy/backups/workbuddy-shinchan/<时间>/app.asar"
```

## 音效（可选）

准备两个短 wav 放到 `theme/`（`shinchan-cheer.wav` 任务完成、`shinchan-huh.wav` AI 提问），重新 `./install.sh`。未提供时静默跳过，只有视觉生效。

## 安全与回滚

安装不会直接改原包：先构建补丁副本 → 校验 CSS/JS/素材 → 校验界面标记 → 备份原版 → 校验 SHA-256 后原子替换。WorkBuddy 升级会覆盖皮肤，升级后重跑 `./install.sh` 即可。

## 版权声明

角色形象权利归原作者及相关版权方所有。素材仅用于个人、非商业的界面定制，不代表任何版权方的官方立场或背书。代码部分以 MIT 发布，素材部分不适用。详见 `NOTICE.md`。
