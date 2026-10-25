# 相变 / PHASE SHIFT

30秒、1920×1080、30fps。52,000个主粒子、1,800组解析短尾和4,800个深景点，在同一连续场景中汇聚成星环、三轴轨道、晶格、拓扑结、二十面体，再爆散并重组。原创128BPM电子器乐，无旁白或歌词。

## 编辑

`assets/scene.js`是摄影、几何和GPU后处理；`assets/shaders.js`是实际粒子场、规律形态、拖尾及光学材质；`assets/timeline.js`与`timeline.json`记录节拍和形态时点；`build_audio.py`生成配乐；`index.html`是HyperFrames入口。所有渲染资源与字体已本地冻结。字体为本片用字子集，新加汉字时请更新OFL字体子集。

在Windows运行 `powershell -ExecutionPolicy Bypass -File ./build.ps1` 即可检查并导出。默认专用headless-shell、30fps、一个worker。若浏览器安装位置不同，设置HYPERFRAMES_BROWSER_PATH。渲染不使用云端生成API，但需要既有Node/FFmpeg、本机算力和正常的对话额度。源码不自动下载收费素材、不自动打开可见Chrome。

先看TREATMENT.md和frame.md了解导演选择，STORYBOARD.md说明六个摄影段；RESOURCES-USED.md与CREDITS.md记录实际资源、来源与许可。质量目录包含实际检查与编码核验，Canvas内部动态的DOM检测假阳性保留并另有像素运动证明。
