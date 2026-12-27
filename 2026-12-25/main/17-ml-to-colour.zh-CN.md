# 17　移动常值的极限给出两色原则的模型

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

> 后续进展见[最短反证](../obstructions/06-absorption-no.zh-CN.md)和[总表](Early-guide.zh-CN.md)。第二层末图及依赖它的加强均已被排除。本文保留原始推导，独立引理须按其实际前提使用。

**定理。** [ $\mathsf{ML}(H)$ ](16-moving-limits.zh-CN.md) 蕴涵 $V_H$ 满足 ZF 且有无界多个满足[两色原则 $\Omega$](12-colour.zh-CN.md)的高度。实际可取得平稳多个。

修订版在 $M$ 上只用最终恒等的下标改动。凡是需要整个 $V_H$ 上的完整作用处，先限制到 $V_H$，再用[有界支持补全引理](15-bounded-support.zh-CN.md)补全。补全过程没有外加选择，故保持有关的参数不变性。

本篇分清两个不同角色。每次修改染色可加入高处的若干个指定参数。固定一次染色后，所有低处输入的指定结果则可当成一个函数，在下一次染色时使用。本证明只用固定有限次这样的选择。

## 1　两项工具

**编码。** 在 $M=V_{H+H}$ 作公式染色，得到[第 16 篇](16-moving-limits.zh-CN.md)的初等作用。只保留高度列及各图在 $V_H$ 上的限制，并记下输入 $P\subseteq V_H$。整张表可以作为 $M$ 的一个元素，因为下标、$P$、$f:H\to H$ 和单个输出的编码均只比 $H$ 高有限层。下一次要求新作用固定这张表时，要求的是固定这个集合，不需要把 $M$ 的整个真值关系当成 $M$ 的元素。

**向上搬运一个截断。** 取一组高处作用 $J$，标记点 $a=r_\delta$，且 $X\subseteq V_a$。对 $\gamma\ge\delta$，令 $p_\gamma$ 固定 $\delta$ 之前，把 $\delta+\eta$ 送到 $\gamma+\eta$。令

$$
\widehat X=\bigcup_{\gamma\ge\delta}J_{p_\gamma}(X).
$$

因这些平移可以继续在尾段复合，$J_{p_\gamma}(X)=\widehat X\cap V_{r_\gamma}$，特别 $\widehat X\cap V_a=X$。所有 $p_\gamma$ 都从某处开始为恒等。对固定的 $\gamma$，若 $\tau$ 充分大，则 $p_\gamma p_\tau=p_\tau$。因此 $J_{p_\gamma}$ 固定 $\widehat X$。详细地，可在其固定的共尾多个 $r_\tau$ 处检验两个子集的截断相等。更一般地，任何固定 $\delta$ 之前且在有界位置之后恒等的重排都固定 $\widehat X$。

若某个序数 $\beta<H$ 被所有 $J_{p_\gamma}$ 固定，就有 $\beta<a$，因为它们把 $a$ 搬到共尾多个高度。若 $D\in U$ 是 $H$ 的子集且被这些图固定，则 $a\in D$。理由是 $D$ 和大列的值域在 $U$ 中，取 $r_\gamma\in D$ 且 $\gamma>\delta$，沿 $J_{p_\gamma}$ 拉回。最后，若 $s:H\to H$ 被这些图固定，便有 $s[a]\subseteq a$，因为每个 $\xi<a$ 都被它们固定。

## 2　构造一个对所有低处谓词统一的带标记系统

第一次公式染色得到一张表 $T_0$，它对每个低处输入给出完整的 $V_H$ 重排作用。第二次公式染色要求固定 $T_0$。对每个低处谓词 $Z$，取第二次同时指定的那一组高处作用 $J$，它固定 $Z,T_0$。取 $h=r_0^J$。

对每个 $P\subseteq V_h$，按第 1 节用 $J$ 搬运到 $\widehat P$。取 $T_0$ 以 $(Z,\widehat P)$ 的标签编码为输入得到的作用，记为 $I^P$，高度列记为 $s^P$。输入与 $T_0$ 都被第 1 节的尾部平移固定，故 $I^P,s^P$ 作为编码也都被固定。

由第 1 节，$D_P=\{\xi:s^P_\xi=\xi\}\in U$ 给出 $s^P_h=h$。任意两个 $P,Q$ 的 $D_P,D_Q$ 同含 $h$，沿任一把 $h$ 送高的平移拉回「在像高度之前有交点」，即得在 $h$ 以下有交点。

