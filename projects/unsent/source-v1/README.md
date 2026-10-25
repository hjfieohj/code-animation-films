# 未发送 · Unsent

48 秒原创动画短片，1920×1080，24fps，立体声原创电子钢琴配乐。

故事：一颗小星星从凌晨草稿箱出发，经过雨夜与回忆，最后把一封信寄给自己。

参考说明：原抖音分享链接未能成功读取视频，因此本片是根据用户给出的深夜邮件与 MV 线索完成的原创演绎，未逐镜复刻原片。

## 编辑与重新导出

安装 Node.js 22+、Chrome 和 FFmpeg，在本目录运行：

```
npm run dev
npm run check
npm run render -- --fps 24 --quality delivery --output unsent.mp4
```

`compositions/s1.html` 到 `s6.html` 是六个独立场景；`index.html` 负责总时间轴和配乐。`assets/unsent.wav` 是本片程序合成的原创音乐。所有图形由 SVG/HTML 绘制，没有使用原曲、原片素材或他人配音。

字体为本机中文字体的精简子集，仅为本地项目回放打包。HyperFrames 版本固定为 0.8.169。
