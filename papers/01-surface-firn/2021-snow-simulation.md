[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Simulation

# Airborne Snow Radar Data Simulation With Deep Learning and Physics-Driven Methods

**Masoud Yari, Oluwanisola Ibikunle, Debvrat Varshney, Tashnim Chowdhury, Argho Sarkar, John Paden, Jilu Li, Maryam Rahnemoonfar**

*IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing* · 2021 · Further reading · 10.1109/jstars.2021.3126547

[Publisher](https://doi.org/10.1109/jstars.2021.3126547)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-11)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

Monitoring properties of ice sheets in polar regions is one of the main challenges in glaciology. There is a large amount of heterogeneous radar data from the polar regions that have been gathered through expensive missions. However, retrieving meaningful information from this large volume of data is still a great challenge. With the advancement of machine learning techniques in recent years, many scientists are eager to take advantage of these algorithms and techniques to explore and mine Arctic and Antarctic data. These advancements, however, have happened mainly in the area of supervised learning where the models are data hungry and require large amounts of annotated data. Generating simulated data can be an effective and inexpensive approach to provide large labeled datasets for training machine learning models. In this work, we explore two approaches to simulate arctic snow radar echogram images, namely a radar scattering physics based approach combined with some statistical measures and a purely data-driven approach based on a conditional generative adversarial network. Using several image comparison metrics, we analyze the utility of both methods for the purpose of simulating echograms. Our results show that the physics simulator generates images with good structural similarities, while the purely data-driven approach achieves better textural similarities for simulated image. Finally, we also show that by augmenting our real dataset by the simulated echograms, we can improve our deep learning model for tracking internal layers of snow.

## Conclusion

Our contribution in this work includes the following: 1) developing the first PHY algorithm for simulating the internal layers of ice sheets; 2) generating near-real snow radar images using purely data driven algorithms; 3) extensive experimental results on data driven and PHY simulators; 4) deep quantitative and qualitative comparison of the two aforementioned methods and their effects on improving the training of neural networks.

In this work, we implemented novel approaches to deal with the lack of fully annotated dataset, which is a major challenge in applying supervised deep learning algorithms, particularly to radar data. We explored two approaches to create “near-real” synthetic radar images using (i) a data-driven cGAN based approach and (ii) a PHY approach, using the glaciological relationship between snow layers, which we called the physics simulator (PHY). To the best of authors’ knowledge, this is the first work that uses both cGAN and physics-based approach using the surface altimetry convolution model to create simulated radar echograms with snow accumulation layers. We find that the physics simulator is able to learn the layer curvature better than GANs, whereas the latter can learn the texture and contrast variations better. This results in cGAN method showing better SSIM, PSNR, and RMSE than the physics simulator.

Using the physics simulator layer generator, we created new layers that match the physical properties (probability density function and power spectral density) of real layers and used them as input to the PHYand cGAN methods to create simulated echograms.

We showed that by adding simulated data to existing radar dataset, the performance of a deep learning model can be improved. In two of our experiments, we expanded our train dataset by about 50% by adding simulated data, and recorded improvements in two major metrics. To further improve these results, we note possible improvements to the current simulated dataset, which does not contain all the accumulation conditions that exist in real radar data. Expanding the sample dataset from which the physics simulator is parameterized will improve the simulated echograms to include layers with nonstationary mean and high curvatures similar to those seen in real radar echograms. Filling this gap is the subject of our future research.

<!-- end of reading notes -->

## Citation

```text
Masoud Yari, Oluwanisola Ibikunle, Debvrat Varshney, Tashnim Chowdhury, Argho Sarkar, John Paden, Jilu Li, Maryam Rahnemoonfar (2021). Airborne Snow Radar Data Simulation With Deep Learning and Physics-Driven Methods. IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing. https://doi.org/10.1109/jstars.2021.3126547
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
