# 96　低处的回应图必逃出某些很大的编码族

> [主线索引](README.md) · [研究总览](../README.zh-CN.md)

使用[第 87 篇](87-separating-subsets.zh-CN.md)中两个不同超滤给出的新子集。这个结果针对[条件模型](90-club-without-powerset.zh-CN.md)背后的外部图，也能在只保留 $V_\lambda$ 的弱模型内局部使用。

## 一　任意晚的尾项都复原不了原图

先在 ZF 下设 $\lambda$ 封闭，$q:V_\lambda\to V_\lambda$ 初等，且 $p$ 是 $(V_\lambda,\in,q)$ 的初等自图。记

$$
\nu=\sup_{n<\omega}q^n(\operatorname{crit}(q)),\qquad
h=\operatorname{crit}(p)>\nu,\qquad Q_n=q^n\cdot q.
$$

点乘是把低处限制取像后作并，故 $Q_0=q$。假设 $q[h]\subseteq h$，不预设 $q(h)=h$。令

$$
B(Q_n,h)=\{Q_n(f)(x): f\in V_\lambda,\ x\in V_h,\
                       Q_n(f)\text{ 在 }x\text{ 处有定义}\}.
$$

**引理。** 凡 $Q_n(h)=h$，就有 $q\restriction V_h\notin B(Q_n,h)$。

$p$ 保持 $Q_n$ 作类谓词，$\operatorname{crit}(Q_n)<h$。第 87 篇对 $Q_n,p$ 给出

$$
\operatorname{Fix}(Q_n)\cap h\notin B(Q_n,h).
$$

但 $B(Q_n,h)$ 对在 $V_\lambda$ 内用其中有限个参数唯一指明的运算封闭。把有限多个输入配成一组，在原来的函数上逐点计算唯一输出，无解或不唯一处置为空集。再沿 $Q_n$ 取像求值即可。$h$ 和自然数在此集合内。

若 $q\restriction V_h$ 在里面，计算其第 $n$ 个应用尾项就得到 $Q_n\restriction V_h$。在此用的是 $q[h]\subseteq h$，从而 $q[h]$ 在 $h$ 共尾。具体地，对任意 $\xi<h$，$q\restriction V_\xi$ 属于 $V_h$，逐次把它沿 $q\restriction V_h$ 搬运 $n$ 次得到 $q^n(q\restriction V_\xi)$，取并即可。故同样算出上式所排斥的不动点集，矛盾。最终固定 $h$ 的论证见[第 83 篇](83-synchronous-tails.zh-CN.md)。

## 二　一个给定谓词的所有回应都逃出其各个截面

假设对任意初等 $q:V_\lambda\to V_\lambda$ 及任意高度界，存在保持 $q$ 的自图 $p$，其临界点高过此界并属于 $q$ 的闭点集。只需对所用的 $q$ 作此假设。totally Reinhardt 或第 90 篇中的低处谓词条件均足够。

给任意 $A\subseteq V_\lambda$，令 $A_x=\{y:\langle x,y\rangle\in A\}$，$x\in V_\lambda$。若非平凡 $q$ 保持 $A$，则

$$
\boxed{\quad q\ne A_x\quad\text{对所有 } x\in V_\lambda.\quad}
$$

这里把图看成有序对集。反设 $q=A_x$。取上面的 $p$，$h$ 大于 $\operatorname{rank}(x)+\omega$ 及 $\nu$，且 $q[h]\subseteq h$。取 $n$ 使 $Q_n(h)=h$，则 $Q_n$ 仍保持 $A$，所以 $Q_n(A\cap V_h)=A\cap V_h$。$x\in V_h$ 可作 $B(Q_n,h)$ 的输入，因而 $q\restriction V_h$ 可在该集合中从这个固定截段和 $x$ 读出，违反第一节。以上只用实际秩段内的代数，故在无幂集理论中只要 $V_\lambda$ 存在、正则封闭并有相应自图，其结论仍然适用。

## 三　对向上提升的图，排除全部低参数加序数定义

在外部 ZF 中取 $W=V_\theta\models\mathrm{ZF}$，$\theta>\lambda$。设 $s:W\to W$ 初等，$s(\lambda)=\lambda$，其限制 $q=s\restriction V_\lambda$ 非平凡，且如第二节一样有任意高的保 $q$ 自图。对 $s$ 要求在 $\theta$ 中有任意高的不动点。这在 $\theta$ 封闭时成立，也可使用[第 125 篇](../extensions/125-one-uplift.zh-CN.md)的上延先在原目标取尾项。