作用 $I^P$ 保持输入中两个谓词，因此对 $t_h(\eta)=h+\eta$ 有

$$
I^P_{t_h}(P\cap V_{s^P_0})
=I^P_{t_h}(\widehat P\cap V_{s^P_0})
=\widehat P\cap V_h=P .
$$

这就得到 [ $K_Z(h,H)$ ](06-marked-reindex.zh-CN.md)。把它对每个 $Z$ 的输出记作 $T_K(Z)$。它同样可编码为 $M$ 的元素。每条输出轨道的不动点集仍在 $U$ 中。

## 3　第三次染色得到两色原则的外层字典

第三次公式染色固定 $T_K$。把 $V_H$ 上任意有限元组染色编码成一个低处输入 $c$，整张指定表在所有这样的 $c$ 上同时给出外层作用 $J^c$。记其高度列为 $r$。由[有界支持引理](15-bounded-support.zh-CN.md)恢复 $V_H$ 的字典。取最小不动下标 $\lambda$，所以 $r_\lambda=\lambda$。

对 $V_\lambda$ 的任意新染色 $Z$，用 $J^c$ 沿第 1 节从 $\lambda$ 搬运到 $\widehat Z$。取

$$
T_K(\widehat Z)=K_{\widehat Z}(h,H).
$$

右侧表示取出全部指定数据。它被从 $\lambda$ 出发的平移固定，故 $h<\lambda$。对每个 $P\subseteq V_h$，相应的列 $s^P$ 同样被固定，所以

$$
s^P[\lambda]\subseteq\lambda,\qquad s^P_\lambda=\lambda .
$$

后一式用的是 $D_P\in U$。把 $\lambda$ 的任意递增自映射在后面补成恒等，限制每个相应的 $I^P$ 到 $V_\lambda$。这是带正确临界点的初等作用，因为上述延伸固定下标 $\lambda$，对应图固定 $s^P_\lambda=\lambda$。谓词截断为 $Z$。从 $h$ 出发的平移在 $\lambda$ 以上本来就是恒等，故参数条件保留。

令 $v=J^c_{\sigma_\lambda}$ 为第 12 篇的插入图。$v$ 也固定 $T_K(\widehat Z)$，因为所用重排固定 $\lambda$ 以前并且从某处起恒等。于是

$$
v(D_P\cap\lambda)=D_P\cap v(\lambda)\ni\lambda .
$$

故 $D_P\cap\lambda$ 在 $\lambda$ 中平稳，且值域也通过插入检验。由[有界支持引理](15-bounded-support.zh-CN.md)给出各部小字典，$P$ 可用不低于 $h$ 的下标表示。所有的选择都是指定表的限制。所以 $\Omega(H)$ 成立，且对每个 $c$，第三次返回的作用的**最小不动下标**就是可用的切口。

## 4　第四次染色给出真正较低的模型

将第三次对 $c$ 的输出压成一张低阶表 $T_2$。第四次公式染色固定 $T_2$。取其任一行 $K$，记 $d=r_0^K$。对 $V_d$ 上任意有限元组染色 $c_0$，沿 $K$ 把它延到 $c$。于是 $J^c\restriction V_H$ 的整套数据被 $K$ 的尾部平移固定。

第 1 节给出该列把 $d$ 以下映到 $d$ 以下，且第 $d$ 项为 $d$。再由 $K_{\sigma_0}$ 搬运，得到该列在 $d$ 以下的不动下标集平稳。其最小不动下标 $\lambda$ 严格小于 $d$，因为它被整个尾部平移族固定。将 $J^c$ 限到 $V_d$ 后重建字典，仍保持 $c_0$。其 $\lambda$ 处的插入图与第 3 节的原图在 $V_d$ 上相同，因为对应的插入在 $d$ 以后不改变下标。

现在 $\lambda$ 以下的所有新染色、见证和插入检验都原样保留。对每个 $c_0$ 均得 $\Omega(d)$。整个命题关于 $d$ 的见证都在 $V_H$ 中，因为只需 $d$ 以上有限层的集合。第四次可把任一闭无界集当作低处输入，迫使 $d$ 落在其中。故

$$
\boxed{\mathsf{ML}(H)\ \Longrightarrow\
V_H\models\mathrm{ZF}+\text{有无界多个 }\Omega\text{ 高度}.}
$$

这个结论没有把 $\mathsf{ML}$ 本身反射下去。一次 $V_H$ 上的低阶指定表可以由下次作用固定，而涵盖所有高处染色的整张总表从未被假定存在。
