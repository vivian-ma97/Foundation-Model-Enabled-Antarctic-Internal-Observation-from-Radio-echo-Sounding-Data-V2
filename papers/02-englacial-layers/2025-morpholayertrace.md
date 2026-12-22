[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Annotation

# MorphoLayerTrace (MLT): A Modified Automated Radio-Echo Sounding Englacial Layer-tracing Algorithm for Englacial Layer Annotation in Ice Penetrating Radar Data

**Bayu Adhi Tama, Sanjay Purushotham, Vandana Janeja**

*Proceedings of the 40th ACM/SIGAPP Symposium on Applied Computing* · 2025 · Ref. 90 · 10.1145/3672608.3707935

[Publisher](https://doi.org/10.1145/3672608.3707935)  ·  [Code · MorphoLayerTrace](https://github.com/bayuat/modified-areselp)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-47)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Modeling ice flow is a critical component of sea level rise projections, yet the datasets available to enhance our understanding of large-scale ice dynamics remain limited. Extracting the englacial layer configuration of the Greenland ice sheet offers valuable insights into the age of the ice, which can inform studies of past snow accumulation, glacier sliding, and provide context for modern glacier change. Although these englacial layers have been extensively surveyed using ice-penetrating radar/radio-echo sounding, the resulting radargram imagery, with fine grained ice layers, is often labeled manually or semi-automatically. This is a laborintensive process that hinders integration into glacier models. In this paper, we propose an improved automatic annotation method, MorphoLayerTrace (MLT), building upon the Automated RadioEcho Sounding Englacial Layer-tracing Package (ARESELP). Our approach enhances englacial layer tracing by utilizing peak distance thresholds and morphological image processing to select reliable seed points, significantly improving layer continuity and reducing discontinuities. Our technique is designed to operate effectively on both individual radargram frames and multi-frame sets, enabling better performance over extended distances. We evaluate the method using 100 radargram frames collected across North Greenland, demonstrating its ability to trace more layers and maintain greater continuity compared to previous methods. Furthermore, we introduce novel validation metrics, such as the Layer Proportion Score (LPS) and the Multi-Frame Layer Consistency (MFLC) score, which provide a more robust and ground truth-independent evaluation of annotation quality. Our results show that while the method excels in short-range layer detection over the prior layer tracing methods, further refinement is needed for maintaining long-range continuity across multiple frames, offering a promising direction for future development in automatic englacial layer annotation.

## Conclusion

In this paper, we introduced an improved automatic annotation technique for tracing englacial layers, called MorphoLayerTrace, which builds upon the ARESELP algorithm presented in [24]. The key innovation in our approach lies in refining peak detection, a crucial step in identifying englacial layers within radargrams. Unlike previous methods that rely on peak height thresholds to estimate the real peaks, our approach introduces a peak distance threshold, which selectively identifies prominent peaks based on their distance from neighboring peaks. By omitting peaks that fall within a predetermined distance threshold, our method enhances the accuracy and consistency of layer detection. We also proposed and evaluated three variants of seed point selection algorithms, each with distinct morphological operations, peak sorting procedures, and threshold criteria. Our experiments, conducted on 100 radargrams from CReSIS, demonstrate that the proposed technique improves upon existing methods by better addressing layer discontinuities, which often occur due to weak radar returns. The Multi-Frame Layer Consistency (𝑀𝐹𝐿𝐶) score, a ground truth-independent metric, revealed that our method captures more layers over shorter spans but requires further refinement to maintain long-range layer continuity across multiple frames. Additionally, the Layer Proportion Score (𝐿𝑃𝑆) shows that while our method does not outperform the baseline in terms of internal layer consistency, it still achieves reasonable continuity. These results highlight the potential of our approach to improve englacial layer tracing, offering a more selective and robust strategy for peak detection. However, further work is needed to enhance the algorithm’s performance over long distances and improve computational efficiency. Future directions may include optimizing the peak detection process using faster, memoryefficient techniques [11], as well as integrating machine learning and deep learning techniques to replace the reliance on seed point generation, thus enabling even more scalable and efficient solutions for englacial layer annotation.

<!-- end of reading notes -->

## Citation

```text
Bayu Adhi Tama, Sanjay Purushotham, Vandana Janeja (2025). MorphoLayerTrace (MLT): A Modified Automated Radio-Echo Sounding Englacial Layer-tracing Algorithm for Englacial Layer Annotation in Ice Penetrating Radar Data. Proceedings of the 40th ACM/SIGAPP Symposium on Applied Computing. https://doi.org/10.1145/3672608.3707935
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