**定理。** $q$ 不能在 $W$ 中由任意有限多个序数和任意有限多个 $V_\lambda$ 中的参数唯一定义。

否则合并这些低参数为 $x$。取 $p$ 的临界点 $h$ 如第二节，改在 $W$ 上取应用尾项 $s_n$。对固定不动高度的限制作像即可，$s_n\restriction V_\lambda=Q_n$。取 $n$ 充分大使 $s_n$ 固定 $h,\lambda$ 及给定的全部序数。设定义 $q$ 用到的公式为 $\varphi$。在 $W$ 中定义 $f:V_h\to\mathcal P(V_h)$ 为将低参数变量代入原公式，再从唯一解读取其图在 $V_h$ 内的部分，无唯一解时置空。该函数的秩低于 $\lambda$。因 $s_n$ 固定全部定义参数，$Q_n(f)=s_n(f)=f$。于是 $q\restriction V_h=f(x)=Q_n(f)(x)$，违反第一节。这里也能把定义中额外允许的谓词参数放宽至被 $s_n$ 固定的集合。

这个结论说明第 90 篇的构造把 $V_{\lambda+1}$ 的成员作为低参数有实际原因。把同样的上延图限制回来，不能指望其图本身只依靠 $V_\lambda$ 中的参数和序数就能恢复。它没有排除在另一个内模型中存在来源不同的图。

## 四　序数长的整张表也不够，连上延假设都可省掉

**定理。** 在 ZF 去掉幂集但保留替代和分离的理论中，假设 $\lambda$ 是 club Berkeley，且实际的 $V_\lambda$ 存在。给定任何序数 $\tau$ 及一张表 $\langle A_\xi:\xi<\tau\rangle$，$A_\xi\subseteq V_\lambda$。则有非平凡初等自嵌入 $q:V_\lambda\to V_\lambda$，不能由表中任何谓词的任何一个截面给出。还可令 $q$ 保持任意预先指定的一个谓词，且临界点落在预先指定的闭无界集内。

换言之，即使全体这样的图在一个集合中，也不可能由 $\tau\times V_\lambda$ 的一个子集满射覆盖。只需对任意给定的表作替代，不假定 $V_{\lambda+1}$ 存在。

**证明。** 由 club Berkeley，可以在 $V_\lambda$ 上得到任意高临界点的保谓词自图，并把临界点放进任意给定的闭无界集。做法是在含有 $V_\lambda,\lambda$ 及给定参数的传递集外加顶端标签，再限制所取得的嵌入。$\lambda$ 的封闭性也可直接得到。给定 $\xi<\lambda$，若 $f$ 从 $V_\xi$ 的子集共尾映到 $\lambda$，因 $\lambda$ 正则，将每个函数值换成它在值域中的位置，便得到一张真正的满射。取固定该满射、临界点高于 $\xi$ 的自图。所有输入均固定，这便迫使 $\lambda$ 以下每个序数都固定，矛盾。

令 $E$ 为在表中某个截面出现的非平凡 $V_\lambda$ 初等自图的集合。它由分离和替代形成。对 $r\in E$ 计算 $r_n=r^n\cdot r$，记录

$$
B(r)=\{\xi<\tau:r_n^+(A_\xi)\ne A_\xi\text{ 对无穷多个 }n\text{ 成立}\}.
$$

这是一张定义在集合上的记录。再记录 $r\mapsto r^+(r)$、每个 $(r,n)\mapsto r_n$、$(r,n,\xi)\mapsto r_n^+(A_\xi)$。

用一次 club Berkeley 取包含这些全部数据的传递集上的初等自图 $v$，固定各张表、$E$、$\lambda,V_\lambda$ 以及想要的额外参数。取 $q=v\restriction V_\lambda$。对传递集中本来就有的每个 $A\subseteq V_\lambda$，都有

$$
v(A)=q^+(A).
$$

为确保所有截段求值可直接使用，把本节各表涉及的谓词及它们的截段操作一起放入传递集即可。也可对每个 $\xi<\lambda$ 直接用 $A\cap V_\xi\in V_\lambda$。

反设 $q\in E$，记 $Q_n=q^n\cdot q$。则 $v(q)=Q_1$，且 $v(Q_n)=Q_{n+1}$，因为 $Q_n$ 是按 $q$ 的有界截段反复搬运得到，$q^+(Q_n)=Q_{n+1}$。又 $Q_1$ 自己的尾项序列就是 $\langle Q_{n+1}:n<\omega\rangle$，后一个等式也可由沿 $v$ 搬运所记的表直接得到。故

