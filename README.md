# HaVi Luka Pixel Ship

A rotatable pixel-art sailboat built from 86 stacked sprite slices. The ship is modeled procedurally from reference, not reconstructed by an image-to-3D model. No reference images are shipped or required.

![HaVi Luka pixel sailboat](HaVi-Luka-cover.png)

## Preview

Download and open `HaVi-Luka-preview.html` in a browser. It runs offline without a server. Drag the ship to rotate, or use **Explode layers** to see how the stack is built.

## Assets

- `HaVi-Luka.glb`: voxel mesh with unlit vertex colors, Y-up, bow along +X. The units are meters.
- `HaVi-Luka-slices.png`: 86 ordered slices, 128 × 68 px each, packed into eight columns. Read left to right, top to bottom, starting at the ship's base.
- `build_ship.py`: source for the model, slice atlas, preview, and 48 fps turntable.

## Rebuild

With Python 3.10 or newer, run:

```sh
python -m pip install -r requirements.txt
python build_ship.py
```

The script writes generated files next to itself, including an MP4 and a ZIP. The script does not use any network services.

中文：这是一个像素切片叠层建模样例，不是通用的图片转 3D 工具。下载 HTML 后双击即可预览，拖动可旋转，也可以拆开查看每层切片。
