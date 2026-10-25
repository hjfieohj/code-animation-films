# 连续粒子场 · 六个摄影段

全片同一场景、同一组粒子身份、同一条纯时间曲线；通过形态/镜头连续变换，未使用硬切、整屏淡化或独立卡片场景。8个形态段每段8拍。用户已授权直接完成与渲染。

## Frame 1
status: animated
src: assets/shaders.js#ring + assets/scene.js#interpCamera
time: 0–3.75
rules: multi-phase-camera; depth-scatter-assemble（GPU三维连续形态适配）
光尘从镜头前后被吸入斜星环，后拉露出秩序；先吸附，再沿环流动。声音：低脉冲、温暖铺底、呼吸扫频，鼓点保持稀疏。

## Frame 2
status: animated
src: assets/shaders.js#orbits
time: 3.75–7.5
rules: orbit-3d-entry; multi-phase-camera
环分出三组不同轴的轨道，俯拍与环绕使交点前后互换，粒子保留短尾。加入低音与轻鼓。

## Frame 3
status: animated
src: assets/shaders.js#shapeAt + assets/scene.js#cubes
time: 7.5–11.25
rules: depth-scatter-assemble; multi-phase-camera; Base spring
光线吸附成三维晶格，27个真实线框方块按轴层叠/展开、独立旋转；横移读出几何规律。鼓点与低音增强。

## Frame 4
status: animated
src: assets/shaders.js#knot
time: 11.25–15
rules: multi-phase-camera
沿参数曲线流动的拓扑结，摄影推近穿孔再转出，近景与远景真实改变。加入切分音，15秒响一次高光音。

## Frame 5
status: animated
src: assets/scene.js#crystalGroup + assets/shaders.js#shapeAt
time: 15–22.5
rules: depth-scatter-assemble; multi-phase-camera; Base spring
冰紫变铜金，20个真实三角面及边缘结晶；18.515625秒抽空至18.75，随后按面中心轴散开，镜头退让，粒子向外辐射。22.265625秒再次留白后转入新秩序。

## Frame 6
status: animated
src: assets/shaders.js#sphere + assets/scene.js#closing
time: 22.5–30
rules: multi-phase-camera
费氏球分布形成呼吸光花，重组出流动的新表面，抬升/拉远，最后4秒片名在左下方出现。主乐句回归，最后半拍收住，不生硬切断。

## 审查
低清三张以上风格帧与全片15fps动态完成后检查全分辨率；四处跳转回访需像素一致；18.75/22.5等重要拍点对应原始合成音事件，不从头“随便配一首歌”。保留源码、精确时间线、来源/许可与最终编码检查。
