[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Shared methods & synthesis](README.md) / Weak supervision

# A Convolutional Recurrent Bottleneck and Vertical Nonlocal Operations for the Weakly Supervised Semantic Segmentation of Radar Sounder Data

**Jordy Dal Corso, Lorenzo Bruzzone**

*IEEE Transactions on Geoscience and Remote Sensing* · 2025 · Further reading · 10.1109/tgrs.2025.3578766

[Publisher](https://doi.org/10.1109/tgrs.2025.3578766)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-00)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The increasing number of operating radar sounders (RSs) requires fast and reliable automatic data processing methods. In this context, the semantic segmentation of radargrams enables the identification of key subsurface features. While deep learning (DL) is increasingly employed to enhance generalization, few approaches treat radargrams as sequences of correlated columns, despite the natural continuity between adjacent rangelines. Previous sequential methods model this correlation statistically, using techniques such as regression or Markov chains. Moreover, only a few models aim to reduce the number of labeled samples required during training. In this article, we propose a methodology for the weakly supervised semantic segmentation of RS data, introducing a novel convolutional recurrent bottleneck to process radargrams. This recurrent unit allows a U-shaped architecture to capture horizontal correlations across the radargram, which is represented as a sequence of columns. Crucially, it also enables the application of newly introduced cycle-consistency-based loss functions, allowing training with just one labeled column per sequence, significantly reducing labeling requirements. We further enhance our architecture with a fast nonlocal operation to encode the vertical relationships between semantic classes. We validate our approach through extensive experiments on two datasets of radargrams acquired in Antarctica. Results demonstrate the effectiveness of the proposed methodology in weakly supervised settings and confirm the competitiveness of our architecture even under full supervision.

## Conclusion

In this article, we presented a novel methodology for the weakly supervised segmentation of RS data. We employed and validated a fast nonlocal operation in order to encode the global information and we showed how it is crucial to enhance performance and lower the variability of results across multiple experiments. As the attention mechanism gained popularity in the latest decades in terms of encoding positional information on images, we aimed to show how a fast and efficient implementation of a vertical pseudo-attention mechanism is enough to achieve solid performance on radargram segmentation. Without the implementation of attention itself, we also validated the importance of global information when operating on radargrams, irrespective of the means with which it is encoded.

We also presented a convolutional recurrent bottleneck which renders our U-shaped architecture recurrent and trainable on sequences of radargram columns. The novel architecture with recurrent blocks leads to superior performance on the MCoRDS1 dataset used for tests and enables experts to train the architecture in a weakly supervised manner. Recurrent architectures are faster than transformers at inference time but require a training time and computational load which grow linearly as the length of the input sequence. As very recent notable works in the field showed how the training of RNNs can be parallelized with few modifications to the internal structure of the recurrent cells, we believe these architectures can be a basic building block for fast and efficient methodologies for the segmentation of RS data, aiding experts at providing useful derived products in a timely manner.

We introduced multiple ways to train a recurrent network for segmentation in a weakly supervised way, given only a reference map for the first column of the input sequence. By harnessing the similarity between adjacent columns and a cycle-consistent interpretation of radargrams we were able to provide the architecture with weak training signals. These signals, together with supervision at the first timestep of the sequence, lead to a successful training step and impressive performance on the MCoRDS1 dataset, comparable to the ones from fully supervised architectures. Weak supervision on radargrams, in particular the labeling of one column per radargram, enables experts to perform faster manual labeling procedures in order to train or fine-tune the neural network. The weakly supervised training is crucially enabled by the recurrent formulation of our architecture. With this work, we also aimed to encourage further exploration of cycle-consistency as a training approach for end-to-end RNNs. Our method also has certain limitations. Currently, successful convergence during training still requires the injection of a supervisory signal. In addition, like many DL architectures, our approach relies on fixed input and output sizes during training. As a result, applying it to multiple instruments would necessitate resizing inputs and adapting the number of output classes to accommodate new target categories. In the near future, we plan to scale up the methodology in order to operate on datasets from both airborne and orbital RSs, and generalize the weakly supervised training in order to deal with the problem of layer tracking, broadening the scope of this novel class of recurrent models.

<!-- end of reading notes -->

## Citation

```text
Jordy Dal Corso, Lorenzo Bruzzone (2025). A Convolutional Recurrent Bottleneck and Vertical Nonlocal Operations for the Weakly Supervised Semantic Segmentation of Radar Sounder Data. IEEE Transactions on Geoscience and Remote Sensing. https://doi.org/10.1109/tgrs.2025.3578766
```

---

[Papers (21)](../../papers/05-shared-methods/README.md) ·  [Datasets (2)](../../datasets/05-shared-methods/README.md) ·  [Code (2)](../../code/05-shared-methods/README.md)
