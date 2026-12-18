# 完整校园 · 46 机位 / Full campus scene

本工程含校徽及手书题名。下载、复用前请参阅[第三方素材与许可声明](../THIRD_PARTY_NOTICES.md)和[地图数据说明](../src/base/OSM.md)。

本目录含一份 Blender 4.5 LTS 工程的 18 个连续二进制分卷。解压下载的 ZIP 后，在本目录中任选一种方式还原。若已下载完整的 `NEU-Hunnan.blend`，直接用 Blender 打开，无需重组。

- **Windows**　双击 `restore.cmd`，脚本会用系统 PowerShell 合并并核对文件。
- **Linux / macOS / Windows**　安装 Python 3.9 或更高版本后运行 `python3 restore.py`。Windows 也可以使用 `py restore.py`。
- **Blender**　打开校验成功的 `NEU-Hunnan.blend`，选中相机后按 Ctrl + 数字小键盘 0 切换。用 F12 渲染当前机位。原工程默认采样较高，可先降低采样和输出分辨率。

After extracting the ZIP, run `python3 restore.py` or double-click `restore.cmd` on Windows. Both options verify the reconstructed file using SHA-256 and refuse to overwrite an existing model. Allow at least 450 MB of extra disk space after extraction. Open the output in Blender 4.5 LTS.

工程约 441 MB，含 46 个相机、图书馆五层公共空间和室外场景。模型图像已打包。部分建筑仅有外观，未复原所有房间。示意性重建，仅供创作。请另存修改版，不要覆盖原件。
校名、校徽、建筑设计及其他第三方权利归相应权利人，作品不代表学校。地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，ODbL 1.0。详见[完整出处及授权](../CREDITS.txt)。

[回到项目主页](https://github.com/stephenzhang0529/NEU-Hunnan-3D) · [机位与渲染](https://github.com/stephenzhang0529/NEU-Hunnan-3D/blob/main/BUILD.md)
