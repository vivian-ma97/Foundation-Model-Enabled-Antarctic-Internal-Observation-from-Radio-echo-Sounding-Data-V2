[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Basal structures & materials](README.md) / Lake detection

# An Automatic Method for Subglacial Lake Detection in Ice Sheet Radar Sounder Data

**Ana-Maria Ilisei, Mahdi Khodadadzadeh, Adamo Ferro, Lorenzo Bruzzone**

*IEEE Transactions on Geoscience and Remote Sensing* · 2019 · Ref. 3 · 10.1109/tgrs.2018.2882911

[Publisher](https://doi.org/10.1109/tgrs.2018.2882911)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-15)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

During the past decades, radar sounder (RS) instruments have been effectively used to detect subglacial lakes (SLs). SLs appear as flat, smooth, and bright reflectors in RS radargrams. The visual interpretation has been the main approach to SL detection in radargrams. However, this approach is subjective and inappropriate for processing large amounts of radargrams. While the analysis of RS data for understanding the subglacial hydrology has recently received increased attention, the literature on the development of automatic methods specifically designed for SL detection is still limited. In order to fill this gap, in this paper, we propose a novel automatic technique for SL detection. The technique is made up of two steps: 1) feature extraction and 2) automatic detection. In the first step, we define and extract three families of features for discriminating between the lake and nonlake radar reflections. The features model locally the basal topography, the shape of the basal reflected waveforms, and the statistical properties of the basal signal. In the second step, we provide the features as input to a support vector machine classifier to perform the automatic SL detection. The proposed technique has been applied to radargrams acquired over two large regions in East Antarctica and Siple Coast. The obtained results, which are validated both quantitatively and qualitatively, confirm the robustness of the features and their capabilities to effectively characterize SLs.Moreover, they prove the potentiality of the method to process large amounts of radargrams and update the current SL inventory.

## Conclusion

In this paper, we presented an automatic technique for SL detection in RS data. The main novelty of the method is the use of a pattern recognition approach based on machine learning to SL detection. As an advantage with respect to existing methods, this approach requires less human interaction, thus resulting in more objectivity and efficiency, enabling its application to large RS data sets. The technique is made up of two main steps. In the first step, features for characterizing the basal interface and discriminating SLs from nonlake interfaces are extracted. In order to capture the peculiarities of the SLs, the feature extraction is performed locally on consecutive basal waveforms. In particular, the features model locally: 1) the basal topographic variability; 2) the shape of the reflected basal radar waveforms; and 3) the statistical distribution of the reflected radar signal. In the second step of the technique, the features are given as input to an automatic classifier based on the SVM to perform the SL detection and estimate the probability of SL presence. Remarkably, the method depends on four parameters only, i.e., the alongtrack and range dimensions of the basal sequences (Nx and Ny , respectively) and the two parameters of the SVM (penalty error term and width of the RBF kernel). The first two depend on the expected minimum SL extent, the discrimination capabilities of the features, and the main lobe width of the lake reflected waveforms. The other two are estimated using a standard cross-validation procedure.

We applied the method to two different data sets acquired by MCoRDS in Antarctica in LD and SC regions. Of all the inventoried lakes in the surveyed regions, we validated the presence of four SLs, i.e., lake 71, lake 73, lake 101, and lake Vostok, all clearly visible in the LD data set. Samples from these lake interfaces and from other nonlake interfaces were used as reference data for training and testing the classifier. The qualitative analysis of the behavior of the extracted features on the reference data confirms the theoretical expectations, thus pointing out both their effectiveness in characterizing SLs and their robustness to subglacial attenuation effects.

The performance of the SVM for the automatic SL detection has been validated both quantitatively and qualitatively. By training the SVM with at least one-quarter of the available reference samples, we obtained a classification performance greater than ≈97% according to four different metrics. These results are satisfactory and confirm the validity of the proposed approach. More importantly, they also suggest the effectiveness of the method in the glaciological context, i.e., for detecting other potential SLs and update the current SL inventory. Indeed, along the investigated RS flightline, besides the locations of the reference lakes, the method provided several locations with high probability of SL presence. The output of the method at these locations has been validated qualitatively with two approaches: 1) by visually analyzing the basal reflections in radargrams and 2) by verifying the hydraulic flatness condition. Both these approaches are in agreement with the output of the proposed method. Moreover, the method provided a high probability of SL presence at the locations of lakes 174, 57, and 106, which were not used in the training phase, thus further proving the effectiveness of the method. Interestingly, although the SVM has been trained with LD samples only, it provided reliable results also on the SC samples. In particular, near the C1 tributary of the Kamb Ice Stream, where a recent work claimed the presence of subglacial water bodies [24], the method provided several locations with a high probability of lake presence. A final remark regards the additional information embedded in the probabilistic output provided by the proposed method. Indeed, the method objectively assigns a probability of SL detection to each sample of the basal interface. This enables experts to easily retrieve locations of interest with high probability of SL presence to focus further dedicated analyses.

The obtained results suggest that the method can be an efficient processing tool for the analysis and systematic detection of SLs in large amounts of RS data. Thus, the method can support the glaciological community to: 1) confirm the presence of inventoried SLs in the analyzed data sets; 2) update the SL inventory from available and upcoming RS surveys; 3) renew previous estimates on the spatial distribution of SLs, their impact on ice sheet dynamics, and the probability of microbial subglacial habitats.

As further developments, we aim to study the possibility of extracting other features for basal interface characterization, e.g., specularity content [23]. Moreover, we aim to further validate and test the generalization capabilities of the proposed method by training and testing the classifier with data acquired in other regions in both Antarctica and Greenland.

<!-- end of reading notes -->

## Citation

```text
Ana-Maria Ilisei, Mahdi Khodadadzadeh, Adamo Ferro, Lorenzo Bruzzone (2019). An Automatic Method for Subglacial Lake Detection in Ice Sheet Radar Sounder Data. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2018.2882911
```

---

[Papers (15)](../../papers/04-basal-environments/README.md) ·  [Datasets (6)](../../datasets/04-basal-environments/README.md) ·  [Code (3)](../../code/04-basal-environments/README.md)
