# 发条小城：快乐可以分享

32秒，1920×1080，24fps。中文真人演唱、逐字弹跳字幕，原创蜡笔绘本小故事。敲杯子的小机器人豆叮出门，跳过琴键楼梯，搭起小桥，与朋友组成乐队；最后拉远成一本桌上的绘本。

## 使用与修改

所有实际画面、字体和音轨均已在本目录冻结，不需要付费API。`index.html` 是HyperFrames入口。`assets/film.js`包含六个场景、人物和道具绘制、镜头与绘本结尾；`assets/acting.js`是实际使用的Base动作函数；`assets/captions.json`可逐字修改唱词时间；`assets/mix.wav`为含人声的最终混音，`assets/song.wav`为音乐剪辑。中文字体为当前画面用字的子集，若添加新的汉字，请替换完整的OFL中文字体或重新生成子集。

安装Node.js后，在此目录执行 `npm run check`；本机渲染执行 `powershell -ExecutionPolicy Bypass -File ./render.ps1`。脚本默认仅一个worker，使用独立后台chrome-headless-shell。已有安装无需重装浏览器。不同电脑可通过环境变量HYPERFRAMES_BROWSER_PATH指向自己的headless-shell。不要改成日常Chrome。

也可在本目录执行 `python -m http.server 8765` 后，用自己选择的浏览器访问 `http://127.0.0.1:8765` 检视代码。直接双击HTML受浏览器本地模块/字体限制，应通过本地HTTP服务器预览。通常由HyperFrames Studio控制播放和跳转；`window.renderAt(seconds)`可直接定位纯画面。

`frame.md`是画面规范，`TREATMENT.md`为原创策划，`STORYBOARD.md`为分镜，`RESOURCES-USED.md`记录实际库与提示词用法。`quality`保存核验数据及缩略总览。未自动发布到任何平台。

## 歌曲与许可

《开源人之歌》节选，林旅强作曲、演唱及录制，庄表伟作词。
**CC-BY-SA by Richard Lin & Zhuang Biaowei © 2023**。
原项目： https://github.com/richardlinq/The-Song-of-the-Open-Source-People

修改：取原录音33.2–64.2秒、短淡入淡出与32秒垫尾，增加自制拟音、原创动画和同步字幕。本成片及原创画面以 **CC BY-SA 4.0** 共享；如果再发布，请保留署名和相同许可。协议 https://creativecommons.org/licenses/by-sa/4.0/ 。第三方源码的MIT许可和字体的OFL许可见references及assets；它们分别遵循原许可。
