# Anime.js 官方 SVG 示例研习

[← 返回作品总览](../../README.md)

学习落下、挤压、回弹、SVG 形变与文字错位显现的短样片。

[![项目封面](poster.jpg)](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/anime-study.mp4)

## 观看与下载

官方示例研习，无音轨；上游代码 MIT。

- [SVG研习-Animejs官方示例.mp4](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/anime-study.mp4) · 9.27 秒 · 1280×720 · 0.3 MB

- [完整可编辑工程 ZIP（含允许分发的声音与字库）](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/anime-study--editable-project.zip)

## 制作方式

Anime.js 官方 V4 Logo Animation 的本地化运行和离线帧采集，约 9.27 秒、720p30、无音轨。图形与原始动作属于 Anime.js 上游示例；这是研习复现，不作为原创影片。

## 如何修改

- [source/](source/)：可编辑工程。
- `index.html`：总时间线、画面尺寸和媒体轨。
- `compositions/`：存在时为独立场景；`assets/`：绘图、运动、镜头、字幕、字体与音轨。
- 优先下载工程 ZIP 获得完整声音；直接克隆仓库后可用根目录 `tools/restore_media.py` 按 SHA-256 恢复音频。
- 此项目是 Anime.js 原例，不是 HyperFrames 模板；源码提供 `studyTimeline.seek(milliseconds)` 逐帧定位。可按 `SOURCE-NOTES.md` 的方式采集帧后用 FFmpeg 编码。

## 版本记录

| 原交付文件 | 本次公开处理 |
|---|---|
| [SVG研习-Animejs官方示例.mp4](https://github.com/hjfieohj/code-animation-films/blob/main/docs/versions/anime-study-v1.md) | 原成片归档 |

## 来源、授权与核验

官方示例研习，无音轨；上游代码 MIT。
原有署名、声音来源、字体和代码许可在源码中保留；本次归档不将第三方歌曲或库改称原创。

制作由用户构思与迭代反馈、Codex 编写与调整完成。渲染在 Windows 本机进行；不使用 Runway 或付费云 GPU。模型交互额度和本机时间、电力、CPU/GPU、内存仍有消耗。

本次核验覆盖文件存在、容器与音轨、尺寸/时长和发布包完整性；公开重导出的画面版还保留检查与截图记录。历史交付的完整制作检查以随工程原记录为准，不声称本次重新人工听完全部影片。
