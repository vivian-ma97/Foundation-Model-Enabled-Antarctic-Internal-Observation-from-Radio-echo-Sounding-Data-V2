[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Horizon tracing

# Going Deeper With Deep Learning: Automatically Tracing Internal Reflection Horizons in Ice Sheets—Methodology and Benchmark Data Set

**Hameed Moqadam, Daniel Steinhage, Adalbert Wilhelm, Olaf Eisen**

*Journal of Geophysical Research: Machine Learning and Computation* · 2025 · Ref. 89 · 10.1029/2024jh000493

[Publisher](https://doi.org/10.1029/2024jh000493)  ·  [Data · IRHMapNet patches](https://zenodo.org/records/13985741)  ·  [Code · IRHMapNet](https://github.com/Ham-Moqadam/IRHMapNet)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-38)

Also relevant to [Shared methods & synthesis](../../papers/05-shared-methods/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Mapping the internal stratigraphy of ice sheets serves a variety of glaciological applications, from the study of past ice flows to current distribution of surface mass balance and melting to contemporary ice dynamics, all of which are crucial for improving future projections of sea level rise. The method of choice for investigating the internal structure of ice sheets is radio-echo sounding (RES). Mapping englacial stratigraphy has been carried out so far mostly by time-consuming manual or semi-automatic methods. Although reliable, such approaches are not feasible for comprehensive analysis of the wealth of data available. Therefore, (semi-)automatic mapping of the internal stratigraphy from RES radargrams has been a field of interest for about two decades. Here, our goal is to present a complete pipeline for automatic tracing of internal reflection horizons (IRH) of intermediate to large depths in the ice sheet from radargrams using deep learning. We introduce IRHMapNet, which is a deep learning framework that uses a U-Net-based architecture to trace IRHs, based on airborne RES data with preprocessing steps such as noise removal and data augmentation, and postprocessing techniques such as morphological filtering and skeletonization. We use a combination of manually fully-traced radargrams, results of image processing and thresholding method, and layer slope inference for training U-Net architectures. We evaluate the successful performance of our approach, also for deep and extended IRH analysis, using a variety of metrics and discuss remaining progress and persistent shortcomings of machine learning approaches. The results of our experiments demonstrate that IRHMapNet successfully achieves the objective with specific architecture and data sets.

## Conclusion

In this study, we presented an approach for automatically mapping internal reflection horizons of intermediate to large depths in the ice sheet using deep learning methods. We prepared a training and test data set in which a large number of IRHs were mapped using different techniques. By utilizing several deep learning models, extensive hyperparameter tuning, postprocessing, and both conventional and tailored evaluation metrics, we achieved notable results in terms of accuracy, computational efficiency, and resource usage, particularly time, in comparison to other available methods and manual tracing by experts.

Despite the promising performance, conventional metrics proved insufficient for fully capturing the complexities of englacial architecture. To address this, we introduced MVD as a domain-specific metric to quantify vertical misalignment. While mathematical equation demonstrated good alignment in areas where both ground truth and prediction were present, mathematical equation revealed major mismatch in regions where either the ground truth or prediction were missing. These discrepancies highlight the need for metrics tailored to the unique nature of IRH tracing. In addition to these limitations, we also addressed the challenge of discontinuity, particularly caused by noise, which becomes more prominent in deeper layers of ice.

The challenges of tracing deeper IRHs, especially in areas with steep features or complex dynamics (e.g., shear margins), remain significant. Although incorporating additional constraints, such as bedrock topography, surface mass balance, or surface velocities, could improve performance in specific regions, for example, where stratigraphy follows bedrock topography, these constraints would not consistently be effective. Nevertheless, integrating physical constraints based on more complex ice-dynamic models, though case-specific, could bridge the gap between computational efficiency and geophysical accuracy, potentially complementing inverse approaches (Sutter et al., 2021). Further research is necessary to improve the robustness of automatic IRH tracing methods.

Machine learning has become the preferred approach for developing automatic IRH tracing algorithms for mapping englacial stratigraphy, surpassing traditional image processing methods Moqadam and Eisen (2024b). The performance of supervised machine learning methods is heavily dependent on the training data, which remains a major limitation for their generalized application. When applied to radargrams from a different radar system, these models require retraining with IRH-labeled data specific to that system, as training on one system's data does not generalize well to another. A logical next step in advancing automatic IRH tracing would involve training models similar to ours on data sets from multiple radar systems, thereby increasing their applicability across diverse RES data. Furthermore, a model such as IRHMapNet, trained on one data set, could serve as a pre-trained model for further adaptation to other radar systems. With the ever-growing computational power available, training times for such models have been decreasing, making them more and more feasible; provided that suitable training data sets are available. Until unsupervised machine learning methods for IRH tracing are developed, it would be valuable for the community to provide larger, more diverse training data sets from various radar systems, with a high number of accurately traced IRHs. As such data sets become more accessible, the challenging task of IRH mapping will become more feasible, ultimately accelerating glaciological analyses.

<!-- end of reading notes -->

## Citation

```text
Hameed Moqadam, Daniel Steinhage, Adalbert Wilhelm, Olaf Eisen (2025). Going Deeper With Deep Learning: Automatically Tracing Internal Reflection Horizons in Ice Sheets—Methodology and Benchmark Data Set. Journal of Geophysical Research: Machine Learning and Computation. https://doi.org/10.1029/2024jh000493
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
