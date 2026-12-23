# 迪利广场研究项目

[英文主页](../../README.md) · [研究正文](../STUDY.md) · [复算说明](../REPRODUCE.md) · [后续课题](../ROADMAP.md)

本项目把原始影像的测量、历史测绘资料的复算、三维场景和简化力学模型分开存放。建议先看下列两份报告，再对照原始数据表核查。公开版用坐标、示意图和自制渲染图替换了档案影像，保留了论证和文献索引。

| 内容 | 入口 |
| --- | --- |
| 第一阶段，头部后移能否定位第二名枪手 | [八页 PDF](https://github.com/earthwalker17/jfk/releases/download/v0.1.0/direction.zh.pdf) · [HTML 源文件](direction.html) · [方向图](direction-map.png) |
| 第二阶段，三维复原与误差复核 | [六页 PDF](https://github.com/earthwalker17/jfk/releases/download/v0.1.0/reconstruction.zh.pdf) · [HTML 源文件](reconstruction.html) · [全景俯视图](plaza-map.png) |
| 交互查看 | [中文版离线查看器](https://github.com/earthwalker17/jfk/releases/download/v0.1.0/Dealey-Viewer.zh.html) · [早期方向演示源码](direction-test.html) |
| 制作素材 | [Blender 工程和 GLB](../../models) · [11 张静帧](../../media/stills) · [33 秒中文演示](../../media/direction-study.zh.mp4) |

下载离线查看器后用支持 WebGL 2 的浏览器打开。选择“误差对照”可以比较三种文献参考点。旋转、平移和缩放只改变观察角度。人体和车队为静态比例模型。公开展示时请注明“三维复原示意”。

## 建议优先复核的三处

1. [逐帧变化](../../data/film/changes.csv)中，Z312→313 的主读数为向前 12 像素，Z313→317 为向后 38 像素。紧邻的 Z313→314 单独看，方向仍不确定。测量对象是车身配准后的发际轮廓。
2. [留出点误差](../../data/validation/framecheck.csv)显示隔框与发际分别偏离 17.79 和 41.83 像素。这是单张渲染图与扫描图的配准误差，不能直接拿来修正相邻胶片帧的相对位移。
3. [立面结果](../../data/validation/checks.json)中的约 3.76 米高差依赖基准选择。下一步优先寻找 HSCA 卷 VI 图 II-12 的原始底图、坐标和高程定义。现有结果不足以独立锁定另一扇窗或第二名枪手。

## 复算与资料边界

在项目根目录按[复现指南](../REPRODUCE.md)安装依赖。运行 `python reproduce.py` 可重算 11 张表。持有获准使用的原始影像或指定取样条带时，再运行 `python reproduce.py --images 输入目录`，可检查全部 21 张表。来源、档案号与哈希见 [data/provenance](../../data/provenance)。

原片可能包含严重受伤画面。公开仓库与发行包均不含这些画面。原始影像、档案扫描件和带截图的研究报告不在项目开源许可范围内，详见[权利说明](../../RIGHTS.md)。
