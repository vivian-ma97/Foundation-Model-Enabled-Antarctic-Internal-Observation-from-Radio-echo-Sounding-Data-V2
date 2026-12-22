[Home](../README.md)  /  [News](../guide/updates.md)  /  [Papers](../papers/README.md)  /  [Datasets](../datasets/README.md)  /  [Code](../code/README.md)  /  [Review guide](../guide/README.md)

# Literature update · 22 December 2026

15 additions to the collection. 14 supplement the review bibliography. The entry for Yan et al. corresponds to reference 111. The notes below are editorial summaries.

本次补入 15 篇，其中 14 篇作为拓展阅读，另 1 篇为原稿 [111]。两篇 arXiv 预印本单列出版状态。Ma 等按已分配的卷期标为 2027 年。文献笔记由编者概述。

[Zotero / EndNote · RIS](../catalog/december-2026.ris)

## Surface & shallow firn / 表面与浅层粒雪

### A domain-adversarial wavelet residual network for crevasse detection using ground-penetrating radar

**Dezheng Ji, Deyuan Chen, Bo Zhao, Yan Liu, Xiangbin Cui, Xiaojun Liu** · 2026

*Journal of Radars* · In press · McMurdo & Greenland

Wavelet features and domain-adversarial training help distinguish crevasses from snow layers in ground-penetrating radar records from two polar regions. The reported F1 score of 95.50% is for the study protocol across these data. It should not be quoted as an Antarctic-only score.

利用小波特征和域对抗训练，区分探地雷达上的冰裂隙与连续雪层。数据来自南极麦克默多剪切带与格陵兰。文中报告的 F1 为 95.50%，引用时应交代两地数据的实验设置，不能写成南极单区成绩。

