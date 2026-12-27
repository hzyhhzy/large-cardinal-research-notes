# 93　一列同高模型中，同一个 a 的新上界逐段提高而外部大小不变

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[91](91-the-previous-rank-ceiling-becomes-the-first-disagreement.zh-CN.md) 的 q、a、k、K。所有下标先取到 a 为止。本篇使用正常的线性迭代，下一篇在这列模型之间给出另一种不沿首张图搬运的比较。

## 一　线性迭代适用的范围

取

$$
     (N_\xi,q_\xi),\qquad i_{\xi\eta}:N_\xi\prec N_\eta
                         \quad(\xi\le\eta\le a)
$$

为从 $(V_d,q)$ 出发的线性迭代。$N_{\xi+1}=N_\xi$，$i_{\xi,\xi+1}=q_\xi$，下一张图由应用给出，极限处取直接极限。所用事实见 [Schlutzenberg，Reinhardt cardinals and iterates of V，引理 3.3](https://arxiv.org/pdf/2002.01215#page=6)。该引理处理带自图谓词的 ZF，给出各阶段的良基性、对展开语言的初等性和从任意中途阶段重新计算尾部的相容性。

这里说明集合高度的细节。d 封闭，故 $V_d$ 带 q 谓词仍满足相应的分离和替换。域内一张集合的像秩由 d 的封闭性控制。因此可在 $(V_d,q)$ 使用上述引理。就任意给定的有界输入，先取超过它的 q 固定极限段。各步只用该段往后搬运所得的段和其上图的限制，直接极限的有界部分是有秩证书的集合坍缩。这样的计算在内部模型与外部之间绝对。因而所取各阶段是实际良基的同高传递 ZF 模型，且

$$
                       N_\eta\subseteq N_\xi\qquad(\xi\le\eta).
$$

对包含关系，从 $N_\xi$ 重新作余下的迭代即可。每个有界坍缩都在 $N_\xi$ 内。每阶段高度至少 d 来自序数不减，上界来自有界坍缩属于 $V_d$。这是对引理的有界应用，不需 $V_d$ 具有一张自身真值谓词。

令

$$
 c_\xi=i_{0\xi}(c),\quad a_\xi=i_{0\xi}(a),\quad
 k_\xi=i_{0\xi}(k),\quad K_\xi=i_{0\xi}(K).
$$

于是 $c_\xi=\operatorname{crit}(q_\xi)$，$k_\xi$ 在 $N_\xi$ 中正则，$q_\xi[k_\xi]\subseteq k_\xi$，$q_\xi$ 在 $[k_\xi,K_\xi)$ 无不动点，且

$$
      K_\xi=K_{a_\xi}^{N_\xi},\qquad
      K_{\xi+1}=K_\xi,\qquad k_{\xi+\omega}=K_\xi
\tag{1}
$$

在式中涉及的阶段存在时成立。末式是在 $N_\xi$ 内作 91 第一节的同一计算。

## 二　低于正则闭包点的控制

下述一般观察也能在每个 $N_\xi$ 内使用。若 $\mu$ 为起始模型的不可数正则基数，$q[\mu]\subseteq\mu$，则对任意 $\eta<\mu$，

$$
                         i_{0\eta}[\mu]\subseteq\mu .
\tag{2}
$$

归纳证明。若在 $\eta$ 成立，因 $i_{0\eta}[\mu]$ 共尾于 $\mu$，且
$q_\eta i_{0\eta}=i_{0\eta}q$，可知 $q_\eta[\mu]\subseteq\mu$，得后继步。若 $\eta$ 极限，固定 $\alpha<\mu$，在起始模型中取 $\beta<\mu$ 高于所有 $i_{0\nu}(\alpha)$，$\nu<\eta$。这是可能的，因为 $\eta<\mu$。$i_{0\eta}(\alpha)$ 的全部前驱由 $\eta\times\beta$ 的子集编号，所以仍小于 $\mu$。

若还要求 $q(\mu)=\mu$，则 $i_{0\eta}(\mu)=\mu$ 对每个 $\eta<\mu$ 成立。后继步直接。极限时由此前各层表示，任一前驱在某层 $\xi$ 的代表 $\alpha$ 小于 $\mu$。该层也认为 $\mu$ 正则且 $q_\xi(\mu)=\mu$，在该层用 (2) 便知前驱本身仍小于 $\mu$。

应用于 a 得

$$
                           a_\xi=a\qquad(\xi<a).
\tag{3}
$$

应用于 $k_\xi$ 时它不是固定点，但在任一极限阶段 $\lambda\le a$，每个 $k_\lambda$ 的前驱可写成 $i_{\xi\lambda}(\alpha)$，$\alpha<k_\xi$。在 $N_\xi$ 中用 (2)，余下长度至多 a，小于 $k_\xi$，故该前驱小于 $k_\xi$。因此

$$
     k_\lambda=\sup_{\xi<\lambda}k_\xi,\qquad
     c_\lambda=\sup_{\xi<\lambda}c_\xi .
\tag{4}
$$

临界点的等式更直接，因 $c_\xi$ 以下的所有序数从第 $\xi$ 层起不再移动。由于 $c_\xi<a$ 对所有 $\xi<a$ 成立，且严格递增，$c_a=a$，故 $a_a>a$。固定同一 a 的比较只写到严格小于 a。

## 三　同一个外部基数区间里的长列

对 $\gamma<a$ 写

$$
                         W_\gamma=N_{\omega\cdot\gamma},\qquad
                         L_\gamma=K_{\omega\cdot\gamma}.
$$

于是

$$
\begin{gathered}
           W_0=V_d,\qquad W_1=W,\qquad
               W_\eta\subseteq W_\gamma\quad(\gamma<\eta<a),\\
  \boxed{\quad L_\gamma=K_a^{W_\gamma},\qquad
             K=L_0<L_\gamma<L_\eta<K^+
                      \quad(0<\gamma<\eta<a).\quad}
\end{gathered}
\tag{5}
$$

严格性用 $L_\gamma=k_{\omega\cdot(\gamma+1)}<K_{\omega\cdot(\gamma+1)}$，再用序数不减。这里 $K^+$ 是外部后继基数。

证明最后的上界。每个 $K_\xi$ 以下的序数均可单射编码为一条有限的阶段号序列及一个 K 以下的序数。后继阶段不改 $K_\xi$。极限阶段取可表示此值的最小前一层，代表因单射性唯一，且在该层上界以下。然后在前一层继续。阶段号严格下降，所以每个码都有限。由 $(a+1)^{<\omega}\times K$ 的基数为 K 即得上界。此证明没有同时选择各阶段的基数双射。

在 $W_\eta$ 中，每一个 $L_\gamma$，$\gamma<\eta$，都正则，而 $L_\eta$ 可数共尾。前一断言因为 $L_\gamma$ 在 $W_{\gamma+1}$ 中即为正则，此后内模型不会新增较短共尾函数。后一断言由原先的 K 可数共尾沿 $i_{0,\omega\cdot\eta}$ 搬运。在极限下标 $\eta$ 还有

$$
                       \sup_{\gamma<\eta} L_\gamma
                  = k_{\omega\cdot\eta}< L_\eta ,
$$

且中间的序数也在 $W_\eta$ 内正则。这条列是外部同时给定的，不要求成为任一较晚模型中的集合。

于是从第二座模型起，每一座都在外部 K 的同一基数区间中加入一个更高的秩上界。到达新模型时，以前的上界全部正则。没有改动 a，也没有另选一套外部首跳族。
