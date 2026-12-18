# 东北大学浑南校区 · v2

[浏览 426 个机位](https://stephenzhang0529.github.io/NEU-Hunnan-3D/) · [查看建模源码](https://github.com/stephenzhang0529/NEU-Hunnan-3D/tree/main/src) · [构建指南](https://github.com/stephenzhang0529/NEU-Hunnan-3D/blob/main/BUILD.md)

**直接编辑**请下载 `NEU-Hunnan-v2.blend`，用 Blender 4.5 LTS 打开。工程已打包 47 张图像，打开后默认面向生活服务中心北入口。建议先另存一份副本。

本次更新涵盖学生公寓、生活服务中心、各校门和校园道路。可走进图书馆、阶梯教室、计算机与语音教室、华天馆和寝室样段，也可切换至田径场夜景。室内仅重建有资料支持的代表空间，部分形态与尺寸为推估。

在 Blender 文本编辑器中打开「01 · 选择机位和光照.py」，将 `VIEW` 设为 1 至 426 的整数。鼠标留在编辑器中按 Alt + P，再按 F12 渲染。可试试 21 号图书馆中庭、146 号华天馆或 14 号夜场。无需开启脚本自动执行。

**从源码重建**　解压本分支的 ZIP 后，请在根目录按 [BUILD.md](BUILD.md) 操作。使用 `INPUTS.sha256` 校验构建输入。脚本会下载并校验 v1.0.0 底模。发布页的 `SHA256SUMS` 仅对应原始发布附件。

## 许可与第三方素材

- **程序**　[MIT](LICENSE) 适用于项目有权许可的原创程序和配套软件文档。脚本所含字形、图案和外部数据按各自权利处理。
- **模型与渲染图**　[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 仅覆盖贡献者有权许可的原创部分。分享时请注明作者、来源、许可与修改。
- **地图数据**　© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) · [数据与使用说明](credits/OSM.md)。

**校徽、手书校名、建筑题字、雕塑、建筑设计等涉及的第三方权利不随项目授予。** 工程中的曲线、网格及源码中的图形坐标也适用此边界。提取、改编或再发布前请核实所需权限。详见[第三方素材与许可声明](THIRD_PARTY_NOTICES.md)及[资料来源](credits/CREDITS.txt)。
