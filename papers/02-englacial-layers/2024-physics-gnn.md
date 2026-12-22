[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Englacial layers & internal structures](README.md) / Layer thickness

# Learning Spatio-Temporal Patterns of Polar Ice Layers With Physics-Informed Graph Neural Network

**Zesheng Liu, Maryam Rahnemoonfar**

*arXiv preprint* · 2024 · Ref. 88 · 10.48550/arXiv.2406.15299

[Preprint](https://arxiv.org/abs/2406.15299)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-45)

Also relevant to [Shared methods & synthesis](../../papers/05-shared-methods/README.md).

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Learning spatio-temporal patterns of polar ice layers is crucial for monitoring the change in ice sheet balance and evaluating ice dynamic processes. While a few researchers focus on learning ice layer patterns from echogram images captured by airborne snow radar sensors via different convolutional neural networks, the noise in the echogram images proves to be a major obstacle. Instead, we focus on geometric deep learning based on graph neural networks to learn the spatio-temporal patterns from thickness information of shallow ice layers and make predictions for deep layers. In this paper, we propose a physics-informed hybrid graph neural network that combines the GraphSAGE framework for graph feature learning with the long short-term memory (LSTM) structure for learning temporal changes, and introduce measurements of physical ice properties from Model Atmospheric Regional (MAR) weather model as physical node features. We found that our proposed network can consistently outperform the current non-inductive or non-physical model in predicting deep ice layer thickness.

## Conclusion

In this work, we proposed PSAGE-LSTM, a physicsinformed graph neural network that predicts the thickness of fifteen deep Greenland ice layers based on the thickness information of five shallow layers. Our proposed method performed consistently better than the corresponding nonphysics, non-inductive models. 4 Learning Spatio-Temporal Patterns of Polar Ice Layers With Physics-Informed Graph Neural Network

<!-- end of reading notes -->

## Citation

```text
Zesheng Liu, Maryam Rahnemoonfar (2024). Learning Spatio-Temporal Patterns of Polar Ice Layers With Physics-Informed Graph Neural Network. arXiv preprint. https://arxiv.org/abs/2406.15299
```

---

[Papers (16)](../../papers/02-englacial-layers/README.md) ·  [Datasets (6)](../../datasets/02-englacial-layers/README.md) ·  [Code (3)](../../code/02-englacial-layers/README.md)
