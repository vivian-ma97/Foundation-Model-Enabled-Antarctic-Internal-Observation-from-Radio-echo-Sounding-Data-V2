[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer tracing

# Smart Tracking of Internal Layers of Ice in Radar Data via Multi-Scale Learning

**Masoud Yari, Maryam Rahnemoonfar, John Paden, Ibikunle Oluwanisola, Lora Koenig, Lynn Montgomery**

*2019 IEEE International Conference on Big Data (Big Data)* · 2019 · Ref. 85 · 10.1109/bigdata47090.2019.9006083

[Publisher](https://doi.org/10.1109/bigdata47090.2019.9006083)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-63)

Also relevant to [Surface & shallow firn](../../papers/01-surface-firn/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Artificial intelligence (AI) techniques have displayed impressive success in many practical fields. Deep neural networks (DNNs) owe their success to the availability of massive labeled data. However, in many real-world problems, even when a large dataset is available, deep learning methods have shown less success, due to causes such as lack of large labeled dataset, presence of noise in data, or missing data. In the present work, we intend to examine the application of deep learning methods on radar data gathered from polar regions. Our goal is to track internal ice layers in radar imagery. In such data, the presence of noise is one of the main obstacles in utilizing popular deep learning methods such as transfer learning. Our experiments show that if the neural network is trained to detect contours of objects in electro-optical imagery, it can only track a low percentage of contours in radar data. Fine-tuning and further training do not provide any better results. However, we will show that selecting the right model and training the model on the radar imagery from the base, is going to yield far better results. We also discuss another possible learning approach that can save us time for data annotation.

## Conclusion

In this work, we have studied a multi-scale deep learning model and various approaches to implement it for detecting ice layers in radar imagery. It is important to note that most of the well-known deep learning approaches work very well on normal images, but can not produce acceptable results in the presence of noise. The fact that deep learning models are not robust with respect to noise are discussed in various works (see [35] for a recent report). In our experiments we have shown that transfer learning approaches do not work well for radar images, while training from scratch yields far better results. However, the latter requires annotated data provided by the domain experts. One way to avoid this would be to generate synthetic data. The current result of synthetic data is not good, but it looks promising. In our future work we are going to try various methods to create synthetic data. We think the right approach to these type of applications is to look into multi-scale models.

<!-- end of reading notes -->

## Citation

```text
Masoud Yari, Maryam Rahnemoonfar, John Paden, Ibikunle Oluwanisola, Lora Koenig, Lynn Montgomery (2019). Smart Tracking of Internal Layers of Ice in Radar Data via Multi-Scale Learning. 2019 IEEE International Conference on Big Data (Big Data). https://doi.org/10.1109/bigdata47090.2019.9006083
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
