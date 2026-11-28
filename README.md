# Nightwatch Handoff Toolkit / 夜航交接工具集

虚构项目 MeowTech Nightwatch 的赛事专用项目，项目代码 `NW-HANDOFF`。

## 材料性质

这是明确标注的教学演练仓库。Git 对象及 ZIP 产物由本地实际生成，提交作者及提交时间属于模拟场景；CI、发布、部署和告警记录均是显式模拟，不是 GitHub 平台真实审计数据。不能把作者时间当成公开发布时间。

本仓库仅包含普通 PHP 页面、打包代码及不可执行的组件结构样本；不包含可部署 WebShell。Windows 客户端包是构建范围分析用结构样本，不含已编译的 HandoffArchive.exe，不能代替 03 的实际程序和取证材料。

## 项目资料

- 项目归属及标识：`docs/project-identity.json`。
- 打包入口：`tools/package.py`，仅依赖 Python 标准库和 Git。
- 构建输入：`build/package-manifest.json`。
- 版本：`VERSION.json`，对照标签以调查材料为准。
- 本项目不提供真实凭据、审批权限、外网接口或远程命令工具。

## 本地打包

```text
python tools/package.py --target web --out ../build-output --build-id local-check
python tools/package.py --target client --out ../build-output --build-id local-check
```

对比历史版本时，在独立分析副本中切换到所需标签，并为每次构建使用新的输出目录。ZIP 内时间被固定，仅用于可复现封装；发布和部署时间从相应事件记录判断。
