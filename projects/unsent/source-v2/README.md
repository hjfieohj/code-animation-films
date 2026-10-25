# 未发送 · 人声演唱版

48秒 / 1920×1080 / 24fps / 立体声。

六场景原创动画，使用 Josh Woodward 真实演唱的英文歌曲《Swansong》片段。音乐许可与来源见 MUSIC-CREDITS.txt，发布时保留署名。画面中文是原创叙事文案，不是歌曲译词。

安装 Node.js 22+、Chrome 和 FFmpeg 后，在此目录运行：

```
npm run dev
npm run check
npm run render -- --fps 24 --quality delivery --output unsent-vocal.mp4
```

compositions/s1.html 至 s6.html 为独立场景；index.html 是总时间轴；assets/swansong-edit.wav 是本版剪辑后的演唱歌曲。原伴奏 assets/unsent.wav 留作备份。

HyperFrames 固定为0.8.169。系统字体精简子集仅为本地回放打包。
