# 未发送 · 人声演唱版

48秒 / 1920×1080 / 24fps / 立体声。

六场景原创动画，使用 Josh Woodward 真实演唱的英文歌曲《Swansong》片段。音乐许可与来源见 MUSIC-CREDITS.txt，发布时保留署名。画面英文为歌手公布的歌词，中文为逐句释义，字幕按演唱时间出现。已撤下原先与歌曲不对应的对白。尾奏不显示虚构歌词。

安装 Node.js 22+、Chrome 和 FFmpeg 后，在此目录运行：

```
npm run dev
npm run check
npm run render -- --fps 24 --quality delivery --output unsent-vocal.mp4
```

compositions/s1.html 至 s6.html 为独立场景；index.html 是总时间轴；assets/swansong-edit.wav 是本版剪辑后的演唱歌曲。原伴奏 assets/unsent.wav 留作备份。

HyperFrames 固定为0.8.171。系统字体精简子集仅为本地回放打包。


歌词同步修订已将 HyperFrames 从 0.8.169 更新至 0.8.171，并通过该版本的完整检查。字幕位于 compositions/lyrics.html；逐句时间码见 LYRICS-TIMING.json，可导出字幕见 lyrics-bilingual.srt。
