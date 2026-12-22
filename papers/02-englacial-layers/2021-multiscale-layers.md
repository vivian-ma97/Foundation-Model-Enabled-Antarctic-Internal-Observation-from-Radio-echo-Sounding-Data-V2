[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer tracing

# Deep multi-scale learning for automatic tracking of internal layers of ice in radar data

**Maryam Rahnemoonfar, Masoud Yari, John Paden, Lora Koenig, Oluwanisola Ibikunle**

*Journal of Glaciology* · 2021 · Ref. 86 · 10.1017/jog.2020.80

[Publisher](https://doi.org/10.1017/jog.2020.80)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-31)

Also relevant to [Surface & shallow firn](../../papers/01-surface-firn/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

In this study, our goal is to track internal ice layers on the Snow Radar data collected by NASA Operation IceBridge. We examine the application of deep learning methods on radar data gathered from polar regions. Artificial intelligence techniques have displayed impressive success in many practical fields. Deep neural networks owe their success to the availability of massive labeled data. However, in many real-world problems, even when a large dataset is available, deep learning methods have shown less success, due to causes such as lack of a large labeled dataset, presence of noise in the data or missing data. In our radar data, the presence of noise is one of the main obstacles in utilizing popular deep learning methods such as transfer learning. Our experiments show that if the neural network is trained to detect contours of objects in electrooptical imagery, it can only track a low percentage of contours in radar data. Fine-tuning and further training do not provide any better results. However, we show that selecting the right model and training it on the radar imagery from the start yields far better results.

## Conclusion

In this work, we have studied a multi-scale deep learning model and various approaches to implement it for detecting ice layers in radar imagery. It is important to note that most of the well-known deep learning approaches work very well on optical images, but can not produce acceptable results for non-optical sensors especially in the presence of noise. The fact that deep learning models are not robust with respect to noise is discussed in various works (Heaven, Reference Heaven2019). In our experiments we have shown that transfer learning approaches do not work well for radar images, while training from scratch yields far better results. However, the latter requires annotated data provided by the domain experts. One way to avoid this would be to generate synthetic data. Although the synthetic data used for training in this work only loosely match the actual snow radar, the results indicate that synthetic data could be successfully used for training. Future work should explore training with synthetic data which matches the noise and signal statistics of the actual snow radar data. In the future, we plan to combine AI and physical models to expand the simulated dataset and therefore better train our network. We also plan to develop advanced noise removal technique based on deep learning. Calculating the actual thickness of ice layers from the neural network is also another direction of our research.

<!-- end of reading notes -->

## Citation

```text
Maryam Rahnemoonfar, Masoud Yari, John Paden, Lora Koenig, Oluwanisola Ibikunle (2021). Deep multi-scale learning for automatic tracking of internal layers of ice in radar data. Journal of Glaciology. https://doi.org/10.1017/jog.2020.80
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
