# 第三方素材与许可范围 · NEU Hunnan 3D

本项目独立重建东北大学浑南校区，未代表学校或设计单位发布。工程为保留场景细节，包含适用不同条款的内容。**能下载一个文件，不代表其中所有元素都适用同一许可。** 下表适用于本仓库、Blender 工程、源码包、图集和历史发布文件中实际包含的内容。

## 按用途选择许可

| 你要使用的内容 | 适用范围与署名 |
| --- | --- |
| 原创程序 | [MIT](LICENSE) 适用于贡献者有权许可的建模算法、构建与校验脚本、渲染工具、图集前端程序及其配套软件文档。分发软件副本或其实质部分时保留版权声明和 MIT 许可全文。写在代码里的字形坐标、标识图案和其他素材应单独判断。 |
| 原创模型和渲染图 | 贡献者有权许可的原创几何、场景编排、材质设计及渲染图中的原创表达适用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。可复制、改编及商用。分享时请合理署名，保留随附的相关声明、来源与许可链接，标明改动，保留此前的修改说明。见[离线许可全文](credits/CC-BY-4.0.txt)。 |
| 校标、书法、雕塑及建筑设计 | 本项目的 MIT 和 CC BY 4.0 均不授予这些元素所涉及的第三方权利，也不授予商标、肖像等权利。下文列出识别位置和来源。 |
| 地图数据、植被、贴图、字体 | 各自适用下列许可。提取或单独分发时仍按原条款处理。 |

**模型或图片署名示例**

> 《东北大学浑南校区》· NEU Hunnan 3D contributors · [项目来源](https://github.com/stephenzhang0529/NEU-Hunnan-3D) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)（限项目可授权部分）。本次修改为调整相机与日照。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。

请按实际改动和所用素材调整示例。仅复用程序时按 MIT 处理。若画面还含校徽、书法、雕塑等，署名不能代替所需的第三方许可。

## 随场景出现的标识、书法及艺术作品

| 内容 | 识别位置和来源 |
| --- | --- |
| 东北大学校徽、手书校名 | 校门、建筑入口浮雕、学院铭牌等。v2 的 `info/reliefs.json` 保存了四个题字与校徽的轮廓数据，`src/signmetal.py`、`src/portals.py`、`src/east.py` 将它们制作成曲线、门扇图案和石刻。v1 底模内也有相关几何。[校方资料](https://www.neu.edu.cn/xygk/dxwh.htm) 介绍了林徽因的校标原设计、现行校标的调整和张学良题写的校名。 |
| 华天楼、华天馆及江河建筑楼题字 | v2 的 `src/lettering.py`、`src/jangho.py` 含笔画轮廓。校方记载“华天楼”由刘积仁手书。其他题字需分别核实。 |
| 李华天教授纪念像、基座铸字 | v2 的 `src/sculpture.py`、`src/bustletters.py` 和对应场景，含机位 161–166、188–189。塑像捐建背景和楼名来源见[东北大学揭幕报道](https://neunews.neu.edu.cn/info/1002/899251.htm)。捐建信息不构成再许可。 |
| 建筑、展陈和参考资料 | 项目自行建模并不转让建筑、室内设计、展品、摄影、影像、图纸或地图底图的原有权利。引用链接只用于说明来源。 |

这些权利不随文件格式变化而转移。将轮廓改成网格、合并进场景或渲染成图片，也需要结合具体用途判断。公开再分发、抽取图案、制作商品或用作品牌标识前，请核实是否已有相应授权或其他合法依据。没有相应依据时，请先取得许可，或在自己的版本中替换有关元素。不得以项目名义暗示学校、作者或其他机构认可或赞助。

## OpenStreetMap 数据

地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。地图数据库采用 [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/)（ODbL）。本版本提供[局部地图数据](credits/ways.json)、[数据说明](credits/OSM.md)和[离线许可全文](credits/ODbL-1.0.txt)。旧版生成器使用 [legacy/v1/src/base/ways.json](legacy/v1/src/base/ways.json)。[图集副本](docs/credits/ways.json) 省略了个别标签，坐标相同。

数据保留 OSM 要素编号和部分标签，转换为校园局部米制坐标，X 轴向东，Y 轴向北。公开传递数据库时，请保留原有权利声明并随附 ODbL 全文或许可地址。公开使用衍生数据库或由其生成的作品时，应按第 4.4、4.6 条处理同许可共享与机器可读数据提供义务，可按条款提供完整衍生库或足以重建它的变更资料。

使用数据生成地图、图片或视频时，请在合理可见的位置标明来源及许可。单纯使用数据生成的作品不会仅因此整体改用 ODbL。参考 [OSMF 署名指南](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)。该许可不涵盖其他来源的卫星影像或地图服务。

## 材质、植被和字体

[Poly Haven](https://polyhaven.com/license) 的下列资产适用 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)，包括在场景中使用的贴图和植被模型。

- 表面材质 · `brick_wall_08`、`grass_ground`、`concrete_pavement`、`asphalt_02`
- 植被 · `tree_small_02`、`island_tree_02`、`shrub_01`、`shrub_03`、`fir_sapling_medium`
- 天空 · `kloofendal_48d_partly_cloudy_puresky`

- Droid Sans Fallback（`src/Han.ttf`）采用 Apache License 2.0。见[版权声明](credits/FONT-NOTICE.txt)及[许可全文](credits/FONT-LICENSE.txt)。
- Liberation Serif Bold（`src/LiberationSerif-Bold.ttf`）采用 SIL Open Font License 1.1。见[版权及许可全文](credits/Liberation-LICENSE.txt)。
- 早期生成器内的同款中文字体附有[版权声明](legacy/v1/src/FONT-NOTICE.txt)及[许可全文](legacy/v1/src/FONT-LICENSE.txt)。

字体许可仅适用于相应字体软件，不覆盖另行描绘或提取的书法与校徽。其他来源及建模依据见 [资料与署名](credits/CREDITS.txt)。

## 版本和反馈

本说明解释项目可授予的范围，不撤销既有的有效许可，不排除法定例外，也不代表已取得所有第三方的授权。旧标签和发布附件可能早于本说明。使用历史文件时，可查阅[当前声明](https://github.com/stephenzhang0529/NEU-Hunnan-3D/blob/main/THIRD_PARTY_NOTICES.md)及文件随附的许可。

如发现来源或署名有误，请通过 [Issues](https://github.com/stephenzhang0529/NEU-Hunnan-3D/issues) 提供版本、文件路径或机位编号与可公开查阅的依据。请勿在公开讨论中上传未获许可的原件、合同或个人证件。

## English summary

MIT covers only project-owned or licensable original software and its accompanying software documentation. CC BY 4.0 covers only the original contributions to models and renders that the contributors can license. Credit NEU Hunnan 3D contributors, link to the project and licence, and indicate changes when sharing. Neither grant covers third-party rights in the university emblem, calligraphy, sculpture, architecture or exhibits, including outlines embedded in scripts and geometry. No affiliation or endorsement is implied. Check the rights for your intended use. OpenStreetMap data © OpenStreetMap contributors is under ODbL 1.0. The listed Poly Haven assets are CC0. Fonts retain their own licences.
