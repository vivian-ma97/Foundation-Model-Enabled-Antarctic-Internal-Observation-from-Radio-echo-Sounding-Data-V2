[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Snow properties

# Machine learning-based dual-parameter inversion for estimating snowpack liquid water content and density using common offset GPR data

**Zohaib Akbar, Yuanjun Jiang, Ryan Webb, Anja Klotzsche, Yuanjia Zhu, Aftab Anwar, Muhammad Mudassar Rehman**

*Science China Earth Sciences* · 2026 · Further reading · 10.1007/s11430-025-1764-7

[Publisher](https://doi.org/10.1007/s11430-025-1764-7)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-46)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Accurate assessment of snowpack volumetric liquid water content and bulk density is essential for understanding snow hydrology, avalanche risk management, and monitoring cryosphere changes. This study presents a novel dual-parameter inversion framework that integrates synthetic electromagnetic modelling, dimensionality reduction, and machine learning algorithms to extract relative permittivity and log-resistivity from ground-penetrating radar (GPR) data. Traditional snowpack measurements are invasive, labor-intensive, and limited to point observations. To overcome these limitations, we developed a non-invasive, scalable, and data-driven framework that uses synthetic GPR datasets representing diverse snowpack conditions with variable moisture and density profiles. Synthetic 1D time series reflections (A-scans) are generated using finite-difference time-domain simulations in the state-of-the-art electromagnetic simulator gprMax. Principal component analysis (PCA) is applied to compress each A-scan while preserving key features, which significantly improved and enhanced the model training efficiency. Four machine learning models, including random forest, neural network, support vector machine, and eXtreme gradient boosting, are trained on PCA-reduced features. Among these, the neural network model achieved the best performance, with R2>0.97 for permittivity and R2>0.92 for resistivity. Gaussian noise (signal-to-noise ratio of 6 dB) is introduced to the synthetic data, and then targeted domain adaptation is employed to enhance generalization to field data. The framework is validated on two contrasting GPR transects in the Altay Mountains of the Chinese mainland, representing moist (T750) and wet (G125) snowpack conditions. The neural network model predictions are most consistent with the GPR derived estimates, Snowfork measurements, and snow pit data, achieving volumetric liquid water content deviation of ⩽1.5% and bulk density error within the range of 30–84 kg m−3. The results demonstrate that machine learning-based inversion, supported by realistic simulations and data augmentation enables scalable, non-invasive snowpack characterization with significant applications in hydrological forecasting, snow monitoring, and water resource management.

## Conclusion

This study introduces and validates a machine learning-based inversion framework for simultaneous estimation of permittivity (ε′) and log-resistivity (ρ) from GPR data. By combining synthetic datasets generated with FDTD simulations in gprMax, dimensionality reduction with PCA, and multiple ML algorithms, we achieved a robust dual-parameter inversion framework. Field evaluations on contrasting transects (T750 and G125) under moist and wet snow conditions confirmed the NN model’s robustness, with strong agreement against snow pit and probe measurements. The framework accurately retrieved key snowpack properties, including volumetric liquid water content (θ w) and bulk density (ρ), demonstrating reliable generalization from synthetic training to real-world conditions.

The core innovation lies in its dual-parameter inversion, which enables synchronous estimation of permittivity and resistivity from common-offset GPR. This approach enables physically consistent derivation of snowpack properties while avoiding sitespecific calibration, thus offering a non-invasive and scalable alternative to traditional inversion techniques. With further validation across broader snowpack types and conditions, this framework has strong potential for operational deployment in snow hydrology, avalanche forecasting, and climate-sensitive water resource management.

However, accurately estimating resistivity from experimental GPR data remains more challenging due to limited sensitivity and antenna-related effects. Future research should further optimize inversion strategies and incorporate improved antenna modeling to ensure reliable quantitative results. Although a Ricker wavelet source was used for forward modeling, adopting measured antenna wavelets could improve agreement with real data.

<!-- end of reading notes -->

## Citation

```text
Zohaib Akbar, Yuanjun Jiang, Ryan Webb, Anja Klotzsche, Yuanjia Zhu, Aftab Anwar, Muhammad Mudassar Rehman (2026). Machine learning-based dual-parameter inversion for estimating snowpack liquid water content and density using common offset GPR data. Science China Earth Sciences. https://doi.org/10.1007/s11430-025-1764-7
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
