[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Basal structures & materials](README.md) / Lake detection

# Automated Prediction of Gamburtsev Subglacial Lakes in East Antarctica With Optimized Stacking Ensemble Learning

**Qian Ma, Tong Hao, Tiantian Feng, Gang Qiao, Asoke K. Nandi, Chen Lv**

*IEEE Transactions on Geoscience and Remote Sensing* · 2025 · Ref. 107 · 10.1109/tgrs.2025.3587133

[Publisher](https://doi.org/10.1109/tgrs.2025.3587133)  ·  [Code · ABC-Stacking](https://github.com/vivian-ma97/ABC-Stacking-for-Subglacial-Lakes)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-20)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The development in machine learning (ML) technology has brought new horizons for the prediction of subglacial lakes (SLs) using radio-echo sounding (RES) data, offering fresh perspectives toward the automated identification of SLs. Nonetheless, the inherent data imbalance across various classes within the dataset presents significant analytical challenges. To address this limitation, the artificial bee colony (ABC) optimization algorithm is introduced to automatically predict SLs in Gamburtsev Province in East Antarctica, using an optimized stacking ensemble learning approach. The proposed method predicts SLs by using five representative features selected through importance and correlation analyses of eight features derived from RES data. The experimental outcomes demonstrate the superiority of this method in overcoming the significant imbalance of RES data, successfully identifying known lakes in the validation dataset. Furthermore, this study summarizes an inventory of SLs across the Gamburtsev subglacial mountains in East Antarctica, and a total of 55 new candidate SLs with lengths ranging from 108 to 38 130 m have been predicted using our novel method. The source code is publicly available at https://github.com/vivian-ma97/ABC-Stacking-for-Subglacial-Lakes

## Conclusion

In this study, we proposed an automated method for predicting SLs. The novelty of this approach lies in addressing the inherent imbalance issue in RES data using an ABC-assisted stacking ensemble learning method, which aids in selecting the optimum classifier combination. We implemented the proposed method in the AGAP region of East Antarctica, conducting a comprehensive analysis that includes both quantitative and qualitative assessments. It is found that the performance of the proposed SLs prediction method is much more stable than the traditional models, as the imbalance between positive and negative samples increases. Another advantage of our method is its prediction capability at the A-scope level with the highest possible along-track resolution, demonstrating its adaptability and precision across various SL sizes, including the ability to predict small SLs. Finally, we generated an updated SL inventory for the AGAP region, predicting a total of 55 new candidate SLs with lengths ranging from 108 to 38 130 m. The spatial and temporal distribution of these new SLs and their potential hydraulic connections present an intriguing direction for future research. We also plan to further investigate the impact of basal roughness on radar reflection signals and explore how significant changes in RES data are commonly associated with changes in bedrock wetness [44], [45]. It is worth investigating the temperature-dependent variations in the permittivity of the same material, as well as the relationship between the dielectric permittivity of materials and their moisture content. In addition, we will incorporate seismology or other geophysical data to more accurately assess the existence of SLs [60], [61].

<!-- end of reading notes -->

## Citation

```text
Qian Ma, Tong Hao, Tiantian Feng, Gang Qiao, Asoke K. Nandi, Chen Lv (2025). Automated Prediction of Gamburtsev Subglacial Lakes in East Antarctica With Optimized Stacking Ensemble Learning. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2025.3587133
```

---

[Papers (15)](../../papers/04-basal-environments/README.md) ·  [Datasets (6)](../../datasets/04-basal-environments/README.md) ·  [Code (3)](../../code/04-basal-environments/README.md)
