# Surreal Landscape Collage

一个用于生成高饱和、具有明确空间隐喻的超现实风景拼贴图的 Codex Skill。

它的重点不是给照片套一层滤镜，而是保留原始主体与构图骨架，同时引入一个一眼可读的“不可能事件”：折起的海岸、倒置的海面、从洗衣机滚筒中流出的风景，或贯穿天空的垂直河流。

## 特性

- 支持纯文字生图，也支持上传照片后的图生图重构。
- 图生图保留主体身份、姿态、透视、地标和主要几何关系。
- 每张图至少有一个清晰的视觉概念和两处空间/深度干预。
- 使用 palette rotation，避免系列作品全部变成红蓝或 teal/coral。
- 颜色按 dominant / supporting / accent 分工，而不是把所有物体平均高饱和。
- 保留高清摄影材质，只使用克制的颗粒、灰尘和边缘色偏。
- 不复制具体艺术家的签名构图或作品。

## Before / After

以下四组展示图使用 `gpt-image-2.5-sunburst` 生成。左侧是干净写实底图，右侧是使用本 Skill 的概念重构结果。

| 原图 | 图生图结果 |
|---|---|
| ![Bus stop before](showcase/before-after/base-01-bus-stop.png) | ![Bus stop after](showcase/before-after/result-01-bus-stop.png) |
| ![Rooftop before](showcase/before-after/base-02-rooftop.png) | ![Rooftop after](showcase/before-after/result-02-rooftop.png) |
| ![Laundromat before](showcase/before-after/base-03-laundromat.png) | ![Laundromat after](showcase/before-after/result-03-laundromat.png) |
| ![Orchard before](showcase/before-after/base-04-orchard.png) | ![Orchard after](showcase/before-after/result-04-orchard.png) |

也可以直接查看四张横向对比板：

- [Bus stop — folded coast](showcase/boards/01-bus-stop-before-after.jpg)
- [Rooftop — inverted ocean](showcase/boards/02-rooftop-before-after.jpg)
- [Laundromat — landscape washer](showcase/boards/03-laundromat-before-after.jpg)
- [Orchard — vertical river](showcase/boards/04-orchard-before-after.jpg)

## 使用

把这个目录安装为 Codex Skill 后，可以直接这样使用：

```text
使用 $surreal-landscape-collage 生成一张……
```

上传照片时，可以这样说：

```text
使用 $surreal-landscape-collage 把这张照片重构成一张适合社交媒体分享的超现实拼贴图，保留人物和构图，但加入一个明确的空间隐喻。
```

## 目录

```text
surreal-landscape-collage/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── composition-archetypes.md
│   ├── palette-system.md
│   └── prompt-template.md
├── assets/
├── scripts/make_samples.py
└── showcase/
    ├── before-after/
    └── boards/
```

## 色彩系统

Skill 内置多套色彩家族，例如 ochre / ultramarine / sage、indigo / lemon / mineral gray、terracotta / mint / lilac 和 amber / olive / ink。系列创作还会轮换配色关系，避免只是把红蓝模板换成另一组互补色。

详细规则见 [`references/palette-system.md`](references/palette-system.md)。

## 边界

这是原创的超现实拼贴视觉词汇，不用于普通照片滤镜、泛化的梦幻壁纸、写实旅行照，也不复刻在世艺术家的具体作品。