$$
v(B(q))=B(Q_1)=B(q).
$$

若这集合非空，最小元 $\xi$ 被 $v$ 固定，故 $Q_0^+(A_\xi)=A_\xi$。对记录的求值表反复沿 $v$ 搬运，得到对所有 $n$ 都有 $Q_n^+(A_\xi)=A_\xi$，矛盾。

于是给定表中一个能读出 $q$ 的位置 $\xi$，所有充分晚的 $Q_n$ 都保持 $A_\xi$。设 $q=(A_\xi)_x$。取保持 $q$ 的 $p$，$h=\operatorname{crit}(p)$ 大于 $\nu,\operatorname{rank}(x)+\omega$ 且 $q[h]\subseteq h$。取一项同时固定 $h$ 且保持 $A_\xi$ 的 $Q_n$，便如第二节一样从 $x,A_\xi\cap V_h$ 读出 $q\restriction V_h$，与第一节矛盾。证毕。

在 ZF 的条件模型背景下，若 $V_{\lambda+1}$ 存在，即可取一个给出所有 $\mathrm{OD}_{V_\lambda}$ 谓词的外部名字表，只要这张表本身也在接受 Berkeley 测试的宇宙中。若表仅存在于外部，又无向上提升，不能直接应用本节。

## 五　连 $\mathcal P(\lambda)$ 都不能如此编码

**加强。** 第四节的条件下，给任意序数 $\tau$ 与任意表 $A:\tau\to\mathcal P(V_\lambda)$，存在 $Y\subseteq\lambda$ 满足 $Y\ne (A_\xi)_x$ 对所有 $\xi,x$ 成立。

证明需要先处理上一节中 $q$ 可能没有进入 $E$ 的问题。对任意 $V_\lambda$ 上的非平凡自图 $r$，令

$$
Z(r)=\{\langle n,\alpha\rangle:n<\omega,\ \alpha<\lambda,\
                  (r^n\cdot r)(\alpha)=\alpha\}.
$$

把 $Z(r)$ 用固定的序数配对编码到 $\lambda$，并保证任意不可数初始序数 $h<\lambda$ 都对编码和解码封闭。可用按最大坐标和字典序的排列。

预先形成表中所有恰为 $\lambda$ 子集的截面的集合 $D$。若其中有 $Y$，令 $b(Y)$ 为最小的 $\xi$，使某个 $(A_\xi)_x$ 是 $\lambda$ 的子集，并且它与 $Y$ 解码后的两条序列在各自删去有限项后完全相同。这个关系是等价关系，故 $b$ 在每个等价类上常值。$D,b$ 都是集合。

取固定 $A,D,b,\lambda,V_\lambda$ 的充分大传递集上的 $v$，记 $q=v\restriction V_\lambda$。若 $Z(q)$ 的编码 $Y$ 在 $D$，则 $v(Y)$ 的第 $n$ 行是 $Q_{n+1}$ 的不动点集，因为 $q^+(Q_n)=Q_{n+1}$。逐段检验时只要把 $Y$ 的每一行限制到 $\xi<\lambda$，再沿 $v$ 搬运到 $q(\xi)$ 即可，**无需 $q$ 本身作为元素在 $v$ 的域内**。于是

$$
v(b(Y))=b(v(Y))=b(Y).
$$

令 $\zeta=b(Y)$。$A_\zeta$ 被 $v$ 固定，故所有 $Q_m$ 都保持它。某一截面 $(A_\zeta)_x$ 的解码序列在删去有限前项后，与 $Z(q)$ 的某条尾列相同。

取 $p$ 如上，$h$ 超过 $x$ 所需的秩和 $\nu$。取充分大的 $m$，使 $Q_m(h)=h$，且某个自然数行号所代表的正是第 $m$ 行的不动点集。于是由 $A_\zeta\cap V_h,x$ 以及该行号即可读取

$$
\operatorname{Fix}(Q_m)\cap h\in B(Q_m,h).
$$

第 87 篇给出矛盾。故 $Y\notin D$。

本节只要求 $V_\lambda$ 存在，不要求 $\mathcal P(\lambda)$ 存在或全体自图形成集合。即便 $\mathcal P(\lambda)$ 存在，它也不可能被任何 $\tau\times V_\lambda$ 的一部分满射。
