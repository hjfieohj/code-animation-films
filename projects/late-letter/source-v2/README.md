# 迟到的信 · 罗密欧与朱丽叶 · 精修重制版

215.392秒 / 1920×1080 / 24fps / 原创SVG人物与场景 / 四角色中文合成配音。

第二版重画了成年主角、神父、父亲与环境，调整眼神、收手、回望、步行和接触动作，加入9个细节插镜，重新编排配乐与环境声音。29个叙事段、101条短句字幕，配音与台词完全对应。

画面源文件是 index.html 与 compositions/*.html，所有图形可编辑；assets保存声音与字体。npm run dev 打开编辑器，npm run render 导出。source为制作时使用的Python生成脚本，已设置为本工程的相对路径；普通剪辑直接编辑HTML即可。

重建需Python及 `pip install fonttools numpy scipy`，声音合成需ffmpeg在PATH中。画面生成脚本使用Windows自带的微软雅黑（msyh.ttc）和宋体（simsun.ttc）；其他系统需调整字体路径。进入工程目录后运行 `python source/build_romeo_v2.py` 重建画面，运行 `python source/romeo_sound_v2.py` 重建配乐与环境声。已有配音素材随工程保留。

故事为莎士比亚公版戏剧的原创中文改编，人物设为成年人；声音为Edge语音合成，并非真人演员。配乐与环境声均为本次本地原创合成，没有采用原作电影或商业歌曲。无需Runway。旧版工程与成片独立保留。

SOUND-EVENTS.json记录声画时间点，SOUND-QC.json记录声音测量，EDIT-DECISIONS.json记录细节插镜，DELIVERY-QC.json记录成片校验。对白、配乐、环境声分轨保留，字幕单独一轨。
