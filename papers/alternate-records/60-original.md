# Siamese topographic generation model: A deep learning model for generating Antarctic subglacial topography with fine details

## Title

Siamese topographic generation model: A deep learning model for generating Antarctic subglacial topography with fine details

## Author Information

Yiheng Cai

## Abstract

The abstract could not be extracted automatically from the PDF. Please verify and add it manually.

## Conclusion

of the error analysis is scalable from distance to pixels. The STGM is used to generate a complete topography using sparse inputs created by these masks and selected topography blocks. Fig. 9 shows the relationship between survey spacing and error. As depicted In Fig. 9, the MRE for fluctuating topography with a survey spacing of 5 km (20 pixels) is approximately 0.07. When the survey spacing is increased to 20 km (80 pixels), the MRE increases to 0.22. For gentle topography, the MRE increases from 0.04 to approximately 0.10 when the survey spacing is extended to 20 km. In areas with fluctuating topography, such as mountains, the MREs are more significant compared with those of gentle areas, such as plains, Computers and Geosciences 196 (2025) 105857 10 Y. Cai et al. Fig. 8. Two selected representative topography blocks. Fig. 9. Relationship between survey spacing and MREs. Table 4 Masks with different survey spacings. because of the significant elevation changes that make it challenging for the model to learn the topography trends, resulting in larger predictive errors. This also suggests that reducing the survey spacing can enhance accuracy, particularly in complex topographies. Furthermore, there is a notable increase in error when the survey spacing expands from 10 km (40 pixels) to 12.5 km (50 pixels) compared with when it expands from 12.5 km to 15 km (60 pixels). This discrepancy arises because there are tracks too close to the edge of the mask with a survey spacing of 12.5 km, although it has as many tracks as the mask at 10 km. However, the tracks at a survey spacing of 15 km are closer to the center, providing more reliable reference, despite the mask having only two tracks. This suggests that the error is closely related to the distribution of tracks within the data block, with track information near the edges having a limited effect on generation. Therefore, when track densities are similar, data blocks can be offset strategically to ensure that the flight tracks are located near the center of the block, which will produce better results. 3.2.2. Precision analysis of the generated topography at different distances from tracks To analyze the effect of survey spacing on the accuracy of the generated topography in more detail, the MREs are calculated for different distances outside the single track, starting from the track pixels with a step of 1.25 km (5 pixels), as illustrated in Fig. 10. This methodology enables a discussion of the error associated with the topography produced at different distances from the tracks. From the error distribution diagram presented in Fig. 11, it can be seen that as the distance from the track increases, there is a corresponding increase in the MRE, signifying a positive correlation. It can also be observed that topographies exhibiting a higher degree of fluctuation Computers and Geosciences 196 (2025) 105857 11 Y. Cai et al. Fig. 10. Schematic of different distances from the track. Fig. 11. Distribution of MREs outside the track. are prone to larger errors. Within a distance of 7.5 km (30 pixels) from the tracks, the error maintains a linear relationship with the distance from the track. However, when the distance surpasses 7.5 km, the error increases and becomes challenging to estimate. The analysis of the effect of flight paths on generation accuracy reveals that if the pixel resolution is 250 m, it is advisable to use the STGM to generate topography based on a data block with track intervals

## Official Links

- [https://doi.org/10.1016/j.cageo.2025.105857](https://doi.org/10.1016/j.cageo.2025.105857)
- [https://github.com/Heylylyl/STGM](https://github.com/Heylylyl/STGM)
- [https://doi.org/10.5285/91523FF9-](https://doi.org/10.5285/91523FF9-)
- [https://doi.org/10.5285/2FD95199-365E-4DA1-](https://doi.org/10.5285/2FD95199-365E-4DA1-)
- [https://api.semanticscholar.org/CorpusID:6628106](https://api.semanticscholar.org/CorpusID:6628106)
- [https://doi.org/10.5285/91523FF9editing](https://doi.org/10.5285/91523FF9editing)

## How to Cite

```text
Yiheng Cai (2025). Siamese topographic generation model: A deep learning model for generating Antarctic subglacial topography with fine details. https://doi.org/10.1016/j.cageo.2025.105857
```
