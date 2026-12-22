[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer tracing

# A New Method for Automatically Tracing Englacial Layers from MCoRDS Data in NW Greenland

**Siting Xiong, Jan-Peter Muller, Raquel Carretero**

*Remote Sensing* · 2018 · Further reading · 10.3390/rs10010043

[Publisher](https://doi.org/10.3390/rs10010043)  ·  [Code · ARESELP](https://github.com/xiongsiting/ARESELP)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-04)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Englacial layering reflects ice dynamics within the ice bodies, which improves understanding of ice flow variation, past accumulation rates and vertical flows transferring between the surface and the underlying bedrock. The internal layers can be observed by using Radar Echo Sounding (RES), such as the Multi-channel Coherent Radar Depth Sounder (MCoRDS) used in NASA’s Operation IceBridge (OIB) mission. Since the 1960s, the accumulation of the RES data has prompted the development of automated methods to extract the englacial layers. In this study, we propose a new automated method that combines peak detection methods, namely the CWT-based peak detection or the Automatic Phase Picker (APP), with a Hough Transform (HT) to trace boundaries of englacial layers. For CWT-based peak detection, we test it using two different wavelets. The proposed method is tested with twelve MCoRDS radio echograms, which are acquired south of the Northern Greenland Eemian (NEEM) ice drilling site, where the folding of ice layers was observed. The method is evaluated in comparison to the isochrones that were extracted in an independent study. In comparison, the proposed new automated method can restore more than 70% of the englacial layers. This new automated layer-tracing method is publicly available on github.

## Conclusion

Tracing englacial layers is important for studying ice sheet dynamics yet difficult to achieve with high efficiency and accuracy at the same time. In this work, we propose an automated method that combines a peak detection method (CWT or APP), with an HT-based layer-tracing procedure to trace englacial layers from MCoRDS radio echograms in Greenland. Following the initially traced layers, we also propose a method for connecting discontinuous layer segments and for connecting layers traced from multiple frames of radio echograms. In general, it is difficult to quantitatively assess the effectiveness of the layer tracing algorithm. In our approach, we compare the results to isochrones of the published RRRAG product. This comparison shows that layers traced by the proposed method are comparable to those traced using the phase gradient and manual inspection. Moreover, the proposed method traces layers with much higher densities and restores the layers near the folding areas. In addition, it needs no direct manual assistance, other than the setting of several parameters, and its results show much more detail variation of layers when compared with the RRRAG product in areas of no severe signal loss in the radio echograms. Given a sufficiently large training set, it is likely that machine learning techniques may be applied in future to eliminate the parameter setting stage. The MATLAB package developed for this proposed method is available to the scientific community to try to stimulate further improvements in the future. It is noteworthy that the traced layers are not necessarily directly related to the ice age; thus, in the future, methods of relating ice age to elevation (or depth) can be investigated to apply to these traced layers after matching up ice cores with their dielectric properties. In the future, we plan to adapt this method to trace layers observed in the Martian Polar Layered Deposits (PLDs) by radar sounders, such as the Mars Advanced Radar for Subsurface and Ionosphere Sounding (MARSIS) and SHAllow RADar (SHARAD).

<!-- end of reading notes -->

## Citation

```text
Siting Xiong, Jan-Peter Muller, Raquel Carretero (2018). A New Method for Automatically Tracing Englacial Layers from MCoRDS Data in NW Greenland. Remote Sensing. https://doi.org/10.3390/rs10010043
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
