# data/lifespans.csv — Drosophila lifespans under dietary restriction

One row per fly. 400 flies: 2 diets × 2 sexes × 4 vials × 25 flies.

| Column          | Type    | Meaning                                                                 |
|-----------------|---------|-------------------------------------------------------------------------|
| `fly_id`        | text    | Unique fly identifier (`F0001`…`F0400`)                                  |
| `diet`          | text    | `AL` = ad libitum (fully fed) · `DR` = dietary restriction               |
| `sex`           | text    | `F` = female · `M` = male                                                |
| `vial`          | text    | Housing vial ID (e.g. `DRF3` = DR, female, vial 3)                       |
| `lifespan_days` | integer | Days from the start of the experiment to the fly's last observation      |
| `status`        | integer | `1` = death observed on that day · `0` = censored (see below)            |

**Censored flies (`status = 0`):** the fly escaped or was lost on
`lifespan_days` — it lived *at least* that long, but we never saw it die.
There are only a few. For this assignment, exclude them from survival
curves (a comment in your code should say why); proper handling of
censored observations is a topic for later in the course.

**Why these data look the way they do:** dietary restriction robustly
extends lifespan in *Drosophila*, and females typically outlive males.
Whether your analysis recovers both patterns is a useful self-check —
but *compute* it, don't assume it.

> **Note:** this dataset is simulated for teaching (Gompertz mortality
> draws, fixed random seed). The column structure matches real
> experimental exports from the Pletcher Lab, so code written against
> this file will run unchanged on real data.
