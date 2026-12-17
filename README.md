# 东北大学浑南校区 · NEU Hunnan 3D

**[下载 07R 完整工程](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v2.0.0/NEU-Hunnan-07R.blend)**　[在线图集](https://stephenzhang0529.github.io/NEU-Hunnan-3D/)　[机位地图](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#map)　[机位索引](CAMERAS.md)　[建模源码](src/)　[构建指南](BUILD.md)　[English](README_EN.md)

[![从东南方向俯瞰图书馆、学馆群与校园中轴](docs/views/05.webp)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#5)

*05 号机位 · 图书馆与学馆群俯瞰。点击图片进入相同视角。*

这是用 Blender 和 Python 重建的东北大学浑南校区。沿中轴走进图书馆，可以从采光顶下的连桥望向阅览区。穿过生活区，还能看到寝室里的上床下桌、街边的树池和通往田径场的小路。所有预览均由 Cycles 渲染。

07R 把校园外景和室内样段放在同一个可编辑场景里。这一版细化了学生公寓、生活服务中心、校门、学馆立面和屋顶，也调整了道路标线、过街坡口、树列和水岸。工程含 **426 个机位、47 张已打包图像**。按[可见网格数据](data/showcase.json)去重统计，约有 **3,668 万个三角面**，未展开重复实例。

## 浏览、编辑与重建

- **看校园**　打开[全部机位](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#grid)按地名搜索，或在[道路详图](https://stephenzhang0529.github.io/NEU-Hunnan-3D/roads.html)查看路面和标线。
- **改模型**　用 Blender 4.5 LTS 打开 [NEU-Hunnan-07R.blend](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v2.0.0/NEU-Hunnan-07R.blend)。在文本编辑器打开「01 · 选择机位和光照.py」，将 `VIEW` 改为机位编号，按 **Alt + P**，再按 **F12**。试试 14 号夜景，场灯和曝光会随相机一起切换。
- **从源码重建**　下载[建模源码包](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v2.0.0/NEU-Hunnan-07R-source.zip)，按[构建指南](BUILD.md)运行 `bash build.sh`。脚本自动获取并校验 46 机位底模，再生成 07R。[文件校验值](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v2.0.0/SHA256SUMS)

## 红砖立面与室内空间

| 60 · 生活服务中心北入口 | 21 · 图书馆中庭 |
| --- | --- |
| [![生活服务中心北入口的红砖竖肋与门廊](docs/thumbs/60.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#60) | [![图书馆中庭的连桥和采光顶](docs/thumbs/21.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#21) |
| **100 · 一号教学楼阶梯教室** | **415 · 计算机教室** |
| [![阶梯教室的连排桌椅和斜墙门](docs/thumbs/100.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#100) | [![窗边的计算机座席](docs/thumbs/415.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#415) |
| **146 · 华天馆** | **242 · 一号教学楼花式砌砖** |
| [![华天馆的树形灯和弧形展柜](docs/thumbs/146.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#146) | [![红砖墙局部](docs/thumbs/242.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#242) |

## 从生活区到田径场

| 73 · 一号公寓寝室样段 | 341 · 溪涧小桥 |
| --- | --- |
| [![上床下桌和窗边暖气](docs/thumbs/73.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#73) | [![垂柳下的溪涧小桥](docs/thumbs/341.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#341) |

[![田径场夜景，灯光照亮膜结构和看台](docs/views/14.webp)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#14)

*14 号机位 · 田径场夜景*

## 版本与贡献

07R 对应 [v2.0.0](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/tag/v2.0.0)。主分支包含建模和检查脚本、几何输入、[离线图集](docs/index.html)与[早期单体工程](models/)。完整校园单文件单独发布。旧版[基础生成器](legacy/v1/)和 [46 机位工程](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/tag/v1.0.0)保留供查阅。

这是非官方的校园视觉重建。室内仅还原部分代表空间，小西门等缺少清晰资料的区域含推估。图集由不同批次渲染而成，局部细节以 07R 工程为准。

如果你熟悉这里，欢迎在 [Issues](https://github.com/stephenzhang0529/NEU-Hunnan-3D/issues) 中附上**机位编号、地点和具体差异**，也欢迎提交 [Pull Request](https://github.com/stephenzhang0529/NEU-Hunnan-3D/pulls)。

代码采用 [MIT](LICENSE) 许可。作者有权授权的模型与渲染图采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，再利用请署名并注明修改。[地图数据](credits/ways.json) © OpenStreetMap contributors，遵循 ODbL 1.0。部分材质、植被和天空来自 Poly Haven。字体、校标及其他第三方内容保留各自权利，详见 [素材与署名](credits/CREDITS.txt)。
