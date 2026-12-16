# XYZPod v1.0.1 · 运行库来源与变更

2026-12-16。原作者及授权条款见各包的 licenses、mpv/licenses 和 WPE-LICENSE.txt。原始组件保留各自许可。
- [Brick Pro 上游源码、补丁和构建脚本](https://github.com/matweew/wpe-tsp/tree/v0.3.2) · [原始归档](https://github.com/matweew/wpe-tsp/releases/tag/v0.3.2)
- [Smart Pro S 源码、补丁和构建脚本](https://github.com/yangwu0411/WPE-Browser-for-Trimui-smart-pro-s/tree/v2.54.4-preview.1) · [原始归档](https://github.com/yangwu0411/WPE-Browser-for-Trimui-smart-pro-s/releases/tag/v2.54.4-preview.1)
- [WPE WebKit 源码](https://wpewebkit.org/releases/) · [FFmpeg 源码](https://ffmpeg.org/releases/) · [Debian 软件源](https://sources.debian.org/) · 组件版本和许可见 licenses/third-party.zip。
- [本次打包脚本](https://github.com/yangwu0411/XYZPod/blob/v1.0.1/bundle.py) 核对原始 ZIP 的 SHA-256，将 ELF 中固定的应用路径 WPE、WPESmart 等长替换为 XYP、XYPSmart。脚本同时移除浏览器入口、外部播放器、视频下载器及外置 Cedar 组件。共享库可独立替换。修改目录后请同步更新启动脚本及 RSS 证书路径。
- 在本仓库根目录用 Python 3.9+ 执行 `python3 bundle.py 原始归档所在目录 输出目录` 可重新打包。普通安装无需此步骤。
