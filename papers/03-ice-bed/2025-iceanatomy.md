[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Ice–bed interface mapping](README.md) / Benchmark

# IceAnatomy: a benchmark dataset and methodology for automatic ice boundary extraction from radio-echo sounding data

**Marcel Dreier, Moritz Koch, Nora Gourmelon, Norbert Blindow, Daniel Steinhage, Fei Wu, Thorsten Seehaus, Matthias Braun, Andreas Maier, Vincent Christlein**

*The Cryosphere* · 2025 · Ref. 10 · 10.5194/tc-19-5337-2025

[Publisher](https://doi.org/10.5194/tc-19-5337-2025)  ·  [Data · IceAnatomy](https://zenodo.org/records/14036897)  ·  [Code · IceAnatomy](https://github.com/ki7077/IceAnatomy)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-43)

Also relevant to [Shared methods & synthesis](../../papers/05-shared-methods/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Identifying the location of the ice–bedrock interface of glaciers and ice sheets is crucial for a wide range of geophysical applications, such as searching for liquid water in basal regions and computing ice thickness to quantify ice sheet and glacier mass balance. Simple, record-by-record, approaches to detecting the bottom of the ice echo may be affected by spurious off-nadir noise that requires significant manual interaction to correct. In this article, we propose a deep learning model based on convolutional neural networks (CNNs) and continuous conditional random fields (CCRFs) to automate ice bed identification and better capture fine-grained basal detail. We deploy this approach on high-capability radar sounder (HiCARS) radargrams, and this is the first time deep learning methods have been applied to this dataset. Intuitively, our CNN captures the global geometry of the ice bed, while the CCRF adjusts the initial CNN outputs to better incorporate fine-scale spatial information into the final prediction. We also develop a coherent geophysical framework using three echo characters (along-track continuity, relative delay, and signal coherency) to compare our model’s outputs with those of a manually targeted approach. Our analysis suggests that our CNN + CCRF model is as suitable as the manual approach for radiometric applications, and it outperforms the manual technique in identifying the first continuous return, which is most often the near-nadir reflection. Thus, our approach is more universal than the current manual labeling methodology in the range of geophysical applications where it can be used, and it provides better confidence regarding the source of the basal return detected.

## Conclusion

In this article, we present a framework for identifying the ice bed interface in radargrams using deep CNNs and CCRFs. We show that our proposed approach is effective at capturing the near-nadir ice bed interface. Specifically, our CNN captures the coarse, global geometry of the ice bed interface and our CCRF to adjust the network predictions at fine scales to better align the model outputs with geophysical intuition of the near-nadir ice bed interface’s properties. Both the proposed CNN model and the CNN supplemented by CCRF demonstrate good results compared with the algorithm-assisted human labels in our dataset.

In this article, we also present a framework for analyzing machine-produced ice bed interface predictions from a geophysical perspective by investigating the coherent and incoherent characters of the bed echoes detected by the algorithm-assisted human labels in our dataset, CNNs predictions, and CCRF outputs to compare the three techniques in an application-oriented manner. We conclude that the quasi-identical coherent signature of the detected echoes, almost independent of the radar scene, makes all the techniques suitable for radiometric applications. While algorithm-assisted human picking (in our dataset) might perform slightly better for basal liquid water searches in the very specific context of dense diffractors, the CCRF provides better confidence in the type of basal echoes picked and presents the expected geometric characteristics of the most continuous reflection that are appropriate for sounding, making it the most universal in terms of potential geophysical applications.

In general, the machine learning (and other automated) methods applied to the identification of the ice bed interface can vastly accelerate the processing time for field data and for the extraction of ice thickness measurements. Specifically, we have shown that our novel addition of a CCRF to supplement a CNN in this task is capable of producing more continuous ice bed interface labels that better follow the geophysical intuition than the algorithm-assisted human labels, thus potentially eliminating the small scale errors that would otherwise contaminate topographic roughness estimates.

While in this article we train and evaluate our model on radar data from UTIG’s HiCARS, our proposed method can, in principle, be applied to identify features of scientific interest in other sounding radar data (e.g., data collected using other radar instruments or under different conditions). Furthermore, our CCRF model has potential applications in identifying both the bed and tracking englacial reflectors (e.g., [57]) because it is designed to incorporate the geophysical intuition of interface continuity. Future work may involve applying our model on different ice sounding radar datasets and on tracking englacial reflectors in ice sheet radargrams.

<!-- end of reading notes -->

## Citation

```text
Marcel Dreier, Moritz Koch, Nora Gourmelon, Norbert Blindow, Daniel Steinhage, Fei Wu, Thorsten Seehaus, Matthias Braun, Andreas Maier, Vincent Christlein (2025). IceAnatomy: a benchmark dataset and methodology for automatic ice boundary extraction from radio-echo sounding data. The Cryosphere. https://doi.org/10.5194/tc-19-5337-2025
```

---

[Papers (14)](../../papers/03-ice-bed/README.md) ·  [Datasets (6)](../../datasets/03-ice-bed/README.md) ·  [Code (6)](../../code/03-ice-bed/README.md)
