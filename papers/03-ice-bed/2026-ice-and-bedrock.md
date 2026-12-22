[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Ice–bed interface mapping](README.md) / Joint mapping

# Automatically classifying and extracting ice layers and bedrock interfaces from ice-penetrating radar data

**Aobo Zhu, Wenke Zhao, Bangbing Wang, Xiangbin Cui**

*Journal of Applied Geophysics* · 2026 · Ref. 99 · 10.1016/j.jappgeo.2026.106237

[Publisher](https://doi.org/10.1016/j.jappgeo.2026.106237)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-25)

Also relevant to [Englacial layers & internal structures](../../papers/02-englacial-layers/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The internal ice layers and ice-bedrock interfaces are critical indicators for understanding ice sheet evolution, englacial dynamics, and climate change impacts. Ice-penetrating radar (IPR) delivers high-resolution imaging of the englacial structures; however, low contrast of internal ice layers and ambiguous layer boundaries in IPR profiles challenge the concurrent extraction of these features. Traditional amplitude-based methods often struggle to efficiently process large-scale profiles or maintain accuracy under complex stratigraphic conditions. Therefore, we propose a U-Net-based pipeline that integrates IPR instantaneous phase analysis to simultaneously extract ice layers and ice-bedrock interfaces from the IPR data at Dome A, Antarctica. To enhance performance, a discriminator first classifies IPR profiles based on layer roughness differences. To address the scarcity of annotated data, we design a synthetic data generation method using morphological profile analysis and introduce an innovative post-processing operation to enhance the continuity of the extracted layers. Compared with existing methods widely used in layer extraction, such as U2-Net and DeeplabV3+, our results not only maintain high accuracy in identifying deep ice-bedrock interfaces but also improve the detection of low-contrast internal ice layers. The proposed method establishes an IPR-attribute-driven system for the automatic processing of IPR data, improving the interpretation accuracy of complex englacial environments by calibrating with ice core records, and provides a tentative technical reference for analyzing the ice flow patterns of the Antarctic Ice Sheet.

## Conclusion

In the extraction results from field IPR profiles, the automated extraction pipeline based on instantaneous phase profiles demonstrates the ability to amplify the electromagnetic impedance difference and improve the extraction of shallow, continuous ice layers at Dome A (Fig. 9d & 9f). However, false positives persist even after post-processing (Fig. 11j & 11l). This inaccuracy likely stems from two factors: first, while enhancing the visibility of low-contrast layers, relying solely on instantaneous phase analysis amplifies interference signals in deep layers near bedrock interfaces; second, electromagnetic wave attenuation mechanisms (e.g., ice conductivity variations and englacial debris layers) distort phase information at depths exceeding 500 m, introducing pseudo-boundaries near the bedrock. These effects are exacerbated by the synthetic data's inability to fully replicate these specific subsurface physical processes. Thus, developing multi-attribute fusion strategies to better constrain layer extraction in such complex environments will be a primary focus of future research.

The performance of the automated pipeline is rigorously validated against ice core records from Kunlun Station (Tang et al., 2020), where six distinct ice layers are identified (Fig. 11h & 11k). Comparative analysis reveals fundamental limitations in conventional extractions from amplitude profiles: only four layers (two matching ice core records) are identified, likely due to insufficient sensitivity to low-contrast interfaces. In contrast, twelve layers are extracted from the instantaneous phase profiles—six aligned with ice core data and six additional weak reflections. This disparity originates from the phase information's enhanced sensitivity to subtle impedance contrasts at Dome A, which are often indistinguishable in amplitude profiles. These additional weak reflections are therefore interpreted as tentative phase-derived features. Similar conditions also appear near the ice-bedrock interface in the tested profiles. These signals, which are virtually absent in amplitude profiles, exhibit relatively enhanced signal strength in the post-processed extraction results of IPR instantaneous phase profiles (as highlighted in the blue circles of Fig. 11j & 11l). While these results highlight the potential efficacy of phase-based extraction in complex englacial environments like Dome A, we present these deep detections as tentative candidate reflectors and unvalidated hypotheses, acknowledging that signal distortion near the bedrock remains a significant factor necessitating future independent validation.

For a long time, the effective extraction of internal ice layers from massive IPR data collected at Dome A has been a critical constraint on the high-precision reconstruction of the englacial environment. In this work, we propose an enhanced method to automatically classify profiles and extract ice layers and ice-bedrock interfaces by integrating instantaneous phase analysis with U-Net. Furthermore, the synthetic method employed for generating IPR profiles has demonstrated effectiveness in this study for overcoming the scarcity of annotated data. To accurately extract the low-contrast ice layers at Dome A, we utilized the instantaneous phase attribute, which significantly enhances the contrast of these layers. Compared with other methods and validated against ice core records, the results demonstrate that our method effectively enhances the resolution of low-contrast layer extraction while maintaining the integrity of ice-bedrock interface detection at Dome A. The proposed method provides a high-resolution candidate framework for the imaging of complex englacial environments at Dome A, serving as a tentative technical reference for palaeoclimate reconstruction and ice flow modeling when combined with ice core records.

<!-- end of reading notes -->

## Citation

```text
Aobo Zhu, Wenke Zhao, Bangbing Wang, Xiangbin Cui (2026). Automatically classifying and extracting ice layers and bedrock interfaces from ice-penetrating radar data. Journal of Applied Geophysics. https://doi.org/10.1016/j.jappgeo.2026.106237
```

---

[Papers (14)](../../papers/03-ice-bed/README.md) ·  [Datasets (6)](../../datasets/03-ice-bed/README.md) ·  [Code (6)](../../code/03-ice-bed/README.md)
