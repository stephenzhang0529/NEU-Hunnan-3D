# 构建与渲染 / Build and render

## 单体模型

用 Blender 4.5 LTS 打开 `models/` 中任一文件。数字小键盘 0 切换相机视角，F12 渲染当前相机。建议先将分辨率百分比及采样上限调低试渲。要修改模型，请另存副本。

从仓库根目录运行下列命令可以检查三个下载文件是否完整。

```sh
sha256sum -c models/SHA256SUMS
```

## 生成公开版校园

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
