# 103　两张外图拼成一个方块，给出 12 与更长的 10 之间的两步反射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这条路线不使用 [100](100-extensionality-and-elementary-hulls.md) 的外延性假设。只用 [12](12-return-of-the-jump-set.md) 同一族中的两个不同跳点，就能使较短图的整个第一幂集作用成为较长图在中间高度的截段。这一关系既能向下反射成大量方块，又直接给出方块内的真实初等包含。

## 一　单个方块的数据

令

$$
             \theta=\omega\cdot2,\qquad
             \xi=\theta+1,\qquad \nu=\omega\cdot3 .
$$

取封闭高度 $a<\gamma<b<\Delta$。称以下数据为 $\mathsf{Fork}(a,\gamma,r,p)$：

$$
 \begin{gathered}
   r:V_{a+\xi}\prec V_{\gamma+\xi},
                 \qquad\operatorname{crit}(r)=a,\qquad r(a)=\gamma,\\
   p:V_{\gamma+\nu}\prec V_{\Delta+\nu},
           \qquad\operatorname{crit}(p)=a,\quad p(a)=b,\quad p(\gamma)=\Delta,\\
   \boxed{\quad r(X)=p(X)\cap V_\gamma\quad(X\subseteq V_a),\qquad
           \gamma\in p(Y)\iff a\in p(Y)\quad(Y\subseteq a).\quad}
                                                               \tag{1}
 \end{gathered}
$$

还要求 $P(a,U_r)$，见 19 第一节。由 (1) 有 $U_r=U_p$，记这同一测度为 $D_a$。

$\mathsf{Fork}^+$ 只把 $p$ 的两端再各加一个后继层，仍用 (1)。小图 $r$ 的整张图形在 $V_{\gamma+\nu}$ 内。因而大图还产生一个真正的第四边 $q=p(r)$，并有

$$
       q:V_{b+\xi}\prec V_{\Delta+\xi},\qquad
       \operatorname{crit}(q)=b,\qquad q(b)=\Delta,\qquad
            p\,r=q\,(p\restriction V_{a+\xi}).
                                                               \tag{2}
$$

所有等式都是通常的函数等式。这里方块的关键检验是 (1)，(2) 由初等性得到。

## 二　从同一族两个跳点得到完整方块

设 12 的一次响应给出共同临界点 $a$、共同临界点测度 $D_a$，且由该篇的 (R) 保证 $P(a,D_a)$。取这个响应中任意 $i<j$，令

$$
                   \gamma=i(a),\quad b=j(a),\quad \Delta=j(\gamma).
$$

严格有 $\Delta>b$，因为 $\gamma>a$。各高度封闭，由原自图的初等性得到。令

$$
                     r=i\restriction V_{a+\xi},
             \qquad p=j\restriction V_{\gamma+\nu+1}.
$$

则 $\mathsf{Fork}^+(a,\gamma,r,p)$ 成立。事实上，07 第一式给 $i(j(X))=j(X)$ 对 $X\subseteq V_a$ 成立。而 $j(X)\cap V_a=X$，所以

$$
             i(X)=i(j(X)\cap V_a)=j(X)\cap V_\gamma .
$$

另对 $Y\subseteq a$，由 $i(j(Y))=j(Y)$ 和 $i(a)=\gamma$，得
$\gamma\in j(Y)\iff a\in j(Y)$。这就是 (1)。

整个数据都属于原来的 $V_\Theta$。故 12 的 $R(\Theta)$ 给出 $V_\Theta$ 中无界多个这样的高度，外部还可以按 12 标记闭无界集获得平稳性。本节对一个给定响应无需指定哪两个成员是 (R) 的见证，只需它已经给出共同测度上的 $P$。

## 三　用方块覆盖整座高模型

给定 $d<\Gamma$ 和一张

$$
               q:V_{d+\xi}\prec V_{\Gamma+\xi},\qquad
               \operatorname{crit}(q)=d,\quad q(d)=\Gamma,
                     \qquad P(d,U_q),
$$

令 $D=U_q$。称 $\mathsf{Grid}(d,\Gamma,q)$ 成立，若对所有 $I\in V_d$ 及 $f:I\to V_{\Gamma+\nu}$，有

$$
 \left\{a<d:\exists\gamma,r,t\
   \begin{array}{l}
     \mathsf{Fork}(a,\gamma,r,t),\quad t(a)=d,\quad t(\gamma)=\Gamma,\\
     t(r)=q,\qquad f[I]\subseteq\operatorname{ran}t
   \end{array}\right\}\in D .
                                                               \tag{3}
