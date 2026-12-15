# 东北大学浑南校区 · NEU Hunnan 3D

**[下载完整校园 .blend · 441.3 MB](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v1.0.0/NEU-Hunnan.blend)**　[渲染指南](BUILD.md)　[独立建筑](models/)　[English](README_EN.md)

![从东南方向看图书馆与学馆群](docs/media/05.jpg)

这是一份用 Blender 和 Python 重建沈阳东北大学浑南校区的非官方作品。沿着中轴步行，既能看到各座学馆的屋顶和院落，也能走进图书馆的五层公共空间。画面由 Cycles 渲染，部分建筑、室内陈设和景观根据公开资料推估，仅供视觉创作。

## 从这里开始

- **编辑完整校园**　从上方链接直接下载一个文件，用 Blender 4.5 LTS 打开即可。46 个预置机位之外，也可以添加新相机和漫游路径。47 张图像已打包。修改前建议先另存副本。

- **看校园**　打开[浑南校区互动地图](https://stephenzhang0529.github.io/NEU-Hunnan-3D/)，选择校园地点，浏览 46 个机位、南广场和图书馆中庭的全景。下载仓库后也可打开 [docs/index.html](docs/index.html) 离线浏览。
- **编辑建筑**　从下表下载单体文件，建议用 Blender 4.5 LTS 打开。模型已打包所用图像，无需先运行建模脚本。
- **从源码构建**　按 [构建指南](BUILD.md) 在本机生成 38 机位的基础场景和独立图书馆。所有场景均使用局部米制坐标，+X 朝东，+Y 朝北。

| 可直接下载的工程 | 内容 | 文件大小 |
| --- | --- | ---: |
| **[完整校园（NEU-Hunnan.blend）](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v1.0.0/NEU-Hunnan.blend)** | 全校建筑与景观、图书馆五层内景、46 个预设机位和 47 张已打包图像 | 441.3 MB |
| [西看台](https://github.com/stephenzhang0529/NEU-Hunnan-3D/raw/main/models/WestStand.blend) | 膜结构、看台座席、通道与门窗 | 23.9 MB |
| [一号综合实验楼 B 座](https://github.com/stephenzhang0529/NEU-Hunnan-3D/raw/main/models/LabB.blend) | 高低两翼和中央退台，按规划方案重建 | 28.9 MB |
| [一号教学楼与学生活动中心](https://github.com/stephenzhang0529/NEU-Hunnan-3D/raw/main/models/SouthBuildings.blend) | 阶梯教室群、教学翼与分级屋面 | 30.8 MB |

[模型 SHA-256 校验值](models/SHA256SUMS)

## 走进图书馆

![图书馆中庭与采光顶](docs/media/21.jpg)

| 二层服务大厅 | 四层藏阅空间 |
| --- | --- |
| ![二层服务大厅](docs/media/23.jpg) | ![书架与阅览座席](docs/media/25.jpg) |

## 从砖墙到看台

| 学馆红砖立面 | 建筑学馆天窗 |
| --- | --- |
| ![陶板与窗洞](docs/media/10.jpg) | ![三角天窗投影](docs/media/45.jpg) |
| **西看台白天** | **西看台夜景** |
| ![西看台斜视](docs/media/12.jpg) | ![西看台夜景](docs/media/14.jpg) |

## 完整工程与程序化构建版

影集选自 46 机位的展示版。[展示版统计](data/showcase.json) 记录了约 2115 万个三角面、19690 个植被实例和 47 张打包图像。统计网格时排除了预览树冠，未展开重复实例和修改器。

主分支的建模源码以 38 机位版本为基础，保留校园建筑、体育设施、图书馆内景、道路和植被生成程序。它省略校徽、手写校名轮廓及后续基于影像配准的道路和三栋楼细化数据。部分屋面和场地会与影集有差异。需要修改影集中的校园时，请直接下载 [Release](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/tag/v1.0.0) 中的完整工程。主分支的 Download ZIP 只包含源码、单体工程和预览。未提供原始卫星图、参考照片、现场视频或 8K 渲染原图。

如果单文件下载受限，可以下载[分卷备份](https://github.com/stephenzhang0529/NEU-Hunnan-3D/archive/refs/heads/campus-v1.zip)，解压后按[还原说明](https://github.com/stephenzhang0529/NEU-Hunnan-3D/blob/campus-v1/campus/README.md)合并。完整工程校验值见 [SHA-256](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v1.0.0/NEU-Hunnan.blend.sha256)。

## 贡献和授权

欢迎提出 [Issues](https://github.com/stephenzhang0529/NEU-Hunnan-3D/issues) 或 [Pull Requests](https://github.com/stephenzhang0529/NEU-Hunnan-3D/pulls)。

项目代码使用 [MIT](LICENSE)。作者有权授权的模型与渲染图采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，再利用时请署名并注明修改。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，[局部数据](src/base/ways.json) 遵循 ODbL 1.0。材质、植被和天空来自 [Poly Haven](https://polyhaven.com/license)。字体和其他第三方资料保留各自许可，详见 [CREDITS.txt](CREDITS.txt)。
