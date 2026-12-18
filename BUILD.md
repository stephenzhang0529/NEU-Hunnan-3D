# v2 工程与建模指南

[在线图集](https://stephenzhang0529.github.io/NEU-Hunnan-3D/) · [发布文件](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/tag/v2.0.0) · [English quick start](https://github.com/stephenzhang0529/NEU-Hunnan-3D/blob/main/README_EN.md)

## 在 Blender 中浏览

用 Blender 4.5 LTS 打开 `NEU-Hunnan-v2.blend`，另存副本后再编辑。场景以米为单位，+X 朝东，+Y 朝北。默认相机为 **60 号生活服务中心北入口**，画幅为 2560 × 1440。47 张图像已打包。视口中的简化树冠用于减轻交互负担，Cycles 渲染时会显示枝叶。

1. 将任意面板切换到文本编辑器。打开「02 · 机位索引.txt」，也可在图集中按地点查找机位编号。
2. 打开「01 · 选择机位和光照.py」，把开头的 `VIEW=0` 改成 `VIEW=14`。使用整数，个位数无需前导零。
3. 鼠标停在文本编辑器中，按 **Alt + P** 运行。脚本会切换到田径场夜景，同时设置日照、场灯、雾效、曝光和画幅。按 **F12** 渲染。

换回 `VIEW=60` 可以查看外景日照。用 `VIEW=21` 查看图书馆中庭。设置为 0 时读取当前编号相机的预设。全程无需开启脚本自动执行。

## 从源码生成工程

v2 在上一版校园底模上增建和替换几何。GitHub 的 [v1.0.0](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/tag/v1.0.0) 对应这份 46 机位底模。已建好的图书馆主体与内景、田径场等随底模载入。新一轮建模、场地调整、材质和机位由本版代码生成。

下载并解压[含许可声明的 v2 分支源码包](https://github.com/stephenzhang0529/NEU-Hunnan-3D/archive/refs/heads/campus-v2.zip)，或使用主分支根目录。原始发布包 `NEU-Hunnan-v2-source.zip` 仍可用于复现。以下命令在 Linux 和 Bash 下执行。建模只需 Blender 4.5.17 LTS、curl 和常用 GNU 命令行工具，可在 CPU 上完成。首次运行会下载约 441 MB 的底模，请预留数 GB 磁盘空间。

```bash
sha256sum --quiet -c INPUTS.sha256
export BLENDER=/path/to/blender
bash build.sh
```

如果 Blender 已在 PATH 中，可略过第二行。离线使用时，先将 v1.0.0 中的 `NEU-Hunnan.blend` 复制到项目根目录，命名为 `baseline.blend`。脚本会核对 SHA-256，并在输入有误或输出已存在时停止。不要把 v2 本身当作底模。

| 路径 | 用途 |
| --- | --- |
| `baseline.blend` | 原始校园，仅供读取 |
| `delivery/NEU-Hunnan-v2.blend` | 新生成的可编辑工程 |
| `logs/rebuild.log` | 各模块的构建进度 |
| `info/NEU-Hunnan-v2-build.json` | 对象、集合、机位与新增构件统计 |

在只有公开底模的环境中，Blender 保存时可能提示 `Keeping packed image`。这是因为外部贴图源文件没有随底模分发，Blender 会保留已嵌入的图像。验证时请检查 `info/NEU-Hunnan-v2-package.json` 中的 `packed_image_count` 为 47 且 `dependencies` 各项为空。

`INPUTS.sha256` 用于核对未修改的源码。发布页的 `SHA256SUMS` 则用于核对下载的成品和源码压缩包。Blender 保存时的对象顺序和环境可能影响文件摘要，请用下方检查对比重建结果。

## 修改模型

[构建入口](src/build.py) 按顺序调用不同模块，各模块共用场景和材质。改动后在新的工作目录重建，保留已有工程。

| 想改的内容 | 建议从这里读起 |
| --- | --- |
| 宿舍、寝室和生活服务中心 | [dorms.py](src/dorms.py)、[rooms.py](src/rooms.py)、[living.py](src/living.py) |
| 阶梯教室、斜门与机房 | [lecture_bench.py](src/lecture_bench.py)、[angled_doors.py](src/angled_doors.py)、[class_labs.py](src/class_labs.py) |
| 华天馆和金属铭牌 | [huatian.py](src/huatian.py)、[signmetal.py](src/signmetal.py) |
| 校门、街道与铺装 | [portals.py](src/portals.py)、[roads.py](src/roads.py)、[几何输入](info/) |
| 相机、灯光和夜景 | [shots.py](src/shots.py)、[view_settings.py](src/view_settings.py)、[floodlights.py](src/floodlights.py) |

## 检查重建结果

先完成一次重建。检查脚本需要本次构建生成的报告。Blender 负责重开工程、追踪射线并记录几何，外部 Python 3.12 负责检查道路、树木和通行间距。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
export PYTHON="$PWD/.venv/bin/python"
bash src/validate.sh
```

结果写入 `info/NEU-Hunnan-v2-review.json`。正常情况下 `flags` 为空，机位编号 1 至 426 连续且无重复，打包图像为 47 张。不同机器上也可先运行 `bash src/validate.sh --blender-only`，再将生成的 info 目录带到装有 Python 依赖的环境，执行 `bash src/validate.sh --reports-only`。

## 批量出图

在源码根目录运行。直接下载的工程可放在 `delivery/` 下，也可通过 `MODEL` 指定文件路径。下面依次演示 CPU 小样、单卡精细渲染和全景点位测高。输出分别位于 preview、renders 和 raw/panoramas。GPU 模式使用 NVIDIA OptiX。

```bash
ATLAS_CPU=1 PX=960 SPP=8 bash src/shoot.sh 60
GPUS=0 ATLAS=1 OUT=renders FMT=PNG bash src/shoot.sh 21 146 14
bash src/pano.sh survey
GPUS=0 bash src/pano.sh 1
```

静帧的 426 个编号和全景的 42 个点位单独计数。全景坐标见 [lookouts7.json](info/lookouts7.json)。可用 `GPUS="0 1"` 把不同机位分配到两张卡上。

## 来源与许可

构建和渲染不会重新授权底模中的第三方素材。请同时查看[第三方素材声明](THIRD_PARTY_NOTICES.md)和[地图数据许可](credits/OSM.md)。v1 底模及 v2 源码中的校徽、手书题名和其他艺术作品所涉及的第三方权利均不随代码或模型许可授予。

请保留 [地图和素材署名](credits/CREDITS.txt)、[中文字体说明](credits/FONT-NOTICE.txt)、[中文字体许可](credits/FONT-LICENSE.txt) 和 [Liberation 字体许可](credits/Liberation-LICENSE.txt)。参考照片、视频和卫星底图未随源码分发。
