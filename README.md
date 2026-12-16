# 小宇宙 · XYZPod for TrimUI

用掌机实体键选台、选集、听公开播客。预置 102 个频道，支持 TrimUI Brick Pro 和 Smart Pro S。项目由 [yangwu0411](https://github.com/yangwu0411) 维护，非小宇宙官方客户端，与平台无隶属关系。

## 下载 · v1.0.1 整合版

**每台掌机只下载一个 ZIP。** 已包含运行库，不用另外安装浏览器，也不用运行脚本。播放节目需要联网。

| 掌机 | 下载完整包 | 解压后复制这两个文件夹 |
|---|---|---|
| TrimUI Brick Pro | [下载 Brick Pro 整合版](https://github.com/yangwu0411/XYZPod/releases/download/v1.0.1/XYZPod-Brick-Pro-v1.0.1.zip) | XYZPod 和 XYP |
| TrimUI Smart Pro S | [下载 Smart Pro S 整合版](https://github.com/yangwu0411/XYZPod/releases/download/v1.0.1/XYZPod-Smart-Pro-S-v1.0.1.zip) | XYZPod 和 XYPSmart |

仅适配对应机型的原厂系统。普通 Brick、Smart Pro 和其他系统尚未验证。GitHub 自动生成的 Source code 不含完整运行库。

## 安装和更新

1. 在电脑上解压对应的 ZIP。存储卡建议预留至少 600 MB 空间。更新旧版时先将卡上 Apps/XYZPod 备份到电脑，保留 Import 中的订阅。
2. 打开压缩包里的 Apps，把上表中两个文件夹一起复制到卡根目录的 Apps 中。不要改名。确认卡上有 Apps/XYZPod/launch.sh 和 XYP 或 XYPSmart 目录里的 bin/wpe-tsp。
3. 如有旧订阅，把备份中的 .opml 放回 Apps/XYZPod/Import。安全弹出存储卡，回到掌机，联网后刷新应用列表或重启，打开「小宇宙」。

已有 WPE 或 WPESmart 浏览器也请复制整合包的两个文件夹。小宇宙使用独立运行库，不改已有浏览器，也不会新增浏览器入口。两版共用 XYZPod 目录，同一张卡请只装一个版本。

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

- 点开即退时，先确认机型和表中的目录名，检查对应的 XYP 或 XYPSmart 目录里是否有 bin/wpe-tsp，以及卡能否写入。不要混用两版启动脚本。
- 列表出现但单集打不开时，检查网络和系统日期，换一个公开频道比对。网页结构变化可能影响选集和按键。反馈时提供机型、固件、复现步骤及已脱敏的 audio.log 或 import.log 片段。
- 卸载前备份 Import，再移走 Apps/XYZPod 及本机型的 XYP 或 XYPSmart。保留其他应用可能使用的浏览器目录。

## 验证与致谢

已检查 ZIP 完整性、机型路径、脚本语法和空订阅频道生成。未对整合版做全新装卡长时间播放测试。controls.so 为预编译的按键适配组件，仓库未包含其构建源码。

感谢 [Stanislav Matveyev 的 WPE Browser](https://github.com/matweew/wpe-tsp) 和 [Smart Pro S 适配项目](https://github.com/yangwu0411/WPE-Browser-for-Trimui-smart-pro-s)。启动脚本沿用 WPE 项目代码，许可见 [WPE-LICENSE.txt](WPE-LICENSE.txt)。随包组件的来源、许可和路径修改见 [SOURCES.md](SOURCES.md)。播客内容、名称、商标与图标权益归各自权利人所有。
