[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer geometry

# A comparison of automated approaches to extracting englacial-layer geometry from radar data across ice sheets

**Richard Delf, Dustin M. Schroeder, Andrew Curtis, Antonios Giannopoulos, Robert G. Bingham**

*Annals of Glaciology* · 2020 · Further reading · 10.1017/aog.2020.42

[Publisher](https://doi.org/10.1017/aog.2020.42)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-01)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Radar surveys across ice sheets typically measure numerous englacial layers that can often be regarded as isochrones. Such layers are valuable for extrapolating age-depth relationships away from ice-core locations, reconstructing palaeoaccumulation variability, and investigating past ice-sheet dynamics. However, the use of englacial layers in Antarctica has been hampered by underdeveloped techniques for characterising layer continuity and geometry over large distances, with techniques developed independently and little opportunity for inter-comparison of results. In this paper, we present a methodology to assess the performance of automated layer-tracking and layer-dip-estimation algorithms through their ability to propagate a correct age-depth model. We use this to assess isochrone-tracking techniques applied to two test case datasets, selected from CReSIS MCoRDS data over Antarctica from a range of environments including low-dip, continuous layers and layers with terminations. We find that dip-estimation techniques are generally successful in tracking englacial dip but break down in the upper and lower regions of the ice sheet. The results of testing two previously published layer-tracking algorithms show that further development is required to attain a good constraint of age-depth relationships away from dated ice cores. We recommend that auto-tracking techniques focus on improved linking of picked stratigraphy across signal disruptions to enable accurate determination of the Antarctic-wide age-depth structure.

## Conclusion

We have undertaken an intercomparison of three isochrone autotracking and three englacial-dip estimation algorithms which may be used for wider exploration of the englacial radio-stratigraphic structure of the Antarctic Ice Sheet. We have presented a formal procedure for evaluating these approaches relative to a manually-picked reference dataset to give a reliable indication of the benefits and shortcomings of each isochrone tracking technique. Of the automated isochrone trackers tested here, there is only limited success in linking the age-depth profile between two locations along a relatively simple isochrone geometry. Of the three algorithms tested, the ARESELP procedure (Xiong and others, 2018) is best at retrieving substantial lengths of isochrones, yet can be prone to deviations in dip. While the Steger algorithm (Ferro and Bruzzone, 2013) shows a greater uncertainty in propagated ages, it shows an improvement in tracking general dip and a lower error in propagated age profile. Supplementing this approach with more advanced pattern-matching using, for example, neural networks to improve isochrone pick continuity is recommended.

The three different approaches to dip estimation that we tested all performed relatively well on our reference datasets, although all are challenged in the deepest ice and at the near-surface. All have the potential for higher performance by adopting improved data preprocessing, application of tapered windows or thresholding (e.g. Holschuh and others, 2017). Future developments in automated tracking should focus on the ability to automate linking of interpreted isochrones and use a similar approach to age propagation to demonstrate successful implementation. We propose that the methodology developed here, and the two datasets from East Antarctica presented in this study, covering a range of englacial conditions, may be used as a standard validation approach for future algorithm developments.

<!-- end of reading notes -->

## Citation

```text
Richard Delf, Dustin M. Schroeder, Andrew Curtis, Antonios Giannopoulos, Robert G. Bingham (2020). A comparison of automated approaches to extracting englacial-layer geometry from radar data across ice sheets. Annals of Glaciology. https://doi.org/10.1017/aog.2020.42
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
