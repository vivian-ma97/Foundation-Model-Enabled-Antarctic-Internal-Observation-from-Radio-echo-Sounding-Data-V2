[首页](../README.md)  /  [论文](../papers/README.md)  /  [数据集](../datasets/README.md)  /  [代码](../code/README.md)

# 南极冰盖冰雷达资源库

![综述图 1](../assets/foundation-model-roadmap.png)

[图 1 原图](../assets/foundation-model-roadmap.png) · [新增文献与中文笔记](updates.md) · [甘布尔采夫实测剖面](gambit.md)

沿综述第 III 节，从冰盖表面依次进入粒雪、冰内层、冰底界面和冰下环境。点击数字可直接浏览相应类别。跨层位的方法与综述单独列出。

| 观测对象 | 研究问题 | 论文 | 数据集 | 代码 |
|:--|:--|:--:|:--:|:--:|
| **表面与浅层粒雪**<br>§III-A · Table III | 如何从浅层雷达回波识别积雪、埋藏层与冰裂隙？ | [16](../papers/01-surface-firn/README.md) | [4](../datasets/01-surface-firn/README.md) | [2](../code/01-surface-firn/README.md) |
| **冰内层与内部结构**<br>§III-B · Table IV | 如何沿测线追踪反射层，并保持相邻层位的顺序和间距？ | [16](../papers/02-englacial-layers/README.md) | [6](../datasets/02-englacial-layers/README.md) | [3](../code/02-englacial-layers/README.md) |
| **冰底界面制图**<br>§III-C · Table V | 冰底在哪里？冰有多厚？如何重建测线之间的冰下地形？ | [14](../papers/03-ice-bed/README.md) | [6](../datasets/03-ice-bed/README.md) | [6](../code/03-ice-bed/README.md) |
| **冰底结构与物质**<br>§III-D · Table VI | 冰底回波能为冰下水体、干湿状态和冰下目标提供哪些证据？ | [15](../papers/04-basal-environments/README.md) | [6](../datasets/04-basal-environments/README.md) | [3](../code/04-basal-environments/README.md) |
| **通用方法与综述**<br>§II & §IV · Table VII | 哪些方法可以跨目标复用？目前有哪些迁移证据？ | [21](../papers/05-shared-methods/README.md) | [2](../datasets/05-shared-methods/README.md) | [2](../code/05-shared-methods/README.md) |

## 三条阅读路径

- **追踪冰内反射层**　从 [IRHMapNet](../papers/02-englacial-layers/2025-irhmapnet.md) 进入雷达剖面、标注掩膜与代码。
- **定位冰底界面**　从 [IceAnatomy](../papers/03-ice-bed/2025-iceanatomy.md) 了解表面和冰底标注、数据划分与基线实验。
- **识别冰下湖**　从 [ABC-Stacking](../papers/04-basal-environments/2025-abc-stacking.md) 查看东南极甘布尔采夫山脉的应用，再对照[冰下湖目录与雷达测线](../datasets/04-basal-environments/README.md)了解数据来源。

## 综述与研究路线

第 II 节回顾对地观测基础模型，第 III 节梳理冰雷达解译研究，第 IV 至 VI 节提出面向南极冰雷达基础模型的框架、评测思路与分阶段路线。库中也收录了格陵兰等区域的迁移研究。实际使用时，请核对调查区域、数据版本、项目开放程度和使用条款。

论文页中的 Ref. 编号对应综述参考文献。Further reading 表示补充阅读。文章标题、引文及原始摘录保留英文。新增条目另附中文研究笔记。下载后用浏览器打开 [index.html](../index.html)，即可切换中文界面并检索资源。