$$

这是对固定同一第四边的全部方块的要求。特别 $t(U_r)=D$，源端与上端的支撑通过同一条竖边运输。输入可任意接近 $\Gamma+\nu$，长度的界则是 $d$。

若 $\mathsf{Fork}^+(d,\Gamma,q,p^+)$，记 $p=p^+\restriction V_{\Gamma+\nu}$，$b=p(d)$，$\Delta=p(\Gamma)$。则

$$
                           \mathsf{Grid}(d,\Gamma,q).
                                                               \tag{4}
$$

给定 $I,f$ 并记 (3) 中的集合为 $Z$。其定义可以在 $V_{\Gamma+\nu+1}$ 内正确表示。入射图、共尾值秩的函数图及对最高秩段的真值表都可编码为 $V_{\Gamma+\nu}$ 的子集，正如 86 第二节。所有小图及其真值表只用有界秩。

在目标侧，$d\in p^+(Z)$ 的见证就是原来三项 $\Gamma,q,p$。确实，$\mathsf{Fork}(d,\Gamma,q,p)$ 已知，第四边为 $p(q)=p^+(q)$，同时 $p^+(f)[I]\subseteq\operatorname{ran}p$。所以 $Z\in U_p=U_q$，证毕。该推导没有在 $V_{\Gamma+\nu}$ 内量化以其自身为目标的全部图。

## 四　双向模型界

在 (4) 中，$V_b$ 含完整的 $\mathsf{Grid}(d,\Gamma,q)$ 数据，且 $V_d\prec V_b$，故 $V_d$ 内有无界多个 $\mathsf{Grid}$ 高度。此处用 $b>\Gamma$ 且封闭，确保 $\Gamma+\nu+1<b$。

反过来设 $\mathsf{Grid}(d,\Gamma,q)$，以 (3) 的空批输入取任意一组方块。取到的 $a,\gamma,r,t$ 不一定全部在 $V_d$ 内，尤其 $t$ 的目标是高于 $d$ 的秩段。要在 $V_d$ 内得到完整 $\mathsf{Fork}$，可再取一个更高方块来作转移。

用 (3) 将第一个 $t$ 的整个像置于第二张图 $s$ 的像内，并要求 $b_0=\operatorname{crit}(s)>\gamma$。可行是因为 $V_{\gamma+\nu}\in V_d$，且能删去有界临界点。记第二个方块的低目标为 $\gamma_s<d$，低图为 $r_s$。则

$$
                 u=s^{-1}t:V_{\gamma+\nu}\prec V_{\gamma_s+\nu},
              \quad u(a)=b_0,\quad u(\gamma)=\gamma_s,\quad u(r)=r_s .
$$

$u$ 的临界点是 $a$。在 $V_{\gamma+\nu}\subset V_{b_0}$ 内 $s$ 逐点不动，故对 $X\subseteq V_a$ 有 $u(X)\cap V_\gamma=t(X)\cap V_\gamma=r(X)$，对 $Y\subseteq a$ 则有

$$
                 \gamma\in u(Y)\iff \gamma\in t(Y)
                    \iff a\in t(Y)\iff a\in u(Y).
$$

故 $V_d\models\mathsf{Fork}(a,\gamma,r,u)$。从而

$$
                \{a<d:V_d\models\exists\gamma,r,u\
                               \mathsf{Fork}(a,\gamma,r,u)\}\in D .
                                                               \tag{5}
$$

最后，任一 $\mathsf{Fork}(a,\gamma,r,p)$ 自身在 $V_b$ 内由 $r$ 见证 $10^+(a)$，这里 $b=p(a)>\gamma$。再用 $V_a\prec V_b$ 得 $V_a$ 内有无界多个 $10^+$ 高度。总之下列箭头都可按给出含无界多个相应高度的传递集合模型理解：

$$
              R\Longrightarrow \mathsf{Fork}^+
                 \Longrightarrow\mathsf{Grid}
                 \Longrightarrow\mathsf{Fork}
                 \Longrightarrow 10^+ .
$$

在 [90](90-successive-reflection-with-one-extra-rank.md) 及 [92](92-transfinite-model-reflection-by-prefixes.md) 的后续层次之上，这里又取得了一段具有共同实际方块的数据。所有上界都是相对的，未给 $R$ 或任何新原则独立的相容性证明。
