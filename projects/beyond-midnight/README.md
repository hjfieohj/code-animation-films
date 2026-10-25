# 越过午夜

[← 返回作品总览](../../README.md)

霓虹地平线、复古未来公路与高速前行的空间感，向午夜之外驶去。

[![项目封面](poster.jpg)](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/beyond-midnight--public-visual.mp4)

## 观看与下载

无声画面公开版；原参考歌曲与歌词未分发。

- [观看：无原声与歌词的公开画面版](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/beyond-midnight--public-visual.mp4) · 17.00 秒 · 1920×1080 · 68.9 MB

- [完整可编辑工程 ZIP（含允许分发的声音与字库）](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/beyond-midnight--editable-project.zip)

## 制作方式

基于 sy-styles-20 的 synthwave 改编，确定性透视网格、霓虹发光、天空与摄影编排。公开版去除原唱混音与歌词。

## 如何修改

- [source/](source/)：可编辑工程。
- `index.html`：总时间线、画面尺寸和媒体轨。
- `compositions/`：存在时为独立场景；`assets/`：绘图、运动、镜头、字幕、字体与音轨。
- 优先下载工程 ZIP 获得完整声音；直接克隆仓库后可用根目录 `tools/restore_media.py` 按 SHA-256 恢复音频。
- HyperFrames 工程可在仓库根目录运行 `python tools/render.py beyond-midnight`，默认仅后台 headless-shell 和一个 worker。
- 单独下载工程 ZIP 时，进入所选 `source` 或 `source-v2` 文件夹，先将 `HYPERFRAMES_BROWSER_PATH` 设置为已有专用 headless-shell，再运行 `npm run check`；通过后运行 `npm run render -- --workers 1 --output film.mp4`。帧率请按本页原规格显式添加 `--fps 24` 或 `--fps 30`。

## 版本记录

| 原交付文件 | 本次公开处理 |
|---|---|
| [炫酷双片-02-synthwave-越过午夜.mp4](https://github.com/hjfieohj/code-animation-films/blob/main/docs/versions/beyond-midnight-v1.md) | 保留制作记录，公开无原声/歌词的重新导出画面版 |

## 来源、授权与核验

无声画面公开版；原参考歌曲与歌词未分发。
原有署名、声音来源、字体和代码许可在源码中保留；本次归档不将第三方歌曲或库改称原创。

制作由用户构思与迭代反馈、Codex 编写与调整完成。渲染在 Windows 本机进行；不使用 Runway 或付费云 GPU。模型交互额度和本机时间、电力、CPU/GPU、内存仍有消耗。

本次核验覆盖文件存在、容器与音轨、尺寸/时长和发布包完整性；公开重导出的画面版还保留检查与截图记录。历史交付的完整制作检查以随工程原记录为准，不声称本次重新人工听完全部影片。
