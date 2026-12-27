# 88　两张相容图强迫出现整列同平方的根

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

在[第 87 篇](87-separating-subsets.zh-CN.md)的情形，设 $p$ 保持 $q$，$h=\operatorname{crit}(p)$ 高于 $q$ 的临界列，$q(h)=h$，$L=p(h)$。这里保持指保图谓词的初等性。用 $a\cdot b=\bigcup_\xi a(b\restriction V_\xi)$ 表示应用。每次涉及有限多张图时都可在它们共同固定的任意高极限秩段上直接作集合运算。特别地 $p\cdot q=q$。

记

$$
Q=q\cdot q,\qquad P=q\cdot p,\qquad r=P\cdot q.
$$

则

1. $r$ 与 $q$ 在 $V_h$ 上相同，临界列相同。
2. $r\cdot r=Q$，甚至 $r\cdot Q=q\cdot Q=Q\cdot Q$。
3. 存在 $\eta\in[h,L)$ 满足 $r(\eta)>\eta=q(\eta)$。并可指定 $\eta$ 为第 87 篇中最后一个在首次移动之前的测试序数。

前两点因 $\operatorname{crit}(P)=q(h)=h$ 及左分配律

$$
r\cdot r=P\cdot Q=q\cdot(p\cdot q)=q\cdot q.
$$

第三点令 $A=\operatorname{Fix}(q)\cap h$。有

$$
P(A)=\operatorname{Fix}(r)\cap L,\qquad
p(A)=\operatorname{Fix}(q)\cap L
$$

且第 87 篇已证 $\eta\in p(A)\setminus P(A)$。

## 不作任何选择便有无穷多根

令 $h_i=p^i(h)$，$p_i=p^i\cdot p$，其中 $p^i$ 为普通复合。则 $p_i$ 保持 $q$，临界点为 $h_i$，把它送至 $h_{i+1}$。又 $q(h_i)=h_i$。故

$$
r_i=(q\cdot p_i)\cdot q
$$

都是 $Q$ 的根，在 $V_{h_i}$ 上等于 $q$，却在某一 $\eta_i\in[h_i,h_{i+1})$ 移动 $q$ 的不动点。可取 $\eta_i=p^i(\eta)$。它们两两不同，$p\cdot r_i=r_{i+1}$。所有这些图还保留 $p,q$ 所共同保留的附加谓词，在共同固定高秩段上先把谓词看成集合即可。这里要求谓词保持有充分的初等性。

## 逐点任意高的分歧

若顶层 $\Lambda$ totally Reinhardt，给定非平凡低图 $a$，逐个取临界点 $h$ 任意高且保持 $a$ 的图 $p$。对充分晚的尾项 $q=a^m\cdot a$ 都有 $q(h)=h$。由 $\Lambda$ 的正则性，某个固定的 $m_0$ 使得对每个 $m\ge m_0$，满足此条件的 $h$ 无界。于是每一张这样的 $q$ 都是其平方的根集中的非孤立点，且每一个给定的有限高度要求上方都还有上述整列分歧。

这里使用的是无界多个位置分别有见证。不能替换为一张选取所有分歧的表。
