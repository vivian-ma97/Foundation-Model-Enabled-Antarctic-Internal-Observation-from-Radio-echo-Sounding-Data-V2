[Home](../../README.md)  /  [News](../../guide/updates.md)  /  [Papers](../../papers/README.md)  /  [Datasets](../../datasets/README.md)  /  [Code](../../code/README.md)  /  [Review guide](../../guide/README.md)

[Surface & shallow firn](README.md) / Accumulation

# Recurrent Graph Convolutional Networks for Spatiotemporal Prediction of Snow Accumulation Using Airborne Radar

**Benjamin Zalatan, Maryam Rahnemoonfar**

*2023 IEEE Radar Conference (RadarConf23)* · 2023 · Ref. 81 · 10.1109/radarconf2351548.2023.10149562

[Publisher](https://doi.org/10.1109/radarconf2351548.2023.10149562)  ·  [Citation](#citation)  ·  [Original index entry](../../guide/records.md#record-52)

> These excerpts were extracted from the source paper. Check quotations, numerical results and equations against the linked publication.

## Abstract

The accurate prediction and estimation of annual snow accumulation has grown in importance as we deal with the effects of climate change and the increase of global atmospheric temperatures. Airborne radar sensors, such as the Snow Radar, are able to measure accumulation rate patterns at a large-scale and monitor the effects of ongoing climate change on Greenland's precipitation and run-off. The Snow Radar's use of an ultra-wide bandwidth enables a fine vertical resolution that helps in capturing internal ice layers. Given the amount of snow accumulation in previous years using the radar data, in this paper, we propose a machine learning model based on recurrent graph convolutional networks to predict the snow accumulation in recent consecutive years at a certain location. We found that the model performs better and with more consistency than equivalent nongeometric and nontemporal models.

## Conclusion

In this work, we proposed a temporal, geometric, multi-target machine learning model based on GCN-LSTM that predicts the annual snow accumulation of Greenland from 2007 to 2011 given the annual snow accumulation from 1997 to 2006. Our proposed model was shown to perform better and with more consistency than equivalent non-geometric and non-temporal models. While our model succeeds at predicting shallow layer thicknesses with reasonable accuracy, there are opportunities for improvement and generalization, some of which are outlined in the next section.

A. Generalizability and Future Work
1) Additional Ice Layers
While our model was restricted to learning on only ten ice layers and predicting only five ice layers, it is easily expandable to a higher number of both feature and predicted layers. Future work may take advantage of this expandability and test a similar model on a much larger number of layers.

2) Additional Node Features
In our model, minimal node features are present; only latitude, longitude, and layer thick-ness are used as node features. It may be possible to improve performance by integrating additional node features, such as physical properties of the ice at each layer.

3) Learnable Graph Adjacency
In our model, edge weights between nodes are static values inversely proportional to their geographic distance. It may be possible to improve performance by defining edge weights as learnable parameters, allowing the model to learn relationships between nodes more complex than simple geographic distance.

4) Generalizing to Future Snow Accumulation
In these experiments, our model is restricted to learning and predicting on data gathered about existing ice layers. If radar image data gathered over multiple years were used, our model could be generalized to forecast future snow accumulation.

5) Generalizing to Deep Ice Layers
Since Snow Radar echogram images inherently become noisier and more difficult to track as depth and firn density increases, it may be useful to attempt to reverse this model and use the thicknesses of shallow ice layers to predict the thicknesses of deeper ice layers.

<!-- end of reading notes -->

## Citation

```text
Benjamin Zalatan, Maryam Rahnemoonfar (2023). Recurrent Graph Convolutional Networks for Spatiotemporal Prediction of Snow Accumulation Using Airborne Radar. 2023 IEEE Radar Conference (RadarConf23). https://doi.org/10.1109/radarconf2351548.2023.10149562
```

---

[Papers (16)](../../papers/01-surface-firn/README.md) ·  [Datasets (4)](../../datasets/01-surface-firn/README.md) ·  [Code (2)](../../code/01-surface-firn/README.md)
