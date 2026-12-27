# 162　一个高度上的单值正规测度，同时给出全高自图和它的真实应用平方根

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

与已有结果的关系见 [Goldberg–Schlutzenberg，定义 4.10、引理 4.11](https://arxiv.org/pdf/2006.01103#page=21)。他们的 pre-Reinhardt 超滤已用初等子结构、满高度坍缩、细性与对角交正规性，并已给出低两层函数商的计算。本文第一节从满高度的外延坍缩、细性和单值正规性恢复这些条件。下文重写函数商计算以便把它用于 [163](163-a-single-law-supporting-both-ambient-rows-and-their-roots.md) 的平稳族，未主张原有超滤刻画为本文新结果。

不同于 [161](161-reconstructing-a-global-map-from-a-tower-with-single-valued-normality.md) 使用的整塔，本篇只给一张全域超滤，样本的坍缩已经有整个环境高度。得到的测度同时实现下列三件事。

* 它对所有样本内取值的多值关系有正规性。
* 样本本身给出全高初等自图，几乎每张都是同一个固定图的应用平方根。
* 任何预先给定的全高谓词，都几乎处处在样本图自然延长的值域中。对这些高一层的值域，仍有任意单值函数的正规性。

## 一　原则里没有图

在 ZF 中取封闭 $\Lambda$，在 $\mathcal P(V_\Lambda)$ 上有一张超滤 $\mathcal U$。要求

1. 对每个 $x\in V_\Lambda$，几乎处处 $x\in M$。任何几乎处处取值于 $M$ 的函数几乎处处为常值。
2. 几乎每个 $(M,\in)$ 外延，传递坍缩正是 $V_\Lambda$。

仍记 $\pi_M:M\cong V_\Lambda$，$q_M=\pi_M^{-1}$。允许主超滤以便先陈述一般结论。非主情形在第三节中区分。

**多值正规性。** 若 $E(M)\subseteq M$ 几乎处处非空，取

$$
        F(M)=\{u:q_M(u)\in E(M),\
                     \operatorname{rank}(u)\text{ 在这些原像中最小}\}.
$$

它是 $V_\Lambda$ 的一个元素，因为每个 $M$ 处只用一个秩上的原像，且 $\Lambda$ 为极限。故 $q_M(F(M))$ 由单值正规性几乎处处是固定 $Y$。由 $F(M)\ne\varnothing$ 得 $Y\ne\varnothing$，取一个 $y\in Y$。由细性几乎处处 $y\in M$，于是 $\pi_M(y)\in F(M)$，即 $y\in E(M)$。这一步不要求最小秩随 $M$ 变化时有共同界。

由坍缩同构可归纳自然数的像包含所有较早自然数的相应像，但在样本初等性尚未确定时，不能直接假定 $q_M(n)=n$ 对所有 $n$ 同时成立。因此先对每个固定公式作 Tarski–Vaught 检验。若对某公式的检验失败于大集，则用上段多值正规性逐个固定样本内的有限个失败参数，再取外部的一项见证，以细性使它落入样本，矛盾。对任意预给有限个谓词亦然。故对任意有限公式表，这些公式几乎处处都正确。

特别用单个关于 $\omega$ 及其标准序的检验。几乎处处 $q_M(\omega)=\omega$，且 $q_M$ 保持零及任意自然数的后继。于是一次得到 $\omega\subseteq M$。任给一列大集，若交集不大，取首个失败位置用单值正规性，矛盾。所以 $\mathcal U$ 可数完备。对所有公式再取一次可数交，得

$$
         M\prec V_\Lambda,\qquad q_M:V_\Lambda\prec V_\Lambda
                     \quad\mathcal U\text{ 几乎处处}.                 \tag{1}
$$

对带任意固定谓词的初等子结构也成立，原像处的谓词是相应的集合原像。

## 二　固定图和高一层的真值

由单值正规性定义

$$
            j(x)=\text{几乎处处的 }q_M(x)\qquad(x\in V_\Lambda).
$$

由 (1) 对任意给定的有限参数取交，得 $j:V_\Lambda\prec V_\Lambda$。

给 $Y\subseteq V_\Lambda$，记 $Y_M=q_M^{-1}[Y]$，并将 $j^+,q_M^+$ 定义为有界截段像的并。则

$$
                            q_M^+(Y_M)=Y
                                  \quad\text{几乎处处}.                \tag{2}
$$

若失败，因 $M\cap\Lambda$ 共尾于 $\Lambda$，可对每个这样的 $M$ 取一个 $\beta\in M\cap\Lambda$，使等式在 $V_\beta$ 上已失败。用多值正规性取固定的 $\beta$。由细性，$Y\cap V_\beta\in M$ 也几乎处处成立。它的坍缩正是 $Y_M\cap V_{\pi_M(\beta)}$，与失败矛盾。这里的共尾性来自 $q_M$ 把全部 $\Lambda$ 内的序数严格递增地映入 $\Lambda$，没有对 $\Lambda$ 多个大集取交。

更一般地，对任何给定的表 $M\mapsto Z_M\subseteq V_\Lambda$，有唯一
$Z\subseteq V_\Lambda$ 使 $q_M^{-1}[Z]=Z_M$ 几乎处处。取

$$
                   Z=\{x:x\in q_M[Z_M]\text{ 几乎处处}\}.
$$

若有大集上的不同，以多值正规性在其对称差的 $q_M$ 像上取固定的 $x$，与定义矛盾。唯一性由细性。因此对任意表 $M\mapsto Z_M$，

$$
                         q_M^+(Z_M)=Z
                                       \quad\text{几乎处处}.           \tag{3}
$$

这既是上一层单值正规性，也证明了每张局部谓词表都由同一个高端谓词表示。

对常值表 $Z_M=Y$，(3) 的 $Z$ 正是 $j^+(Y)$。逐个 $\alpha<\Lambda$ 比较到 $V_{j(\alpha)}$ 的截段，用 $q_M(\alpha)=j(\alpha)$ 及 $q_M(Y\cap V_\alpha)=j(Y\cap V_\alpha)$ 几乎处处成立即可。

于是 $j^+$ 保持所有 $\Sigma^1_1$ 真值，允许任意谓词及第一类参数。首先，对任意给定第一类公式和固定的高端谓词参数，(1) 的带谓词版本给出其真值与局部原像处真值几乎处处相同。对各参数 $j^+(Y)$，其原像在几乎处处为 $Y$，由常值表的结论。若有额外存在谓词量词，目标端的一张实际见证可随同全部固定参数拉回到某个样本上。反向则将见证也当作固定参数一起送出。这只是一块存在谓词量词的结论。

## 三　平方根公式

以全图的有序对编码为谓词。取第二节的表 $Z_M=q_M$，其几乎处处常值像恰好是 $j$。事实上对任何固定 $x,y\in V_\Lambda$，由 (1) 与细性，几乎处处

$$
 \begin{aligned}
  \langle x,y\rangle\in q_M^+(q_M)
    &\ \Longleftrightarrow\ q_M(\pi_M(x))=\pi_M(y)\\
    &\ \Longleftrightarrow\ q_M(x)=y
     \ \Longleftrightarrow\ j(x)=y .
 \end{aligned}
$$

因为 (3) 已给**整张图**的常值，这些逐点等价足以判定该常值。即

$$
                   \boxed{\qquad q_M\cdot q_M=j
                                \quad\mathcal U\text{ 几乎处处}.\qquad}   \tag{4}
$$

若 $j$ 是恒等图，(4) 迫使几乎每个 $q_M$ 都是恒等图，因非平凡自图的应用平方仍非平凡。于是 $\mathcal U$ 为集中在 $V_\Lambda$ 上的主超滤。反向由细性可知主超滤只有这一种。

在非主情形，记

$$
       d=\operatorname{crit}(j),\qquad
       a_M=\operatorname{crit}(q_M),\qquad
       B_M=U_{q_M},\qquad D=U_j .
$$

由 (4) 对临界点与导出测度取像，几乎处处

$$
                  a_M<d,\qquad q_M(a_M)=d,\qquad
                     q_M(B_M)=D,\qquad M\cap V_d=V_{a_M}.             \tag{5}
$$

其中测度等式只用有界段
$q_M(q_M\restriction V_{a_M+1})=j\restriction V_{d+1}$。
并且

$$
                        (M\mapsto a_M)_*\mathcal U=D .
$$

确实 $a_M\in X\subseteq d$ 当且仅当 $d\in q_M(X)$，右端几乎处处等价于 $d\in j(X)$。由 (5)，在 $V_d$ 内编号的任意大集族也可同时取交。因为 $V_{a_M}$ 包含其指标集合的各元素这一点几乎处处成立，若交不大便可在失败指标上使用多值正规性。

对任一给定的初等自图 $t:V_\Lambda\prec V_\Lambda$，还有

$$
      \exists s_M:V_\Lambda\prec V_\Lambda\quad q_M\cdot s_M=t
                              \quad\mathcal U\text{ 几乎处处}.          \tag{6}
$$

以 $t$ 为固定谓词，(1) 的带谓词版本使 $M$ 对 $t$ 封闭，且其坍缩得到的局部图为初等自图。后一点逐个公式检验 $\forall\vec x\ (\varphi(\vec x)\leftrightarrow\varphi(t\vec x))$，再取可数交即可。局部图 $s_M$ 恰为 $q_M^{-1}[t]$，故 (2) 给 (6)。由 (5)，(4)、(6) 可同时对任意以 $V_d$ 内集合编号的给定自图族成立。对 $t=j$ 时局部解正是 $q_M$。

## 四　高一层的选择问题

把 $M$ 送到 $M^+=\operatorname{ran}q_M^+\subseteq V_{\Lambda+1}$。由 (2)、(3)，所得推前超滤仍细且单值正规，传递坍缩为 $V_{\Lambda+1}$。其逆坍缩是 $q_M^+$，因为自然延长保持且反映原子等式和成员关系，可在各有界段上验证。由第一节的证明，所有候选值若位于 $V_\Lambda$ 中，便已有多值正规性。若它们全部是 $V_\Lambda$ 上的无界谓词，最小秩可能等于 $\Lambda$，全体最小秩原像的集合未必属于 $V_{\Lambda+1}$。本篇没有从 (3) 推出这种多值正规性。

若额外给出任意表 $E(M)\subseteq V_{\Lambda+1}$ 非空时在某个大集上有选元函数，则 (3) 立即给高一层多值正规性。此时也有

$$
                       j^+:V_{\Lambda+1}\prec V_{\Lambda+1}.
$$

证明在同构的函数商上归纳全部公式，存在量词由给定的选元条件处理。这里的额外选择只针对这张测度。下一篇将核对一个高处来源，以及如何不在原则中指明 $j$ 就把一个实际平稳族联到这些应用根上。
