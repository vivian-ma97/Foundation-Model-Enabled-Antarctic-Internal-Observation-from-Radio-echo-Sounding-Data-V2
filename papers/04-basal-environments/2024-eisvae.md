[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Basal structures & materials](README.md) / Lake detection

# Deep clustering in subglacial radar reflectance reveals subglacial lakes

**Sheng Dong, Lei Fu, Xueyuan Tang, Zefeng Li, Xiaofei Chen**

*The Cryosphere* · 2024 · Ref. 106 · 10.5194/tc-18-1241-2024

[Publisher](https://doi.org/10.5194/tc-18-1241-2024)  ·  [Code · EisVAE](https://github.com/Dongsh/EisVAE)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-28)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Ice-penetrating radar (IPR) imaging is a valuable tool for observing the internal structure and bottom of ice sheets. Subglacial water bodies, also known as subglacial lakes, generally appear as distinct, bright, flat, and continuous reflections in IPR images. In this study, we use available IPR images from the Gamburtsev Subglacial Mountains to extract one-dimensional reflector waveform features of the ice–bedrock interface. We apply a deep-learning method to reduce the dimension of the reflector features. An unsupervised clustering method is then used to separate different types of reflector features, including a reflector type corresponding to subglacial lakes. The derived clustering labels are then used to detect features of subglacial lakes in IPR images. Using this method, we compare the new detections with a known-lakes inventory. The results indicate that this new method identified additional subglacial lakes that were not previously detected, and some previously known lakes are found to correspond to other reflector clusters. This method can offer automatic detections of subglacial lakes and provide new insight for subglacial studies.

## Conclusion

We established a workflow utilizing deep clustering for the detection of subglacial lakes in the Gamburtsev Subglacial Mountains region. Based on the IPR data from the CReSIS database, we constructed a comprehensive dataset of ice bottom reflection signals. With this dataset, we trained the VAE to reconstruct the reflection features and encode them into the latent space. With the subsequent K-means clustering within the encoded features in latent space, we separated the reflector features potentially corresponding to subglacial lakes. By considering the relationship between the peak reflection power and ice thickness, we filtered subglacial lake candidates in this region. Compared with existing inventories, our method can effectively detect features of subglacial lakes and extract more smaller subglacial lakes. This method has potential applications in expanding the subglacial lake inventory and interpreting other subglacial conditions.

<!-- end of reading notes -->

## Citation

```text
Sheng Dong, Lei Fu, Xueyuan Tang, Zefeng Li, Xiaofei Chen (2024). Deep clustering in subglacial radar reflectance reveals subglacial lakes. The Cryosphere. https://doi.org/10.5194/tc-18-1241-2024
```

---

[Papers (15)](../../papers/04-basal-environments/README.md) ·  [Datasets (6)](../../datasets/04-basal-environments/README.md) ·  [Code (3)](../../code/04-basal-environments/README.md)
