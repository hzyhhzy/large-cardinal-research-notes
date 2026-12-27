# 7　即使全表只作用在低处，配上同一缺口仍会失败

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

这里只需一个外部自图和一张低处全表。论证依赖[小源与共同不动点反证](../obstructions/05-reindex-collapse.zh-CN.md)给出的 $K$ 不可能性。

设 $d<L$ 是封闭高度，有 $j:V_L\to V_L$ 初等，临界点为 $d$。记 $U=\{A\subseteq d:d\in j(A)\}$。假设同时给每个 $P\subseteq V_d$ 一套作用在 $(V_d,\in,P)$ 上的有界重排 $I^P$ 及标号表 $s^P$，满足下标像、复合和首动临界点规则，并且

$$
D_P=\{i<d:s^P_i=i\}\in U.
$$

令 $e=j(d)$。把 $j$ 逐一作用于这些小系统，得到 $V_e$ 上的有界作用 $\widehat I^P=j(I^P)$，标号表 $\widehat s^P=j(s^P)$。于是

$$
\widehat s^P_d=d,\qquad
\{i<d:\widehat s^P_i=i\}=D_P.
$$

有界作用在 $V_e$ 上可由[第 1 篇第 1.4 节](01-deleting-vertices.zh-CN.md)补齐为全作用。原有界作用保持 $j(P)$。特别地平移 $t_d$ 把 $\widehat s^P_0=s^P_0$ 送到 $d$，故

$$
\widehat I^P_{t_d}(P\cap V_{s^P_0})
=\widehat I^P_{t_d}(j(P)\cap V_{s^P_0})
=j(P)\cap V_d=P .
$$

各 $D_P$ 两两相交，整个构造对 $P$ 同时有效。于是得到了[第 6 篇](../main/06-marked-reindex.zh-CN.md)已被排除的 $K(d,e)$，矛盾。

此处不需要原先规定高处作用或任意高处挑战，也不需要在 $V_L$ 上要求 $j$ 固定那个测度。此前尝试在第 2 篇仅把内层活动范围改成 $V_d$ 而保留全重排和同一缺口，这个版本因此同样失败。[第 2b 篇](02b-bases.zh-CN.md)已把这两个附加要求同时撤掉。
