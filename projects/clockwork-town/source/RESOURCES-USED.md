# 实际资源使用记录

- Lemo-Opuscar：完整阅读 crayon-book/STYLE.md，先写原创TREATMENT再查看DEMO。真实复用MIT crayon.js（蜡笔带状描线/交叉排线）、rig.js（局部遮挡/纸色挖空）、gl.js（纸齿压感粘附/纸张随镜头移动），core/lib.js确定性数学。上游： https://github.com/lemomo-ai/lemo-opuscar 。未复制演示的月亮、女孩、睡前故事、分镜或配乐；原创机器人和小城。
- ClaudeAnimationBase：真实移植core.js的jump、take、stroll、spring、arcPt、onTwos到assets/acting.js，由六段角色表演直接调用；保留MIT许可。ANIMATION_GUIDE用于起跳预备、眼神反应、手部道具接触与围巾后随。
- PDoomVideo：使用STORYBOARD的逐句演唱→具体画面事件方法；每句在STORYBOARD.md有事件，杯子/闹钟/积木前后承接。不使用它的歌曲或原角色。
- opus-video-prompts/prompts/17-pixel-wizard.md：借鉴参数化姿势与“蓄力→发力→恢复”状态设计，落实为楼梯/桥上起落。采用当前宿主纯时间函数替代原提示词的实时累加循环。不复制其像素视觉。
- awesome-opus5-5-videos/prompts/0xnicc0-516612.md：借鉴同一物体贯穿叙事、先按拍点审查静帧、真实音频峰值/时间线校对的流程。将杯子从独奏带到合奏；检查后才渲染。不采用其界面内容或“禁止弹跳”规则，用户要求的欢乐字幕优先。
- HyperFrames：本地0.8.193负责时间线、混音引用、检查和1080p成片；general-video拥有工作流。catalog查询“crayon draw on page turn bouncing lyrics”，结果page-slide/outline-draw/hw-boil等为UI/SVG原语，不能提供纸齿压感和部件遮挡，因此使用上述Lemo专用材料引擎。
- 字体：ZCOOL KuaiLe中文手写与Inter英文，本地随包，OFL许可见assets。未调用生成式付费API。特效声为固定种子的本地数值合成。后台专用chrome-headless-shell，单worker；不打开可见Chrome，不操作用户标签。
- 真实GPU检查：当前浏览器ANGLE使用Intel UHD/D3D11。未更改系统显卡设置，不把有GTX1650等同于本次已使用独显。

## 音乐与衍生许可

《开源人之歌》：林旅强作曲、演唱及录制，庄表伟作词。
CC-BY-SA by Richard Lin & Zhuang Biaowei © 2023。
来源 https://github.com/richardlinq/The-Song-of-the-Open-Source-People
原声取33.2–64.2秒，淡入/淡出、增加自制轻微拟音并配原创画面，字幕依据原词校正。
成片与本项目原创美术/编排以CC BY-SA 4.0共享： https://creativecommons.org/licenses/by-sa/4.0/ 。第三方代码与字体继续依各自MIT/OFL许可。未暗示原作者背书。
