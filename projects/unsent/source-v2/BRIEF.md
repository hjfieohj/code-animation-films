---
workflow: general-video
flow: automation
storyboard: no
message: "有些晚安，留给明天。"
aspect: landscape
language: zh-CN
length: 48s
destination: local-video
---

## Intent
用户要求参考抖音《戒烟》MV制作同类动画，内容自行构思、自由发挥。参考分享链接无法读取视频（站点错误，浏览器连接不可用）；不声称已核对原片。原创《未发送》：小星星替主人递送没说出口的话，从深夜桌面穿过雨夜与回忆，最后将信寄给自己。

## Decisions
用户明确授权自由发挥并要求制作成品，因此连续完成设计、动画、原创音乐、检查和本地导出。默认横版 1920×1080、24fps、48秒。六个章节，橙色星星贯穿，暖纸色和墨色切换，中文情绪文案，没有商业歌曲与人声。

## Assets
原创代码矢量插画与程序合成音乐。字体打包为本地资源。

## 2026-10-18 演唱版修订
用户确认需要人声演唱，并授权从网上选择公开歌曲或自行创作。选择 Josh Woodward 演唱的英文歌曲 Swansong 的 CC BY 3.0 US 录音，剪取48秒，与现有六场景动画结合。原纯音乐版本保留为独立文件。保留画面原创叙事文案，不将其冒充为歌曲译词；片尾添加音乐署名和许可链接。修改后的音乐文件为 assets/swansong-edit.wav。
