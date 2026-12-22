[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Snow layers

# Snow Radar Layer Tracking Using Iterative Neural Network Approach

**Oluwanisola Ibikunle, John Paden, Maryam Rahnemoonfar, David Crandall, Masoud Yari**

*IGARSS 2020 - 2020 IEEE International Geoscience and Remote Sensing Symposium* · 2020 · Ref. 77 · 10.1109/igarss39084.2020.9323957

[Publisher](https://doi.org/10.1109/igarss39084.2020.9323957)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-65)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

This paper presents preliminary results using a fully connected neural network (NN) to automatically track the internal layers of snow radar echograms using an iterative “row-block-column” approach. Snow radar images, when accurately tracked, provide relevant information for estimating snow accumulation rates in polar regions which is a key measurement needed to understand and predict the impact of climate warming in Greenland and Antarctica. A multiclass NN was designed and trained with a training set of 121,408 columns of simulated snow radar data and learns to automatically track the internal layers with an accuracy of 92.8%, a RMSE of 0.24 pixels, and with 98% of pixel errors less than or equal to 1 pixel.

## Conclusion

In this paper, we present preliminary results of a novel iterative NN approach to automatically track the internal layers of a snow radar echogram one layer at a time. Although these results are on simulated data, processing of echograms collected during the NASA Operation IceBridge Mission is underway. We also plan to add convolutional layers to the NN and add memory into the network since layer tracking lends itself to a recurrent CNN framework.

<!-- end of reading notes -->

## Citation

```text
Oluwanisola Ibikunle, John Paden, Maryam Rahnemoonfar, David Crandall, Masoud Yari (2020). Snow Radar Layer Tracking Using Iterative Neural Network Approach. IGARSS 2020 - 2020 IEEE International Geoscience and Remote Sensing Symposium. https://doi.org/10.1109/igarss39084.2020.9323957
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
