# 给 WorkBuddy Agent 的一句话

请克隆本仓库到本地，先阅读 `README.md` 和以下安装脚本：

- `install.sh`
- `scripts/patch-theme.mjs`
- `scripts/install-theme.mjs`

审查确认无副作用后，为当前 macOS WorkBuddy 安装蜡笔小新皮肤：

1. 确认 WorkBuddy 已完全退出（`Cmd + Q`）
2. 检查 macOS + WorkBuddy 5.3.7+ + Node.js 22.12+
3. `npm ci --ignore-scripts` 安装依赖
4. `./install.sh` 执行构建 + 备份 + 原子替换
5. 完成后告知重启方式与备份路径

如果构建或校验失败，请**停止安装**并把错误信息完整反馈，不要试图跳过校验。