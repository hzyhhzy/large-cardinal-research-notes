# 103　所有低样本空间上的完备超滤都能向外延长，正规性是额外代价

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[101](101-the-terminal-collapse-of-all-normal-traces.zh-CN.md) 说每个早期正规测度在末端都给同一张 U。本篇证明，若对延长只要求相应的完备性，则末端的每张测度都可延长，任意早期测度的限制也确实属于末模型。先处理不要求可良序的样本空间。

固定 $N=N_a$，$M=N_\xi$，$\xi<a$。依[102 第三节](102-all-outgoing-maps-agree-on-the-terminal-rank.zh-CN.md) 在 M 中取

$$
         p:V_{a+\omega}^M\prec V_{b+\omega}^M,\qquad
             \operatorname{crit}(p)=a,\quad p(a)=b<d .
$$

由 102 已有 $c_b=b$ 及 $p\restriction V_{a+1}^N=i_{a,b}\restriction V_{a+1}^N$。取任意非空 $Y\in V_{a+1}^N$。称 Y 上超滤具有**低秩下标的完备性**，若每个由某个 $V_\alpha$ 的子集作下标、$\alpha<a$ 的大集族，其交仍属超滤。所有量词按各自模型解释。

## 一　用同一张 p 表示 M 中的全部合格超滤

若 B 在 M 中具有上述完备性，则对每个 $A\in B$ 都有 $p(A)\in p(B)$。在 M 中，原下标集 B 的秩小于 b，所以由 $p(B)$ 的对应完备性，

$$
                        \bigcap_{A\in B}p(A)\in p(B).
$$

此处整张像表在 M 中，因为取的是 M 内的一张实际有界图。取交中的一点 z，便有

$$
                        B=\{A\in\mathcal P^M(Y):z\in p(A)\}.
\tag{1}
$$

反向任一 $z\in p(Y)$ 给出的超滤满足所需完备性，因为 p 逐点固定低秩下标。在 N 中把 p 换成 $q_a$ 也成立，所需有界限制均在 N 中。

## 二　任意外部种子向有限段压缩

设 B 由 (1) 给出。因 $p(Y)=i_{a,b}(Y)$，$z\in N_b$。用[96](96-finite-support-for-all-ordinal-lengths.zh-CN.md) 的有限下标表示 z，令 m 为所用下标中大于等于 a 的个数。把这些下标按顺序改成 $a,\ldots,a+m-1$，低于 a 的下标和标签不变，得到 $z'\in N_{a+m}=N$。

更具体地，取严格增映射 $f:a+m\to b$，在 a 以下是恒等，后 m 项是原来的那 m 个下标。则

$$
             J_f(z')=z,\qquad
             J_f(i_{a,a+m}(X))=i_{a,b}(X)\qquad(X\in N).
$$

$t$ 次相邻后继的包含作用是 $q_a^t$，故

$$
     z'\in q_a^m(Y),\qquad
   \boxed{\quad B\cap N=\{X\in\mathcal P^N(Y):z'\in q_a^m(X)\}\in N.\quad}
\tag{2}
$$

右侧在 N 内满足同样的低秩下标完备性。允许 $m=0$。

## 三　每张内部超滤均有外部延长

设 E 是 N 中的合格超滤。在 N 中用第一节的方法取 $z\in q_a(Y)$ 表示它。因 $Y\subseteq V_a^N$，

$$
                      z\in V_{c_{a+1}}^{N_{a+1}} .
$$

后续迭代的临界点至少为 $c_{a+1}$，所以 $i_{a+1,b}(z)=z$。于是 $z\in i_{a,b}(Y)=p(Y)$，并且对 $X\in\mathcal P^N(Y)$，

$$
                  z\in q_a(X)\iff z\in i_{a,b}(X)\iff z\in p(X).
$$

按 (1) 用同一点 z 即得 M 内的延长。结合第二节，得到对所有这些 Y 同时成立的满射

$$
   \{\text{M 中 Y 上的合格超滤}\}\ \longrightarrow\
   \{\text{N 中 Y 上的合格超滤}\},\qquad B\longmapsto B\cap N .
\tag{3}
$$

这是外部陈述，不要求 N 内部看见整个 M。对 N 中已有的低样本映射，(3) 与超滤的推前相容，因为判定原像时使用的是同一个实际集合。

## 四　序数底集上的结论

若 $Y=a$，则通常的 a 完备性已经足够。理由是[早期稿 25 第一节](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的有序种子论证。p 给出的每一种型按首次出现的序数良序，型属于秩严格小于 b 的固定集合，所以型数小于 b。对任意 a 完备 B，不同于 B 的每个型所占的种子集都在 $p(B)$ 下为零，由 b 完备性 B 本身必出现。这段在 N 内对 $q_a$ 也适用。故这些超滤自动具备第一节的低秩下标完备性。

所以每个较早模型的**全部** a 完备超滤限制到 N，恰好给出 N 的全部 a 完备超滤。甚至可对每张内部 E 取最小的 $\beta<c_{a+1}$ 使

$$
                      E=\{X\in\mathcal P^N(a):\beta\in q_a(X)\}.
$$

在任一早期模型给定一张 p 后，用同一 $\beta$ 即延长。对 U 可直接用 $\beta=a$。若 N 还有另一张正规测度，它照样有 a 完备延长，但由 101，任何这种延长在任一较早模型都不能包含全部 club。

外部看，N 的 a 完备超滤集合的基数恰是 a。下界来自全部主超滤，上界来自上述最小种子及 $c_{a+1}<\bar a<(a^+)^V$。相较之下，早期可有旧 K 长的不同正规测度秩，却全在限制时合并。这里没有假定每个内模型都存在多张不同的正规测度。
