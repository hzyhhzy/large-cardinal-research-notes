# A game on restrictions of rank embeddings

[English overview](../README.md) · [中文总览](../README.zh-CN.md)

**The proposed contradiction is incomplete.** The first game asks the player for information before the strategy can determine it. The second game clips later replies, but it still needs a bound on the very first reply that works for all allowed continuations. A different bound at each opening does not supply this.

- [Original game](01-tail-call-game.md) and [bounded game](02-bounded-tail-game.md) give the two versions.
- [Initial bounds](03-variable-labels.md) and [the separate check](../main/05-game-obstruction.md) identify the remaining cofinality and uniformity requirements.
- [Tests at one seed](04-seed-cuts.md) and [successive measures](05-tower-transfer-handoff.md) study how much of a test survives a change of height. The counting argument does not produce a missing value.

The positive calculations about intersections of iterates of I1 embeddings are in [Iterations 62](../iterations/62-i1-intersection.md)–[69](../iterations/69-choice-threshold.md). They do not use the missing bound.

## Notes in order

- [01 · The tail-call game, with a complexity gap](01-tail-call-game.md)
- [02 · The bounded tail-call game](02-bounded-tail-game.md)
- [03 · Initial bounds in the bounded game](03-variable-labels.md)
- [04 · Local tests at an opening height](04-seed-cuts.md)
- [05 · Tower transfer and remaining obstacles](05-tower-transfer-handoff.md)
