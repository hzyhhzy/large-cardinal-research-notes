# 单个旧集合子集所需的最小对角高度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [71](71-diagonal-prikry.md)、[72](72-tree-intersections.md)。三种迭代均适用。对任意 $z\subseteq D$，$D\in B_\omega$，$z\in W$，有在最终相等意义下唯一的 $h_z\in\omega^\omega$，满足

$$
                     z\in W_e\iff h_z\le^*e .
                                                                    \tag{1}
$$

这里 $h_z$ 是由名字的尾部等价类算出的单个实数。对任意集合族 $\mathcal F\subseteq\omega^\omega$ 非空，令

$$
                  \mathcal I=\{h:\forall e\in\mathcal F\ h\le^* e\}.
$$

则

$$
      \mathcal P^{\bigcap_{e\in\mathcal F}W_e}(D)
                      =\bigcup_{h\in\mathcal I}\mathcal P^{W_h}(D).
                                                                    \tag{2}
$$

若 $\mathcal I$ 有最大元 $h$（按 $\le^*$），更有完整模型等式

$$
                      \bigcap_{e\in\mathcal F}W_e=W_h .
                                                                    \tag{3}
$$

## 1. 一张名字在每一步所需的信息

取 $z\in W_d$，暂不要求它是旧集合的子集。用 $B_\omega$ 的名字 $\tau$ 使 $z=\tau(r_d)$。按 72 §2 对全树上的全部有限前缀使用单个名字 $\tau$ 作尾部等价类 $[s]$。不需要另一投影。若 $s,t$ 同类，长度为 $m$，则

$$
               [s^\frown v]=[t^\frown v]
                     \qquad(Q_{d(m)}\text{ 几乎所有 }v).
                                                                    \tag{4}
$$

这就是 72 式 (4)。

令 $a([s])$ 为最小的 $j\le d(m)$，使在 $B_\omega$ 中有一张函数 $F_{[s]}$ 满足

$$
          [s^\frown v]=F_{[s]}(\pi_{d(m),j}(v))
                     \qquad(Q_{d(m)}\text{ 几乎所有 }v).
                                                                    \tag{5}
$$

$j=d(m)$ 总合用，且由 (4)，已取的函数对同一类的任何代表都适用。可同时为各类选一张这样的函数，因为类数至多 $\lambda'$ 且 $B_\omega$ 有 $\lambda'$ 选择。空缺输入任填一个下一层的类。

令 $h(m)=a([r_d|m])$。该实数在共同的 $V_\lambda$ 中。对所有 $s$ 取 (5) 给出的后继大集，用 71 式 (3)，则

$$
       [r_d|(m+1)]=F_{[r_d|m]}(r_h(m))\quad(\forall^\infty m).
                                                                    \tag{6}
$$

所以实际的类序列可在 $W_h$ 从 $r_h$ 和有限个旧参数算出。

## 2. 必要性与条件充分性

若 $z\in W_e$，则由 72 有 $z\in W_{\min(d,e)}$。取一张较短列的名字 $\sigma$ 给出这个值。在 $d$ 的树强迫中，有经过实际列的条件树强迫 $\tau$ 与该投影名字取相同值。对树上的任何节点 $s$，若两个后继 $v,w$ 在当前较短投影下相同，则沿该树的两个剩余 $\sigma$ 名字相同。于是它们对应的 $\tau$ 名字在尾强迫中等价，仍用 72 §2。因此在该节点的后继测度一集上，$[s^\frown v]$ 是较短投影的函数。该函数在旧模型中可定义。得 $h\le^*e$。

反向有

$$
                  h\le^*e,\quad z\subseteq W_e
                         \ \Longrightarrow\ z\in W_e .
                                                                    \tag{7}
$$

由传递性及 72，每个 $z$ 的成员都在 $W_{\min(d,e)}$，故可先把 $e$ 换成 $\min(d,e)$。由于 $W_h\subseteq W_e$，(6) 给出实际类序列在 $W_e$ 中。对 $W_e$ 中名字所给对象的成员判定，用 72 §4 的同一方法。即用投影 $r_e$ 的实际有限前缀和类的指定代表，检验有无尾部纯条件迫使成员关系。逐个名字的答案都最终等于真实答案，故有 (7)。

当 $z\subseteq D\in B_\omega$ 时，附加条件自动成立。根据 71 先取一个 $d$ 使 $z\in W_d$，即得 (1)。唯一性及 (2) 立即得到。对一般 $z$ 在 (3) 左侧时，按秩归纳知其成员都在 $W_h$。用任一 $d\in\mathcal F$ 的一张名字计算本节的必要高度，它属于 $\mathcal I$，故最终不超过 $h$。由 (7) 即得 $z\in W_h$。

这里有意保留 (7) 的成员条件。一个集合的名字能在有限处任意改变而最终取同样值，并不保证这个集合的每个成员也不需要较高的坐标。
