[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Basal structures & materials](README.md) / Bed wetness

# A Semiautomatic Method for Predicting Subglacial Dry and Wet Zones Through Identifying Dry–Wet Transitions

**Shinan Lang, Mingzhu Yang, Xiangbin Cui, Lin Li, Yiheng Cai, Xiaojun Liu, Jingxue Guo, Bo Sun, Martin Siegert**

*IEEE Transactions on Geoscience and Remote Sensing* · 2022 · Ref. 11 · 10.1109/tgrs.2022.3225628

[Publisher](https://doi.org/10.1109/tgrs.2022.3225628)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-05)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

In the past decades, radio-echo sounding (RES) data have been used to predict basal dry–wet distributions in glaciated regions through manual inspection of the records. Extending such work, we propose a semiautomatic method for predicting such distributions. The method improves previous work in two ways: 1) subglacial water bodies are taken as a reference to correct the thresholds of dry and wet beds’ identification at a regional scale and 2) five distinct features are defined and used to automatically identify the dry–wet transition, allowing a classification model based on a support vector machine. To demonstrate its effectiveness, the method is applied to airborne RES data collected in recent years over Princess Elizabeth Land in East Antarctica. A comparative analysis of the new versus the previous method was carried out in the Ridge B region of East Antarctica and at the Thwaites Glacier region ofWest Antarctica. The results show that the method can obtain more accurate subglacial dry–wet distribution results with larger coverage and has the potential to determine dry–wet transitions at a continental scale if applied to the full set of known Antarctic RES data.

## Conclusion

We have proposed an improved semiautomatic prediction method for obtaining the subglacial dry–wet distribution. Subglacial water bodies were taken as a reference to correct the thresholds of dry and wet identification to solve the problem of the possible errors in the estimation of the echo power loss terms. We proposed to identify DWTZs based on an SVM model combined with the SMOTE+ENN algorithm. Ten transects in the Dome A region were selected to train and test the classification model used to automatically identify DWTZs.

The present method was applied to two transects in the Ridge B region and two transects in the Thwaites Glacier region to evaluate the experimental results and compare them with a previous method for comparison. We showed that our method provided more reasonable subglacial dry–wet distribution than the previous method. Our method is able to provide more accurate results with greater geographic authenticity in obtaining the subglacial dry–wet distribution.

With further development, we will continue to study the methods used to estimate and correct the echo power loss term more accurately, and study the possibility of extracting more appropriate features for the identification of the DWTZ. At the same time, we will also apply this method to different data sets and different regions to further test the robustness and practical application ability of the new method. We are confident that the new method has the potential to define wet and dry beds at a continental scale, irrespective of radar systems and platforms.

<!-- end of reading notes -->

## Citation

```text
Shinan Lang, Mingzhu Yang, Xiangbin Cui, Lin Li, Yiheng Cai, Xiaojun Liu, Jingxue Guo, Bo Sun, Martin Siegert (2022). A Semiautomatic Method for Predicting Subglacial Dry and Wet Zones Through Identifying Dry–Wet Transitions. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2022.3225628
```

---

[Papers (15)](../../papers/04-basal-environments/README.md) ·  [Datasets (6)](../../datasets/04-basal-environments/README.md) ·  [Code (3)](../../code/04-basal-environments/README.md)
