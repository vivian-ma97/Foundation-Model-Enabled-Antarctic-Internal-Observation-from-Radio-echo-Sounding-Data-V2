[Home](../README.md)  /  [Ice–bed interface](../papers/03-ice-bed/README.md)  /  [Basal interpretation](../papers/04-basal-environments/README.md)

# AGAP–GAMBIT  /  20090109_04_019

On 9 January 2009 a Twin Otter survey crossed East Antarctica over the Gamburtsev region. This frame runs from 80.8582° S, 74.3494° E to 81.2898° S, 74.0703° E. The 1,617 radar traces span approximately 48.45 km.

![Original measurements plotted with the surface and bed return times recorded in the MAT file](../assets/gambit-019-picks.png)

The blue line shows the surface return. The red line follows the bed where a pick is available. Compare the deep trough near 6 km with the crest near 29 km. The two-way travel time changes by about 20 µs while the surface remains close to 2 µs. Converting a time interval to thickness requires a wave speed and a firn correction. Identifying water requires further evidence such as calibrated reflectivity and the local hydraulic setting.

2009 年 1 月 9 日的这段测线位于东南极甘布尔采夫山脉地区，全长约 48.45 km，共 1,617 道。蓝线和红线分别来自文件记录的冰面与冰底拾取。约 6 km 和 29 km 处，冰底回波走时相差约 20 µs，而冰面回波都在 2 µs 附近。将走时差换算为冰厚需要波速与粒雪修正。仅凭图上亮暗不能判定有无冰下水体。

## Data and plotting

- Source frame **Data_img_02_20090109_04_019.mat**, MCRDS, season **2009_Antarctica_TO_Gambit**, from the example distributed with PickFormer Studio. See the [AGAP–GAMBIT project](https://pgg.ldeo.columbia.edu/data/agap-gambit) and [Open Polar Radar archive](https://data.cresis.ku.edu/).
- The display uses 10 log₁₀ of the stored power over 0–45 µs, with constant display limits of −146 and −84 dB. Darker returns have greater displayed power. Absolute backscatter has not been calibrated for this plot.
- Along-track distance is the cumulative sum of short horizontal steps on the WGS84 ellipsoid. Of 1,617 traces, 1,615 have finite bed times. Two missing picks at the start remain blank. The overlay displays file picks, independent of any model predictions.
- [Plotting script](../tools/plot_profile.py) · [Profile coordinates and file picks](../catalog/gambit-019.json) · [Unmarked display](../assets/gambit-019.png)
