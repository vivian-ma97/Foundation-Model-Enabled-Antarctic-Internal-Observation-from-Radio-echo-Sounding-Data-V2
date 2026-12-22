[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Basal structures & materials](README.md) / Bed wetness

# Signal similarity-informed generative adversarial network for prediction of basal wetness conditions in Antarctica: a case study in the AGAP region

**Qian Ma, Tong Hao, Wenhao Luo, Tiantian Feng, Kenichi Matsuoka, Chen Lv, Jiaying Zhou**

*Philosophical Transactions of the Royal Society A: Mathematical, Physical and Engineering Sciences* · 2026 · Ref. 4 · 10.1098/rsta.2025.0088

[Publisher](https://doi.org/10.1098/rsta.2025.0088)  ·  [Code · SSIGAN](https://github.com/vivian-ma97/SSIGAN)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-61)

Also relevant to [Shared methods & synthesis](../../papers/05-shared-methods/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Identifying basal wetness conditions beneath the Antarctic ice sheet is essential for understanding subglacial hydrology, basal traction and long-term ice dynamics. However, conventional reflectivity–wetness analysis methods face significant challenges, such as the reliance on inconsistent reflectivity thresholds and manually labelled training datasets. In this contribution, we propose a signal similarity-informed generative adversarial network (SSIGAN), an unsupervised anomaly detection framework, to predict and analyse the basal wetness conditions using focused radio-echo sounding data. Taking the AGAP region as a case study, the method reformulates the wetness classification as an anomaly detection problem, removing the need for labelled data. It extracts radar waveform similarity features to generate an anomaly score (⁠ R1), which is combined with an inverted geometrically corrected and normalized bed return power score (⁠ R2) to form a wetness score (R3) that enhances the classification separability. Validations are conducted through spatial comparison with existing inventoried subglacial lakes and consistency analysis at radar intersection zones. The results demonstrate that this method can reliably distinguish the transition between wet and dry basal interfaces, highlighting its potential for continental-wide mapping of basal wetness in Antarctica.

This article is part of the Theo Murphy meeting issue ‘Next generation ice-sheet bed measurements’.

## Conclusion

In this study, we propose an unsupervised classification framework, termed the SSIGAN, for the prediction of basal wetness conditions. Its performance is examined in the AGAP in East Antarctica. The core novelty of SSIGAN lies in the integration of GAN-based waveform anomaly detection with the inverted and normalized CBRP, enabling the construction of a composite wetness score. The proposed SSIGAN architecture incorporates a similarity analysis module and cosine-similarity loss in the generator to enhance waveform synthesis. The discriminator evaluates the deviation between observed and generated signals, producing an anomaly-based score. This design facilitates robust discrimination and smooth transition from wet to dry basal conditions, representing a step forward from the current binary prediction of wet versus dry beds. We have validated the method across multiple survey transects and 60 crossover zones in the AGAP region. The composite index consistently outperforms either single metric in terms of spatial consistency and crossover stability. Our framework demonstrates robust prediction performance under both wet and dry basal conditions, accurately identifying inventoried subglacial lakes and transitional wet areas, while also improving discrimination of dry regions. This enables a more continuous characterization of basal wetness variability. The source code is available at https://github.com/vivian-ma97/SSIGAN.

<!-- end of reading notes -->

## Citation

```text
Qian Ma, Tong Hao, Wenhao Luo, Tiantian Feng, Kenichi Matsuoka, Chen Lv, Jiaying Zhou (2026). Signal similarity-informed generative adversarial network for prediction of basal wetness conditions in Antarctica: a case study in the AGAP region. Philosophical Transactions of the Royal Society A: Mathematical, Physical and Engineering Sciences. https://doi.org/10.1098/rsta.2025.0088
```

---

[Papers (15)](../../papers/04-basal-environments/README.md) ·  [Datasets (6)](../../datasets/04-basal-environments/README.md) ·  [Code (3)](../../code/04-basal-environments/README.md)
