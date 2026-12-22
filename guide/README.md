[Home](../README.md)  /  [News](../guide/updates.md)  /  [Papers](../papers/README.md)  /  [Datasets](../datasets/README.md)  /  [Code](../code/README.md)  /  **Review guide**

# From radar observations to a research roadmap

*Foundation-Model-Enabled Antarctic Subglacial Observation from Radio-echo Sounding Data: A Review and Roadmap*

Qian Ma, Li He, Wenhao Luo, Chen Lv, Tiantian Feng and Tong Hao

The review draws on two bodies of published work. Section II surveys Earth observation (EO) foundation models. Section III examines how researchers interpret radar soundings. Sections IV–VI propose how to connect them, evaluate transfer and develop Antarctic RES models.

![Framework from the companion review](../assets/foundation-model-roadmap.png)

## II · Learning from Earth observation

The review examines pretraining data, representation learning, architectures and adaptation. In a radargram, horizontal distance follows a flight line and the vertical axis often records two-way travel time. An augmentation can change the apparent order of layers or the depth of the bed. This geometry matters when adapting methods developed for optical or synthetic aperture radar imagery.

## III · Interpreting the ice sheet

| Observation target | Review | Papers | Datasets | Code |
|:--|:--|:--:|:--:|:--:|
| **[Surface & shallow firn](../papers/01-surface-firn/README.md)** | §III-A · Table III | [16](../papers/01-surface-firn/README.md) | [4](../datasets/01-surface-firn/README.md) | [2](../code/01-surface-firn/README.md) |
| **[Englacial layers & internal structures](../papers/02-englacial-layers/README.md)** | §III-B · Table IV | [16](../papers/02-englacial-layers/README.md) | [6](../datasets/02-englacial-layers/README.md) | [3](../code/02-englacial-layers/README.md) |
| **[Ice–bed interface mapping](../papers/03-ice-bed/README.md)** | §III-C · Table V | [14](../papers/03-ice-bed/README.md) | [6](../datasets/03-ice-bed/README.md) | [6](../code/03-ice-bed/README.md) |
| **[Basal structures & materials](../papers/04-basal-environments/README.md)** | §III-D · Table VI | [15](../papers/04-basal-environments/README.md) | [6](../datasets/04-basal-environments/README.md) | [3](../code/04-basal-environments/README.md) |
| **[Shared methods & synthesis](../papers/05-shared-methods/README.md)** | §II & §IV · Table VII | [21](../papers/05-shared-methods/README.md) | [2](../datasets/05-shared-methods/README.md) | [2](../code/05-shared-methods/README.md) |

**III-A · Surface & shallow firn**

Which radar echoes reveal snow accumulation, buried layers and crevasses near the surface?

**III-B · Englacial layers & internal structures**

How can we trace a reflector across a flight line while preserving the order and spacing of adjacent horizons?

**III-C · Ice–bed interface mapping**

Where is the bed, how thick is the ice, and what topography lies between flight lines?

**III-D · Basal structures & materials**

What do basal echoes tell us about water, bed conditions and subsurface targets?

## IV · Proposed framework

[Shared methods](../papers/05-shared-methods/README.md) illustrate building blocks such as denoising, representation learning and sparse supervision. The roadmap asks whether representations learned from radar profiles can transfer across tasks, instruments and regions. Each transfer claim requires its own evaluation.

## V · Proposed evaluation

Keep flight lines together when defining train and test splits. Hold out a region, a sensor or a campaign to test transfer. Record processing history and examine spatial overlap with derived training products. Pair task-specific accuracy with checks on layer ordering, reflector continuity, uncertainty and inference cost.

## VI · Research priorities in Table VIII

| Horizon | Questions for future work |
|:--|:--|
| Near term | Can survey identifiers, provenance and label quality be standardized? Which errors persist on held-out campaigns? |
| Medium term | Can multi-system training, instrument-specific adaptation and physical constraints improve generalization? |
| Long term | Can survey-scale models deliver traceable predictions with uncertainty across instruments and regions? |

This site indexes research resources. Project-level datasets and baseline code belong to their respective providers. The evaluation above is a proposal in the review.

[Original collection](records.md)  ·  [中文导航](zh.md)
