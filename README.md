# Mellow Ochre

A quiet Chrome theme in warm paper, charcoal, and soft terracotta.

Mellow Ochre is an original, minimal theme designed for long work sessions, using a palette sampled from Anthropic's public website. It contains no JavaScript, requests no permissions, and collects no data.

## Install locally

1. Open `chrome://extensions`.
2. Turn on **Developer mode**.
3. Choose **Load unpacked**.
4. Select this repository folder.

Chrome allows one active theme at a time. To remove it, open Chrome settings, choose **Appearance**, then select **Reset to default**.

## Build

Install the development dependency, render the raster assets, and package the theme:

```powershell
python -m pip install -r requirements-dev.txt
python scripts/render_assets.py
powershell -ExecutionPolicy Bypass -File scripts/package.ps1
```

The upload-ready archive is written to `dist/mellow-ochre-1.0.0.zip`. Store listing artwork remains outside the archive.

---

# Mellow Ochre · 柔和赭黄

一款以暖灰纸色、炭黑和柔和陶土色构成的安静 Chrome 主题。

Mellow Ochre 是为长时间工作设计的原创极简主题，配色取样自 Anthropic 的公开官网。它不包含 JavaScript、不请求任何权限，也不收集任何数据。

## 本地安装

1. 打开 `chrome://extensions`。
2. 开启右上角的**开发者模式**。
3. 选择**加载已解压的扩展程序**。
4. 选择本仓库目录。

Chrome 同一时间只能启用一个主题。如需移除，请打开 Chrome 设置，在**外观**中选择**重置为默认设置**。

## 构建

安装开发依赖、生成 PNG 资源并打包：

```powershell
python -m pip install -r requirements-dev.txt
python scripts/render_assets.py
powershell -ExecutionPolicy Bypass -File scripts/package.ps1
```

可上传的压缩包将生成于 `dist/mellow-ochre-1.0.0.zip`，商店宣传素材不会进入主题压缩包。
