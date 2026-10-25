# 相变 / PHASE SHIFT

[← 返回作品总览](../../README.md)

粒子在同一空间中聚成星环、三轴轨道、晶格、拓扑结与二十面体，随后爆散并重新找到秩序。

[![项目封面](poster.jpg)](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/phase-shift.mp4)

## 观看与下载

原创本地电子器乐；原创代码与程序配乐 MIT。

- [相变-PHASE-SHIFT.mp4](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/phase-shift.mp4) · 30.00 秒 · 1920×1080 · 118.4 MB

- [完整可编辑工程 ZIP（含允许分发的声音与字库）](https://github.com/hjfieohj/code-animation-films/releases/download/collection-2026-10-26/phase-shift--editable-project.zip)

## 制作方式

Three.js/WebGL：52,000 主粒子、1,800 解析短尾、4,800 深景点、真几何晶格与二十面体；确定性 GPU 形态、双尺度辉光、连续摄影。NumPy/SciPy 本地原创 128BPM 电子配乐，无人声。实际使用 Lemo 数学/光学、Base 弹簧与 PDoom 统一时钟方法。

## 如何修改

- [source/](source/)：可编辑工程。
- `index.html`：总时间线、画面尺寸和媒体轨。
- `compositions/`：存在时为独立场景；`assets/`：绘图、运动、镜头、字幕、字体与音轨。
- 优先下载工程 ZIP 获得完整声音；直接克隆仓库后可用根目录 `tools/restore_media.py` 按 SHA-256 恢复音频。
- HyperFrames 工程可在仓库根目录运行 `python tools/render.py phase-shift`，默认仅后台 headless-shell 和一个 worker。
- 单独下载工程 ZIP 时，进入所选 `source` 或 `source-v2` 文件夹，先将 `HYPERFRAMES_BROWSER_PATH` 设置为已有专用 headless-shell，再运行 `npm run check`；通过后运行 `npm run render -- --workers 1 --output film.mp4`。帧率请按本页原规格显式添加 `--fps 24` 或 `--fps 30`。

## 版本记录

| 原交付文件 | 本次公开处理 |
|---|---|
| [相变-PHASE-SHIFT.mp4](https://github.com/hjfieohj/code-animation-films/blob/main/docs/versions/phase-shift-v1.md) | 原成片归档 |

## 来源、授权与核验

原创本地电子器乐；原创代码与程序配乐 MIT。
原有署名、声音来源、字体和代码许可在源码中保留；本次归档不将第三方歌曲或库改称原创。

制作由用户构思与迭代反馈、Codex 编写与调整完成。渲染在 Windows 本机进行；不使用 Runway 或付费云 GPU。模型交互额度和本机时间、电力、CPU/GPU、内存仍有消耗。

本次核验覆盖文件存在、容器与音轨、尺寸/时长和发布包完整性；公开重导出的画面版还保留检查与截图记录。历史交付的完整制作检查以随工程原记录为准，不声称本次重新人工听完全部影片。
