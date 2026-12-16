# 小宇宙 · XYZPod for TrimUI

用掌机实体键选台、选集、听公开播客。预置 102 个频道，支持 TrimUI Brick Pro 和 Smart Pro S。项目由 [yangwu0411](https://github.com/yangwu0411) 维护，非小宇宙官方客户端，与平台无隶属关系。

## 选你的机型

**已有表中对应浏览器，只下载第二列。首次安装请同时下载第二、三列。** 插件约 41 KB，音频在线播放。请在 [Releases](https://github.com/yangwu0411/XYZPod/releases/tag/v1.0.0) 选择带机型的 ZIP，GitHub 自动生成的 Source code 用于查看项目文件。

| 掌机 | 小宇宙 v1.0.0 | 配套浏览器 | 卡上运行目录 |
|---|---|---|---|
| Brick Pro | [下载 Brick Pro 插件](https://github.com/yangwu0411/XYZPod/releases/download/v1.0.0/XYZPod-Brick-Pro-v1.0.0.zip) | [WPE 0.3.2](https://github.com/matweew/wpe-tsp/releases/tag/v0.3.2) | Apps/WPE |
| Smart Pro S | [下载 Smart Pro S 插件](https://github.com/yangwu0411/XYZPod/releases/download/v1.0.0/XYZPod-Smart-Pro-S-v1.0.0.zip) | [WPE Trimui 2.54.4 preview.1](https://github.com/yangwu0411/WPE-Browser-for-Trimui-smart-pro-s/releases/tag/v2.54.4-preview.1) | Apps/WPESmart |

两个版本共用 XYZPod 目录，同一张卡只装一个版本。普通 Brick、Smart Pro 和其他系统尚未验证。

## 安装

1. 用电脑解压。更新前把原来的 Apps/XYZPod 备份到电脑，特别是 Import 文件夹。
2. 首次安装浏览器时，把解压出的 WPE 或 WPESmart 文件夹放进卡根目录的 Apps。已有对应版本就保留原目录，不要覆盖或改名。
3. 打开插件包中的 Apps，把 XYZPod 整个文件夹放进卡上的 Apps。更新时从备份恢复自己的 Import 文件。确认路径为 `Apps/XYZPod/launch.sh`，避免多套一层 Apps。
4. 安全弹出存储卡，回到掌机，连接 Wi-Fi，刷新应用列表或重启。在「应用」中打开「小宇宙」。原浏览器入口保持独立。

**可选 · 本地生成合包**　如果想只显示小宇宙入口，将同一行的两个原始 ZIP 和 Release 中的 assemble.py 放进电脑同一目录，不要改文件名。在该目录用 Python 3 运行 `python3 assemble.py brick` 或 `python3 assemble.py smart`。工具离线校验两个下载文件，在新目录中生成 Apps。仅适合首次安装，已有浏览器请按上面的步骤操作。工具不会写掌机或覆盖已有输出目录。

## 实体按键

| 页面 | 按键 | 操作 |
|---|---|---|
| 频道列表 | 十字键 · L1 / R1 · START | 移动 · 每次翻 12 个频道 · 打开 |
| 节目主页 | ↑ ↓ · ← → · START · L1 | 选集 · 切换频道 · 进入单集 · 返回 |
| 网页单集 | START · L1 / R1 · ← | 播放或暂停 · 后退或前进约 15 秒 · 返回选集 |
| 纯 RSS 列表 | 十字键 · START · L1 · R1 | 选集 · 播放或暂停 · 返回频道 · 前进 15 秒 |

网页按钮的标注可能和实体键步长不同。跳转取决于音频源。短按电源息屏后能否继续播放取决于系统电源管理，进入深度休眠会中断播放。

## 导入与隐私

- Smart Pro S 的适配系统带有 Python 3。把可信的公开订阅文件（.opml）放入 `Apps/XYZPod/Import/`，完全退出后重开。成功识别的订阅排在前面，重复频道合并。单文件上限 4 MiB。
- Brick Pro 缺少 Python 3 时使用预生成的 102 个频道，无法动态导入或读取纯 RSS。无需为了基础播放修改系统。
- 有 Python 3 时，列表服务仅监听本机。部分纯 RSS 需要 curl、可直接访问的 HTTPS 订阅及音频地址，重定向、受限源或特殊编码可能无法播放。
- 无需登录，不提供账号同步、会员节目解锁或离线下载。访问节目会连接小宇宙或节目方服务器。请勿导入含私人令牌的订阅，也不要公开分享使用后的 Import、controls.js 和日志。

## 排查与卸载

- 点开即退时，先确认机型和表中的目录名，检查浏览器目录里是否有 bin/wpe-tsp，以及卡能否写入。不要混用两版启动脚本。
- 列表出现但单集打不开时，检查网络和系统日期，换一个公开频道比对。网页结构变化可能影响选集和按键。反馈时提供机型、固件、复现步骤及已脱敏的 audio.log 或 import.log 片段。
- 卸载前备份 Import，再移走 Apps/XYZPod。保留其他应用可能使用的浏览器目录。

## 验证与致谢

公开包验证覆盖脚本语法、空订阅频道生成、ZIP 校验与本地合包。未对清理后的两份发布包做全新装卡长时间播放测试。controls.so 为预编译的按键适配组件，仓库未包含其构建源码。

感谢 [Stanislav Matveyev 的 WPE Browser](https://github.com/matweew/wpe-tsp) 和 [Smart Pro S 适配项目](https://github.com/yangwu0411/WPE-Browser-for-Trimui-smart-pro-s)。启动脚本沿用 WPE 项目代码，许可见 [WPE-LICENSE.txt](WPE-LICENSE.txt)。浏览器与其第三方依赖由对应项目分发。播客内容、名称、商标与图标权益归各自权利人所有。