[Reading note](../papers/01-surface-firn/2026-crevasse-domain.md)  /  [Paper](https://radars.ac.cn/article/doi/10.12000/JR25237)

### Ground-penetrating radar images of near-surface glacial crevasses in Antarctica: a review and new data

**Anastasiia Sukhanova, Sergey Popov, Marina Kashkevich, Margarita Stepanova, Ripul Ghosh** · 2026

*Advances in Polar Science 37(3), 293–306* · Journal article · Coastal East Antarctica

Field profiles from several Antarctic stations and numerical models show how crevasses can appear as diffraction hyperbolas in ice or interruptions of layering in firn. Use these signatures to inspect labels across acquisition frequencies and surface conditions. The work does not establish a detector score.

综合南极多个站点的实测剖面与数值模拟，裂隙在冰体中可形成绕射双曲线，在粒雪中也可表现为层理中断或反射减弱。可借此检查不同频率和表层条件下的裂隙标注。文中观察到的特征不能直接当作检测模型的性能指标。

[Reading note](../papers/01-surface-firn/2026-gpr-crevasses.md)  /  [Paper](https://aps.chinare.org.cn/article/doi/10.12429/j.advps.2026.0040)

### Airborne Radar Reveals Area‐Wide Decadal Increase of Surface Mass Balance on the Plateau in Dronning Maud Land, East Antarctica

**Alexandra M. Zuhr, Steven Franke, Olaf Eisen, Daniel Steinhage, Veit Helm, Maria Hörhold, Johannes Freitag, Reinhard Drews** · 2026

*Geophysical Research Letters 53* · Journal article · Dronning Maud Land

Five radar horizons and firn cores constrain changes in surface mass balance from 1209 to 2024 along about 3,000 km of airborne profiles. The roughly 21% increase after 1977 is relative to the earlier mean on the surveyed plateau. Its spatial coverage matters when comparing regions.

研究团队结合约 3,000 km 机载雷达测线、五条反射层和粒雪芯，重建了 1209 至 2024 年的表面物质平衡。1977 年之后较此前长期均值增加约 21%。这个估计适用于调查覆盖的高原区，不能外推至整个南极。

[Reading note](../papers/01-surface-firn/2026-snacc-dml.md)  /  [Paper](https://doi.org/10.1029/2025gl118985) · [Data (profiles)](https://doi.pangaea.de/10.1594/PANGAEA.981128) · [Data (horizons)](https://doi.pangaea.de/10.1594/PANGAEA.983767)

## Englacial layers & internal structures / 冰内层与内部结构

### Radar isochrones as constraints on paleo–ice-sheet model simulations in two off-divide regions of East Antarctica

**Julien A. Bodart, Vjeran Višnjević, Steven Franke, Veit Helm, Olaf Eisen, Antoine Hermant, Alexandra M. Zuhr, Daniel Steinhage, Johannes C. R. Sutter** · 2026

*The Cryosphere 20, 1379–1404* · Journal article · Wilkes Basin & Dronning Maud Land

Observed isochrones test palaeo-ice-sheet simulations that reproduce similar present-day geometries. A horizon about 91,000 years old helps distinguish their histories. This application tests ice-sheet simulations using dated horizons. It is a downstream use of layer traces.

若不同模拟都能再现现代冰盖形态，约 9.1 万年前的实测等时层仍可帮助辨别它们重建的演化历史。研究使用已定年的反射层来检验冰盖演化模拟，展示了层位追踪结果的下游用途。

[Reading note](../papers/02-englacial-layers/2026-isochrone-constraints.md)  /  [Paper](https://doi.org/10.5194/tc-20-1379-2026) · [Data (Wilkes)](https://doi.org/10.5281/zenodo.17348093) · [Data (DML)](https://doi.org/10.5281/zenodo.17348975)

### Self-supervised deep learning for bitemporal change detection in polar radar sounder data

**Elena Donini, Francesca Bovolo** · 2026

*Proceedings of SPIE 14282, 142820Z* · Conference paper · Antarctica · MCoRDS-3

The authors register 2014 and 2016 radargrams from the same flight path. A reconstruction network trained on the reference survey provides features for change-vector analysis. The comparison uses one radar system. Registration errors and differences between instruments remain separate transfer questions.

配准 2014 和 2016 年同一航迹上的 MCoRDS-3 剖面，用参考期训练的重建网络提取特征，再分析变化向量。该实验比较同一系统的两期观测。跨系统迁移和配准误差的影响仍需分别评估。

[Reading note](../papers/02-englacial-layers/2026-repeat-lines.md)  /  [Paper](https://doi.org/10.1117/12.3117033)

### SyntheIce: A Synthetic Radargram Annotation Benchmark for Englacial Layer Reconstruction

**Muhammad Behroze Hassan, Bayu Adhi Tama, Sanjay Purushotham, Vandana P. Janeja** · 2026

*arXiv preprint* · Preprint · Synthetic radargrams

SyntheIce tests whether short fragments can be joined into a continuous layer. Of 600 synthetic radargrams, 150 wide profiles are divided into four adjacent tiles. The tile boundaries give a controlled test for broken traces. Real Antarctic flights introduce other sources of missing echoes.

该基准检验算法能否将短片段连接成连续反射层。共 600 幅合成剖面，其中 150 幅宽剖面分别被切成相邻的四块。相邻切块可以控制跨边界断层的测试条件。南极实测航线中的回波缺失还有其他成因。

[Reading note](../papers/02-englacial-layers/2026-syntheice.md)  /  [Preprint](https://arxiv.org/abs/2611.14728)

### Age–depth distribution in western Dronning Maud Land, East Antarctica, and Antarctic-wide comparisons of internal reflection horizons

**Steven Franke, Daniel Steinhage, Veit Helm, Alexandra M. Zuhr, Julien A. Bodart, Olaf Eisen, Paul Bons** · 2025

*The Cryosphere 19, 1153–1180* · Journal article · Western Dronning Maud Land

Radar profiles from multiple instruments were tied to the EDML ice core. Nine traced horizons span ages from 4.8 to 91 thousand years across roughly 450,000 km². The published horizons include uncertainty estimates. Distinguish a confident geometric pick from a well-constrained age.

通过 EDML 冰芯对多套雷达系统的剖面定年，在约 45 万平方千米内追踪九条反射层，年龄范围为距今 4,800 至 91,000 年。配套数据给出了不确定性。评价时要分开考察反射层位置是否准确和层位年龄是否可靠。

[Reading note](../papers/02-englacial-layers/2025-edml-chronology.md)  /  [Paper](https://doi.org/10.5194/tc-19-1153-2025) · [Data](https://doi.pangaea.de/10.1594/PANGAEA.973266)

## Ice–bed interface mapping / 冰底界面制图

### An Automatic Frequency–Spatial Deep Learning Framework for Continuous Ice–Bed Interface Extraction From Ice-Penetrating Radar Data

**Qian Ma, Tong Hao, Wenhao Luo, Juergen Oberst, Tiantian Feng, Kenichi Matsuoka, Jiaying Zhou, Chen Lv** · 2027

*IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing 20, 896–910* · 2027 issue · Airborne ice-penetrating radar

Ma and colleagues address continuous ice–bed picking by combining frequency information with the spatial structure of radar echoes along a profile. The publisher has assigned this article to volume 20, pages 896–910, with a 2027 issue year. The DOI record was created in 2026. The profile shown on this site uses picks stored with the observations.

Ma 等联合利用回波频率信息和沿测线的空间结构，提取连续的冰底界面。出版记录为 2027 年第 20 卷第 896–910 页，DOI 登记于 2026 年。本站案例中的拾取线取自雷达文件，不能据此评价模型性能。

[Reading note](../papers/03-ice-bed/2027-frequency-spatial-picking.md)  /  [Paper](https://doi.org/10.1109/jstars.2026.3737083)

### ICIBS: Increasing the Context for Ice Boundary Segmentation

**Marcel Dreier, Dakota Pyles, Nora Gourmelon, Moritz Koch, Fei Wu, Thorsten Seehaus, Matthias Braun, Andreas Maier, Vincent Christlein** · 2026

*arXiv preprint* · Preprint · West Antarctica & Antarctic Peninsula

ICIBS expands the along-track context for ice boundary segmentation and tests the contribution of geographical information using IceAnatomy data. The regional holdout and standard split use different training designs. Do not interpret their error difference as an isolated effect of geography.

ICIBS 扩大沿测线的上下文范围，并利用 IceAnatomy 数据检验地理信息对界面分割的贡献。分区留出实验和标准划分的训练设计不同，不能把误差差异全部归因于地理位置。

[Reading note](../papers/03-ice-bed/2026-icibs.md)  /  [Preprint](https://arxiv.org/abs/2610.27912) · [Code](https://github.com/ki7077/ICIBS)

### Improved subglacial boundary conditions near Dome C, Antarctica, through rigorous integration of multi-campaign radar data and an ensemble stochastic simulation approach

**Calvin Shackleton, Kenichi Matsuoka, Brett Fraysher, Joohan Lee, Jørgen Dall, Allain Rapadas, Prasad Gogineni, Drew Taylor, Hyeon Tae Ju, Changhyun Chung, Anders Kusk** · 2026

*The Cryosphere 20, 6477–6500* · Journal article · Dome C

Cross-checked radar thickness measurements from several campaigns support an ensemble of 500 m bed elevation and thickness grids near Dome C. Predicted outflow from Lake Concordia still depends on the bed realization. The ensemble exposes uncertainty that one interpolated surface would hide.

研究团队交叉核验多次航测的雷达冰厚，生成了冰穹 C 附近网格间距为 500 m 的冰厚与床面高程集合。不同床面实现下，康科迪亚湖的出流方向仍有差异。使用单一地形表面会掩盖这部分不确定性。

[Reading note](../papers/03-ice-bed/2026-dome-c-ensemble.md)  /  [Paper](https://doi.org/10.5194/tc-20-6477-2026) · [Data (grids)](https://doi.org/10.21334/NPOLAR.2026.D05BFE78) · [Data (flights)](https://doi.org/10.22663/KOPRI-KPDC-00003141) · [Code](https://github.com/calvinshackleton/DomeC-BedElevation)

## Basal structures & materials / 冰底结构与物质

### Radiometric characterization of Antarctic subglacial lake floor reflections

**Briar Conger, Jamin Greenbaum, Dustin M. Schroeder, Emma J. MacKie, Riley Culberg** · 2026

*Journal of Glaciology 72, e113* · Journal article · Antarctic subglacial lakes

On historical 60 MHz radar film, the authors identify secondary reflections from the floors of eight subglacial lakes. The first and second returns correspond to different interfaces. Propagation losses and system clutter can obscure a second return. Its absence alone cannot rule out water.

研究人员在历史 60 MHz 雷达胶片中识别出八座冰下湖的湖底次级反射。第一道反射来自冰水界面，较晚到达的回波可能来自湖底。传播损耗和系统杂波都可能掩盖第二道回波。仅凭缺少次级反射不能排除水体。

[Reading note](../papers/04-basal-environments/2026-lake-floor-radiometry.md)  /  [Paper](https://doi.org/10.1017/jog.2026.10212) · [Data](https://www.radarfilm.studio/)

### Physics-Driven Semi-Supervised Classification of Earth’s Polar Basal Ice Interfaces in VHF Radar Sounder Data

**Sanchari Thakur, Lorenzo Bruzzone** · 2026

*IEEE Transactions on Geoscience and Remote Sensing 64, 4302822* · Journal article · Simulated VHF profiles

Physically motivated features and a small labelled subset initialize a mixture model for ice over rock, fresh water or ocean. The trained classifier is then applied to Greenland simulations. All spaceborne radargrams here are simulated. The reported transfer should be evaluated separately on measurements.

使用具有物理意义的特征和少量标注初始化混合模型，区分冰岩、冰与淡水、冰与海水三类界面，并迁移至格陵兰模拟数据。结果来自模拟的星载雷达剖面。真实观测上的跨区域效果仍需独立检验。

[Reading note](../papers/04-basal-environments/2026-vhf-simulations.md)  /  [Paper](https://doi.org/10.1109/tgrs.2026.3716332)

### Basal unit radar characteristics at the southern flank of Dome A, East Antarctica

**Shuai Yan, Duncan A. Young, Donald D. Blankenship, Tyler J. Fudge, Duyi Li, Laura Lindzey, Hunter Reeves, Alejandra Vega-Gonzalez, Shivangini Singh, Megan Kerr, Emily Wilbur, Michelle Koutnik** · 2026

*The Cryosphere 20, 453–465* · Journal article · Southern flank of Dome A

Manual tracing and delay–Doppler analysis of COLDEX flight lines distinguish sharp upper boundaries of basal units from those that fade into the overlying ice. Signal attenuation is a possible reason for disappearing scattering. The review already cites this field study as reference 111.

结合 COLDEX 实测测线的人工追踪与时延–多普勒分析，区分冰底单元上边界突变和向上逐渐消隐两类形态。散射信号消失可能与衰减有关，不能直接推断结构消失。该实测研究已列入综述参考文献 [111]，本次补录到资源库。

[Reading note](../papers/04-basal-environments/2026-dome-a-basal-units.md)  /  [Paper](https://doi.org/10.5194/tc-20-453-2026) · [Data (thickness)](https://doi.org/10.15784/601912) · [Data (scattering)](https://doi.org/10.15784/601972)

## Shared methods & synthesis / 通用方法与综述

### CyCoRS: a self-supervised representation learning method for radar sounder data analysis

**Jordy Dal Corso, Lorenzo Bruzzone** · 2025

*Proceedings of SPIE 13670* · Conference paper · Radar sounder profiles

CyCoRS learns pixel representations without manual labels by enforcing consistency across neighbouring A-scans. The same features support layer tracking and semantic segmentation. This is evidence for feature reuse across two tasks. The published abstract does not establish generalization across Antarctic radar systems.

CyCoRS 利用相邻 A 扫描间的循环一致性，无需人工标注即可学习像素表征，并将同一组特征用于层位追踪和语义分割。这项工作支持跨任务特征复用。公开摘要未给出跨南极雷达系统泛化的验证。

[Reading note](../papers/05-shared-methods/2025-cycors.md)  /  [Paper](https://doi.org/10.1117/12.3069579)

### A Spatially Aware Few-Shot Approach to Classification of Radar Sounder Data

**Milkisa T. Yebasse, Lorenzo Bruzzone** · 2025

*IEEE Transactions on Geoscience and Remote Sensing 63, 5102814* · Journal article · Antarctic MCoRDS

Few-shot classification uses vertical neighbourhoods and sequential context to label radar pixels in new Antarctic surveys with a small support set. The experiments concern different regions observed with MCoRDS. A new radar system would pose a separate test.

利用垂向邻域与序列信息，用少量支持样本对南极新航次的雷达像素分类。实验考察 MCoRDS 在不同区域的数据。面对其他雷达系统时，仍需另行验证。

[Reading note](../papers/05-shared-methods/2025-spatial-few-shot.md)  /  [Paper](https://doi.org/10.1109/tgrs.2025.3546160)

---

The update covers selected papers on Antarctic radar interpretation, with related experiments and benchmarks labelled separately. DOI and publication status were checked against journal records, author repositories or arXiv. The list is selective.
