# Northeastern University · Hunnan Campus in Blender

**[Download the v2 scene](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v2.0.0/NEU-Hunnan-v2.blend)** · [Gallery](https://stephenzhang0529.github.io/NEU-Hunnan-3D/) · [Camera map](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#map) · [Camera index](CAMERAS.md) · [Modeling scripts](src/) · [Licensing](THIRD_PARTY_NOTICES.md) · [中文](README.md)

[![Aerial view of the library and academic buildings along the campus axis](docs/views/05.webp)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#5)

*Camera 05 · Library and academic buildings. Select any preview to open the corresponding gallery view.*

This unofficial Blender and Python reconstruction of Northeastern University’s Hunnan campus in Shenyang brings the campus grounds and selected interiors into one editable scene. The v2 update covers student housing, the service center, campus gates, façades, roof details, crossings, street trees and the waterfront. The gallery was rendered in Cycles.

The scene contains **426 cameras** and **47 packed images**. Its visible meshes contain about **36.7 million triangles** when shared mesh data is counted once, before expanding instances.

## Explore the campus

| 60 · Student service center | 21 · Library atrium |
| --- | --- |
| [![Sunlit brick fins at the student service center](docs/thumbs/60.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#60) | [![Atrium bridges and skylight](docs/thumbs/21.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#21) |
| **100 · Lecture hall** | **415 · Computer lab** |
| [![Tiered lecture hall](docs/thumbs/100.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#100) | [![Computer desks](docs/thumbs/415.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#415) |
| **146 · Huatian exhibition hall** | **242 · Projecting brickwork** |
| [![Tree-shaped light and curved display cases](docs/thumbs/146.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#146) | [![Brickwork detail](docs/thumbs/242.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#242) |
| **73 · Dormitory room study** | **341 · Footbridge** |
| [![Loft beds and desks](docs/thumbs/73.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#73) | [![Footbridge under the willows](docs/thumbs/341.jpg)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#341) |

[![Camera 14, stadium lights at night](docs/views/14.webp)](https://stephenzhang0529.github.io/NEU-Hunnan-3D/#14)

## Open and render

Open the [complete scene](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/download/v2.0.0/NEU-Hunnan-v2.blend) in Blender 4.5 LTS. Save a copy before editing. Units are meters, with +X east and +Y north.

In the Text Editor, open **01 · 选择机位和光照.py**. Set `VIEW=14`, keep the pointer over the editor and press **Alt + P**. Press **F12** to render the stadium at night. Try 21 for the library atrium or 60 for the default daytime view. The script sets the camera, lighting, exposure, haze and aspect ratio together. Automatic script execution can stay off.

## Rebuild v2

Extract the [source package with notices](https://github.com/stephenzhang0529/NEU-Hunnan-3D/archive/refs/heads/campus-v2.zip) or use the repository root on Linux. Run the following commands with Blender 4.5.17 LTS, Bash and curl installed.

```bash
sha256sum --quiet -c INPUTS.sha256
export BLENDER=/path/to/blender
bash build.sh
```

The build downloads and verifies the [46-camera base scene](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/tag/v1.0.0) and writes `delivery/NEU-Hunnan-v2.blend`. To work offline, supply the base as `baseline.blend`. Existing output is protected. To validate a new build, install the Python 3.12 dependencies in a virtual environment and run the checks.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
PYTHON="$PWD/.venv/bin/python" bash src/validate.sh
```

See the [build guide](BUILD.md) for module paths, batch rendering and 42 separate panorama positions. The [release](https://github.com/stephenzhang0529/NEU-Hunnan-3D/releases/tag/v2.0.0) retains the original ZIP and its download checksums. Use the included `INPUTS.sha256` to verify the build inputs of the branch archive. The [earlier generator](legacy/v1/) and [standalone models](models/) remain available.

## Scope and licensing

Some dimensions and details, including the smaller west gate, are estimates. Interiors cover selected spaces. Gallery views come from several rendering passes. Use the v2 scene as the current reference. Please include the camera number and location when [reporting a discrepancy](https://github.com/stephenzhang0529/NEU-Hunnan-3D/issues). [Pull requests](https://github.com/stephenzhang0529/NEU-Hunnan-3D/pulls) are welcome.

- **Software** · [MIT](LICENSE) covers original code and accompanying software documentation that the contributors can license. Embedded artwork and external data retain their own terms.
- **Models and renders** · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) applies only to licensable original contributions. Credit the creators, identify the source and licence, and indicate changes when sharing.
- **Map data** · © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) · [Data and reuse notes](credits/OSM.md).

**Neither project licence grants third-party rights in institutional marks, calligraphy, sculptures or architectural designs.** This includes outlines stored as coordinates, curves and meshes. Check permissions before extracting or redistributing them. See [Third-party notices](THIRD_PARTY_NOTICES.md) and [sources](credits/CREDITS.txt).
