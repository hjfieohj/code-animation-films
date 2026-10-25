# 官方示例研习

来源：https://github.com/juliangarnier/anime/tree/master/examples/animejs-v4-logo-animation 。MIT 原文见 source/ANIME-LICENSE.md。图形与动作属于原例；本地适配仅冻结运行库、资源路径、显示缩放与逐帧接口。

源码里的 studyTimeline 是 Anime.js 时间线，可调用 studyTimeline.seek(milliseconds) 定位。此项目没有音轨，也不是 HyperFrames 模板。仓库根目录提供 python tools/render_study.py，使用已有的专用 headless-shell 采集帧后本地 FFmpeg 编码。额外需要免费的 Python playwright 包，不会自动安装或下载浏览器。
