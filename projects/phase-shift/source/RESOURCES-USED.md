# 实际资源与使用方法

1. **Lemo-Opuscar**：先读README、DIRECTOR、TECHNIQUE及hologram-hud/STYLE，再写本片原创TREATMENT后查看DEMO/holo.js。真实导入core/lib.js的mulberry、hash、lerp、ss、seg，生成稳定的52,000粒子数据、镜头和阶段；holo.js的近亮远暗、双层低分辨率光晕/0.85与0.70光层权重移植为GPU多通道合成。采用其四类摄影、真实体积与前中后景语法。没有复制电动自行车、规格面板或原分镜。此片是原创抽象风格，并非完整套用该库产品HUD固定风格。来源 https://github.com/lemomo-ai/lemo-opuscar ，MIT。
2. **ClaudeAnimationBase**：assets/acting.js实际使用原core.js的spring衰减响应，控制晶体展开与方块吸附的余振；所有粒子和镜头保持30fps，不套用其卡通twos。来源目录在用户资源README，MIT许可随包。
3. **PDoomVideo**：参考章节/事件与声音共用时钟的组织；落实为timeline.json与assets/timeline.js，8段/64拍，不使用其歌曲和角色。
4. **awesome-opus5-5-videos**：chudry223-657142（Three.js粒子体验）与buildfastwithai-844291（完整短提示：particles / geometry / springs / shaders / 128 BPM / every frame a function）。本片确实采用128BPM、几何与GPU粒子形态纯时间函数；未复制原作品图像和品牌。
5. **opus-video-prompts/16-high-end-product-video**：采用“单镜头一个想法、音乐峰值对拍、先检关键帧后全片”的方法；没有采用该产品片提示词的禁粒子等规则，用户明确粒子需求优先。作者zero，来源 https://youmind.com/video-prompts/high-end-product-video-prompt-11292 。
6. **Moessif/code-video-showcase**：采用强弱拍、按段落增减音色、高频点缀克制，不套用其11风格+字卡结构；本片原创配乐与运动程序。仓库来源 https://github.com/Moessif/code-video-showcase 。
7. **HyperFrames**：general-video本机完整工作流；在线刷新返回Unknown skill(s): general-video，未凭记忆重建流程，已读本机完整文件。工程渲染器检测到新版，pin从0.8.193更新至0.8.199；最终需在199版本check通过。registry查询的粒子组件为文字爆破/图片显现，缺少本片连续3D聚散场景，因此自写Three.js粒子材质。Three.js本地0.170.0，MIT；GSAP本地3.14.2保留原标准许可链接。
8. **音乐与字体**：原创本机NumPy/SciPy电子配乐，build_audio.py，128BPM/D小调；没有采样或付费模型，最终−14LUFS目标。Inter与Noto Sans SC开源字体，本地冻结并附OFL。

当前画面与音频不依赖远端API。专用后台headless-shell、一个worker；不打开可见Chrome或操作用户标签。对话内预览与下载成片均来自同一最终MP4；不自动发布到外部平台。
