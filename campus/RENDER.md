# 从任意视角渲染校园

用 Blender 4.5 LTS 打开 `NEU-Hunnan.blend`。建议先另存副本。原场景采用米制单位，+Y 朝北，+X 朝东。预设相机 01 到 46 分别保存在各建筑或摄影集合里。

1. 在大纲视图按编号搜索相机，选中后在 3D 视图按 Ctrl + 数字键盘 0，将它设为活动相机。数字键盘 0 可切换到相机视角。
2. 想自己构图时，先在 3D 视图找到合适角度。按 Shift + A 新建相机，设为活动相机后，按 Ctrl + Alt + 数字键盘 0 对齐当前视图。也可以给位置和旋转插入关键帧做漫游。
3. 用 F12 试渲。室外和室内的曝光、灯光会有差异。整座校园的图书馆有五层公共空间，其他建筑大多只有外部结构。
4. 如要重新渲染影集中已有的机位，可在解压后的目录使用下列命令。若下载的是单个文件，请先下载[项目源码](https://github.com/stephenzhang0529/NEU-Hunnan-3D/archive/refs/heads/main.zip)，在解压目录里把命令中的工程路径替换为实际路径。

```bash
blender -b campus/NEU-Hunnan.blend --disable-autoexec --python-exit-code 1 -P src/render.py -- 21
```

默认生成小图。Linux 或 macOS 下可加 `MODE=masters` 使用对应机位的原始输出宽度与采样上限，或设 `PX=1920 SPP=64` 缩短预览时间。脚本把文件写入脚本旁的 `preview/` 或 `masters/`。Windows PowerShell 可在命令前执行 `$env:MODE="masters"`，用完后执行 `Remove-Item Env:MODE`。

```bash
MODE=masters blender -b campus/NEU-Hunnan.blend --disable-autoexec --python-exit-code 1 -P src/render.py -- 21
```

光照脚本按已知编号选择相机和太阳方位，14 号加载夜场灯光。新建机位请自行设定灯光并通过 Blender 渲染。不同显卡、Blender 版本、光线采样与降噪设置可能令像素存在差异。
