[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Segmentation

# A Deep Learning Architecture for Semantic Segmentation of Radar Sounder Data

**Elena Donini, Francesca Bovolo, Lorenzo Bruzzone**

*IEEE Transactions on Geoscience and Remote Sensing* · 2022 · Further reading · 10.1109/tgrs.2021.3125773

[Publisher](https://doi.org/10.1109/tgrs.2021.3125773)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-02)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

During the last decades, radar sounders provided direct measurements (radargrams) of the Earth’s polar caps’ subsurface. Radargrams are of critical importance for a better understanding of glaciologic structures and processes of the ice sheet in the framework of climate change. This article aims to automatically extract information on basal boundary conditions given their substantial relevance for modeling the ice-sheet processes, such as the sliding. We introduce a novel automatic method based on deep learning to detect the basal layer and basal units in radargrams acquired in the inland of icy areas. Radargrams are segmented into englacial layers, bedrock, basal units, and noise-limited regions; the latter includes the echo-free zone (EFZ), thermal noise, and signal perturbation. The network is a U-Net with attention gates and the Atrous Spatial Pyramid Pooling (ASPP) module that automatically extract semantically meaningful features at different scales. Experimental results on two datasets acquired in north Greenland and west Antarctica by the Multichannel Coherent Radar Depth Sounder (MCoRDS3) indicate a high overall segmentation accuracy. The accuracy of basal ice and signal perturbation detection is high, and that of the other classes is comparable with the literature techniques based on handcrafted features. The results show the effectiveness of the proposed method in automatically extracting semantically meaningful features to segment radargrams and map the basal layer and basal units.

## Conclusion

We proposed a fully automatic method for detecting the basal layer and the basal units in airborne inland radargrams that segments radargrams into four classes: 1) englacial layering; 2)basal ice; 3) bedrock; and 4) noise-limited regions, including the EFZ, thermal noise, and signal perturbation. We proposed to use a U-Net with embedded AGs and the ASPP module to extract relevant features for segmenting radargrams. The AGs filter irrelevant features to focus the network on critical areas of the radargrams. The ASPP module extracts features with different receptive fields, improving the identification of targets of different dimensions and scales, such as the basal ice, the ice layers, and the bedrock. The network weights are initialized with pretraining for better handling the properties of the radar signal. Next, the attention U-Net is trained to extract features for labeling. Finally, morphological filters are refined the predicted labels. The method is tested on two datasets of radargrams acquired in Greenland and Antarctica, where the basal layer and basal units are visible. We applied the method to vertical strides of the radargram (patches) to capture the global context and the classes’ vertical spatial distribution. The proposed method requires the availability of a labeled dataset training set that was manually generated for this work. The results prove that the method can assign semantically accurate labels, and each method element had the expected improvements. The proposed method demonstrated the ability to identify the defined basal ice and signal perturbation classes with high accuracy. The other classes, i.e., the englacial layers, the bedrock, the EFZ, and the thermal noise, are segmented with a high accuracy that is comparable to the literature methods without requiring the feature extraction design procedure. As the technique does not use handcrafted features, it is adaptable to analyze data acquired in different scenarios, such as coastal areas that are characterized by floating ice, marine and meteoric ice, and the grounding areas.

<!-- end of reading notes -->

## Citation

```text
Elena Donini, Francesca Bovolo, Lorenzo Bruzzone (2022). A Deep Learning Architecture for Semantic Segmentation of Radar Sounder Data. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2021.3125773
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
