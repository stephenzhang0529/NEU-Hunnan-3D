# 构建与渲染 / Build and render

[项目许可与第三方素材](../../THIRD_PARTY_NOTICES.md) · [旧版资料说明](CREDITS.txt) · [地图数据与许可](src/base/OSM.md)

## 完整校园 / Full campus

先下载 [NEU-Hunnan.blend](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v1.0.0/NEU-Hunnan.blend)。保留这个文件即可编辑和渲染。下方源码生成步骤是可选项。需要用影集参数重新渲染时，将单文件放在主分支的仓库根目录（与 build.sh 同级），再从根目录执行下面的命令。

Download the full scene separately. Open it directly to edit. For scripted rendering, place the file in the repository root, alongside build.sh. Run the following command there.

```bash
blender -b NEU-Hunnan.blend --disable-autoexec --python-exit-code 1 -P src/render.py -- 21
```

默认输出预览。完整工程支持从 01 到 46 号机位。脚本输出到 src/preview 或 src/masters。使用 `MODE=masters` 会套用相应机位的高清分辨率和采样上限，计算量较大。详情见[自定机位与光照](https://github.com/stephenzhang0529/NEU-Hunnan-3D/blob/campus-v1/campus/RENDER.md)。原始采样来自渲染记录，未逐个机位重新渲染比对。

```bash
MODE=masters blender -b NEU-Hunnan.blend --disable-autoexec --python-exit-code 1 -P src/render.py -- 21
```

## 单体模型

用 Blender 4.5 LTS 打开 `models/` 中任一文件。数字小键盘 0 切换相机视角，F12 渲染当前相机。建议先将分辨率百分比及采样上限调低试渲。要修改模型，请另存副本。

从仓库根目录运行下列命令可以检查三个下载文件是否完整。

```sh
sha256sum -c models/SHA256SUMS
```

## 从源码生成基础校园（可选）

在 Linux 下准备 Bash、Python 3.10 或更新版本、Blender 4.5 LTS。原展示版使用 Blender 4.5.17。把 Blender 加入 PATH 或用 BLENDER 指定可执行文件的绝对路径。首次构建从 Poly Haven 下载 CC0 资源，之后复用本地资源并联网检查元数据。构建不依赖八张显卡。

On Linux, install Python 3.10+, Bash and Blender 4.5 LTS. Run the following from the repository root. An Internet connection is needed for Poly Haven asset metadata and downloads. To use a custom Blender executable, set BLENDER to its absolute path.

```bash
bash build.sh
```

每次构建使用独立的 `build/campus.XXXXXX/` 目录，终端会显示实际路径。输出包括 `NEU-Hunnan.blend`、`Library.blend`、三个单体工程及 `model.json`。生成过程不渲染高清图片。各阶段日志与工程文件保存在同一构建目录，基础外景的日志在其下的 `base/` 中。

| 模块 | 功能 |
| --- | --- |
| [base/build.py](src/base/build.py) | 读取局部 OSM 数据，创建建筑、道路、植被和基础机位 |
| [library.py](src/library.py) | 加入五层公共空间、门窗、家具、馆内照明与机位 |
| [upgrade.py](src/upgrade.py) | 增加门楼、综合实验楼、看台和屋顶细节 |
| [audit.py](src/audit.py) | 检查打包图像、外部依赖、相机及网格统计 |
| [render.py](src/render.py) | 按机位设置日照、曝光和渲染参数 |

## 试渲染

进入上一步生成的工作目录。以下命令使用完整的公开版校园文件，以第 21 号图书馆中庭机位输出预览图。脚本优先选择 OptiX，没有可用设备时使用 CPU。用 `DEVICE=CPU` 可显式选择 CPU。

Run this inside the generated working directory. It renders camera 21 to `preview/21.jpg` with OptiX or a CPU fallback.

```bash
PX=1440 SPP=32 MIN=8 MODE=preview blender -b NEU-Hunnan.blend --disable-autoexec --python-exit-code 1 -P render.py -- 21
```

改动最后一个编号即可切换机位，例如 06 田径场、14 看台夜景、17 风雨操场、25 四层书架、36 实验楼 B 座。若要渲染更高分辨率 PNG，可使用下列参数。

```bash
PX=3840 SPP=512 MIN=32 NOISE=.014 MODE=masters blender -b NEU-Hunnan.blend --disable-autoexec --python-exit-code 1 -P render.py -- 21
```

直接按 F12 会沿用保存时的设置。渲染脚本还会调整太阳、玻璃反射、馆内照明和夜景灯光。公开版本和展示版存在几何差异，资源版本及采样参数也会影响成图。

公开版脚本做过语法和文件依赖检查，仍需在安装了 Blender 的环境里完整构建验证。
