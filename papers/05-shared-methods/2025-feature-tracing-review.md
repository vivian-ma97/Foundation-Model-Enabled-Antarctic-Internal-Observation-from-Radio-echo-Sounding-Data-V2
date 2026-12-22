[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Review

# Review article: Feature tracing in radio-echo sounding products of terrestrial ice sheets and planetary bodies

**Hameed Moqadam, Olaf Eisen**

*The Cryosphere* · 2025 · Ref. 74 · 10.5194/tc-19-2159-2025

[Publisher](https://doi.org/10.5194/tc-19-2159-2025)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-54)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

This paper aims to inform researchers and practitioners in radioglaciology about current and future trends in mapping the englacial stratigraphy of ice sheets. Radio-echo sounding (RES) is a useful technique for measuring the subsurface properties of ice sheets and glaciers. One of the most important and unique outcomes is the mapping of ice sheets' englacial layer stratigraphy, mainly consisting of isochronous reflection horizons. Mapping those is still a labor-intensive task. This review provides an overview of state-of-the-art (semi-)automated methods for identifying ice surface, basal, and internal reflection horizons from radargrams in radioglaciology. Methods for segmenting (and detecting) different regions of radargrams are also included due to their data and methodological similarity to methods tracing internal reflection horizons. We discuss a variety of methods which have been developed or applied to RES data over the last few decades, including image processing, statistical techniques, and deep learning approaches. For each approach, we briefly summarize their procedures, challenges, and potential applications. Despite major advances, we conclude that gaps remain in effectively mapping internal reflection horizons in an automated way but with deep learning representing a potential advancement.

## Conclusion

This review aims to provide a contemporary overview of advancements in mapping the internal structure of ice sheets over the past 2 decades. While each of the investigations and developed algorithms presented in this review has contributed to expanding comprehension of mapping the internal structure of ice sheets, the rising incidence of inconclusive and partial results across a number of datasets calls for a thorough and all-encompassing approach for evaluating the methodologies and findings. We assessed the employed methodologies and proposed techniques and outcomes and delineated emerging trends and prospective trajectories for future research.

Due to the vastness of the Antarctic ice sheet, there are still many data that have not yet been adequately or sufficiently analyzed. Moreover, a comprehensive mapped englacial stratigraphy of the Greenland ice sheet, though major stratigraphy is available from manual tracing (MacGregor et al., 2015), and a stratigraphy of mountain glaciers are still points of interest as well. Therefore, the need for a fully automated IRH tracing tool is more than evident. Using such methods, we could increase our knowledge of the age–depth relationship from ice-core sites, which are point measurements, to larger spatial scales and even synchronize age–depth relationships between ice-core sites in much more detail than is currently feasible (e.g., Lilien et al., 2021) and have a complete picture for larger areas between drill sites. An automated method also facilitates imaging regions of past ice-dynamic changes and varying environmental conditions. This would greatly contribute to our understanding of ice sheets' and glaciers' presently visible englacial structure.

We observe that DL-based methods have taken the lead in solving the IRH tracing task in the past couple of years. This can be related to the rapid advances and increasing capabilities that the DL field has been experiencing. Nevertheless, interpreting radargrams poses significant challenges, even for experienced human operators. Radargrams are often noisy and contain a multitude of closely packed features. This complexity arises from their representation over vast depth and length scales, in particular with respect to the radar wavelengths, spanning up to several kilometers vertically and hundreds of kilometers in the flight direction. Consequently, given the broad range of conditions covered by the radar, imaged features and IRHs within radargrams can appear to be discontinuous, merge with each other, or be inadequately represented. These complexities make it difficult for both humans and algorithms to accurately annotate and determine the fate of IRHs and the ice–base boundary. The data acquired by radar systems and the presentation of radargrams have not changed for the past couple of decades. Although system resolution, the signal-to-noise ratio, and signal penetration depth have increased, the visualization of IRHs has not changed considerably. Current research on mapping englacial stratigraphy continues to grapple with the complexity of the task, focusing on fundamental challenges rather than solely refining existing algorithms and methodologies.

The described challenges for automated tracing methods to work properly could be facilitated by establishing a complete pipeline for tracing IRHs, which was trained on a benchmark dataset. Such a dataset would provide the advantage of allowing a more objective, quantifiable, and hence rigorous comparison among different approaches. It has been discussed that performing comparison among different segmentation and edge detection methods would not be a valid comparison since results could depend on the specific criteria of implementation (Kaspersen et al., 2001). Rather, method evaluation on the same dataset would be a valid and quantitative comparison. Since producing datasets such as that shown in Fig. 8 (Moqadam and Eisen, 2024) is quite cumbersome, synthetic datasets that represent the complex features and possibilities of phenomena within radargrams could be the way to go. In addition to complete labeling efforts applied to measured datasets, synthetic approaches can provide progress towards an intermediate solution. There have been a number of synthetic datasets so far (Rahnemoonfar et al., 2019; Dong et al., 2022), but they have not yet been widely considered and used by the community. However, synthetic datasets cannot replace actual radargrams because they lack characteristics of real radar systems such as noise, IRH discontinuities, and merging, to name only a few. Nevertheless, since such obstructions are a matter of resources, it is highly probable that methods capable of automatically tracing IRHs will be developed in the near future.

<!-- end of reading notes -->

## Citation

```text
Hameed Moqadam, Olaf Eisen (2025). Review article: Feature tracing in radio-echo sounding products of terrestrial ice sheets and planetary bodies. The Cryosphere. https://doi.org/10.5194/tc-19-2159-2025
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
