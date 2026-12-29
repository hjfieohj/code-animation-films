# 代码动画作品集 · Code Animation Films

23 个视频项目共有 32 条原始交付记录。由于《星星失物招领》的两版合并为一个公开视频，最终共有 31 个公开视频可供下载。包括 SVG 故事、音乐动画、纸艺、像素、黏土、HUD、Synthwave，以及 GPU 粒子与几何重组。每个项目都提供故事、制作方式、源码入口、版本和来源说明。

用户构思、审美方向与多轮反馈，Codex 编写、调试和本地渲染。归档日期：2026-10-26。研习复现会明确标出上游作者，不作为原创展示。

## 先看这三支

| 相变：粒子 / 几何 | 迟到的信：SVG 故事 | 发条小城：蜡笔 / 中文演唱 |
|---|---|---|
| [![相变](projects/phase-shift/poster.jpg)](projects/phase-shift/) | [![迟到的信](projects/late-letter/poster.jpg)](projects/late-letter/) | [![发条小城](projects/clockwork-town/poster.jpg)](projects/clockwork-town/) |

点击封面进入各项目，再点击「观看与下载」获取完整 MP4。大文件放在 [本次 Release](https://github.com/hjfieohj/code-animation-films/releases/tag/collection-2026-10-26)，源码留在仓库；不依赖 Git LFS，不需要额外购买存储额度。

## 全部作品

| 作品 | 时长 | 声音 / 公开状态 | 制作路线 |
|---|---:|---|---|
| [未发送](projects/unsent/) | 48.00s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [今天不赶路](projects/today-no-rush/) | 44.50s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [空出来的座位](projects/empty-seat/) | 30.92s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [再往前一点](projects/one-step-forward/) | 36.00s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [人生试吃装](projects/tasting-life/) | 35.62s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [小星星：情绪四重奏](projects/emotion-anthology/) | 147.09s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [人生正在加载 · Codex](projects/codex-life/) | 60.00s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [罗密欧与朱丽叶：迟到的信](projects/late-letter/) | 215.42s | 中文角色配音 | SVG / Canvas / 时间线 |
| [小鸭的三千块奇遇](projects/duck-adventure/) | 32.46s | 无声画面版 | SVG / Canvas / 时间线 |
| [Anime.js 官方 SVG 示例研习](projects/anime-study/) | 9.27s | 无声研习片 | Anime.js / SVG |
| [把晴天寄给你](projects/send-sunshine/) | 30.00s | 无声画面版 | Anime.js / SVG |
| [日不落：晴天投递局](projects/sunshine-post/) | 45.83s | 无声画面版 | SVG / Canvas / 时间线 |
| [把回忆拼好给你：回忆存档](projects/memory-save/) | 56.93s | 无声画面版 | SVG / Canvas / 时间线 |
| [把回忆拼成路](projects/memory-road/) | 56.93s | 无声画面版 | SVG / Canvas / 时间线 |
| [星星失物招领](projects/lost-stars/) | 28.50s | 无声画面版 | SVG / Canvas / 时间线 |
| [把旧日子剪成春天](projects/collage-spring/) | 17.00s | 无声画面版 | SVG / Canvas / 时间线 |
| [提灯穿过长夜](projects/pixel-lantern/) | 17.00s | 无声画面版 | SVG / Canvas / 时间线 |
| [小小的我，也会发光](projects/clay-glow/) | 17.00s | 无声画面版 | Three.js / GPU |
| [零号信号](projects/zero-signal/) | 17.00s | 无声画面版 | Three.js / GPU |
| [越过午夜](projects/beyond-midnight/) | 17.00s | 无声画面版 | SVG / Canvas / 时间线 |
| [明天照常营业](projects/tomorrow-open/) | 60.00s | CC BY 真人演唱 | SVG / Canvas / 时间线 |
| [发条小城：快乐可以分享](projects/clockwork-town/) | 32.00s | 中文真人演唱 | SVG / Canvas / 时间线 |
| [相变 / PHASE SHIFT](projects/phase-shift/) | 30.00s | 原创电子器乐 | Three.js / GPU |

## 下载和修改

1. 在作品页下载 MP4；需要重新剪辑时下载「完整可编辑工程 ZIP」。
2. 工程 ZIP 提供可分发的声音、字库和代码。`git clone` 默认只含代码、图形、字库与说明；声音大文件按需用 `python tools/restore_media.py phase-shift` 恢复，下载后逐文件校验 SHA-256。
3. HyperFrames 项目安装已有免费 Node.js 22+、FFmpeg 和专用 Playwright `chrome-headless-shell` 后，在根目录执行 `python tools/render.py phase-shift`。设置 `HYPERFRAMES_BROWSER_PATH` 可指定自己已有的后台浏览器。脚本只渲染一个项目、一个 worker，先检查后导出。Anime.js 官方研习例见单独说明。

   默认输出到仓库根目录下的 `local-renders/<项目目录名>.mp4`。多版本项目可用 `--version` 选择版本，用 `--output` 指定不同的文件名，避免覆盖。例如，单独保存《未发送》的前两版：

   ```bash
   python tools/render.py unsent --version 1 --output local-renders/unsent-v1.mp4
   python tools/render.py unsent --version 2 --output local-renders/unsent-v2.mp4
   ```

## 制作方法

先写内容、分镜和画面规范，再把角色、道具、材料、摄影和声音落实为代码。SVG/Canvas 场景由纯时间函数绘制；3D 用真实几何、GPU 粒子与解析运动；字幕、音频和镜头共享同一时间基准。先检查关键姿态、跳转与资源加载，再本地导出 MP4 并核验编码、尺寸、时长和音轨。各项目制作时使用的工具版本保留在自己的源码中。

[制作技术与实际资源](docs/TECHNIQUES.md) · [逐版归档记录](docs/VERSIONS.md) · [公开版处理说明](docs/PUBLICATION.md) · [许可范围](LICENSE.md) · [下载校验清单](release-manifest.json)

## 声音与授权

有明确 CC 许可的 Josh Woodward 演唱和《开源人之歌》按其原许可、署名与改编要求随片保留。没有公开转载授权记录的商业参考歌曲、歌词和原视频没有上传；对应 11 个项目提供重新导出的无声、无歌词画面版及可换歌工程。原先本机成片未被覆盖。系统字体文件在公开工程中替换为 OFL 字库，重渲染字形可能略变；历史成片保持原样。

本合集没有统一将第三方音乐、美术、库和字体改许可。具体权利以每个项目的 CREDITS、MUSIC-CREDITS、THIRD_PARTY 和附带许可证为准。

## 本机与费用

制作以 Windows 本地渲染为主，默认单任务、后台浏览器。归档与导出未调用付费模型 API、购买插件、使用 Runway 或租云 GPU；GitHub 使用公开仓库与 Release。现有 Codex 交互额度、本机 CPU/GPU、内存、时间、电力和上传流量仍有消耗。未配置收费 Git LFS，也未启动 Actions 自动渲染。
