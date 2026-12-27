# 146　图可以逐项交换，搬动整行却同时失去细性和单值正规性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [145](145-all-low-maps-lift-through-the-same-row-ultrafilter.md) 的 $\mathsf{RowU}_m(d,D)$、$\mathcal G$ 和 $\widehat t$。取非平凡 $t\in I_D$，使 $\widehat t(D)=D$。这样的图可由 145 式 (5) 从完整的一份 $I_D$ 同构副本中取出，临界点可任意高。以下仍记 $\mathcal A=\mathcal A_m(d,D)$。由 142 的编码，$\widehat t$ 保持 $\mathcal A$ 作为集合。因此在同一行空间上可作逐项推前

$$
          \mathcal G_k=(A\mapsto\widehat t^{\,k}(A))_*\mathcal G
                     \qquad(k<\omega).
$$

这没有假定 $\widehat t$ 的定义域包含超滤 $\mathcal G$ 本身。

## 一　同临界点、同源测度，却有互不包含的值域

对 $\mathcal G$ 几乎每个 $A$，记 $a=a_A$，$A'=\widehat t(A)$。可令 $a>\operatorname{crit}(t)$、$t(a)=a$，并有 145 式 (2)。又 $t(B_A)=B_A$ 几乎处处，由 $\widehat t(D)=D$ 和 145 式 (3) 对 $D$ 使用即可。故 $A'$ 和 $A$ 有相同的临界点 $a$ 和同一张源测度 $B_A$。但是

$$
       Q_{A'}\restriction V_{a+1}\ne Q_A\restriction V_{a+1}.           \tag{1}
$$

若相同，[144](144-no-fiberwise-probability-even-with-an-actual-joint-ultrafilter.md) 的可数检验列 $s^A$ 仅由这个低段决定。按定义的搬运，有

$$
                     t(s^A)=s^{A'}=s^A
$$

因 $s^A\in V_d$。于是 $t$ 固定所有坐标，与 144 式 (4) 冲突。特别 $G_{A'}\ne G_A$，因为 $G_A$ 决定 $Q_A$ 的这个低段。

实际上两张值域 $M_A=\operatorname{ran}Q_A$、$M_{A'}=\operatorname{ran}Q_{A'}$ 各有一个明确元素被另一张遗漏。置

$$
              t_a=t\restriction V_a,\qquad u_A=Q_{A'}(t_a).
$$

则

$$
        \boxed{\qquad
             t\in M_A\setminus M_{A'},\qquad
             u_A\in M_{A'}\setminus M_A .
                \qquad}                                               \tag{2}
$$

证明。由 145，$Q_A(t_a)=t$。对 $X\subseteq V_a$，把 $\widehat t$ 施于 $Q_A$ 的求值式，得到

$$
           Q_{A'}(t_a^+(X))=t^+(Q_A(X)).
$$

若 $u_A=t$，则左边又等于 $t^+(Q_{A'}(X))$。这里用 $Q_{A'}$ 对自然延长的初等性。由 $t^+$ 单射得到 (1) 的反面，故 $u_A\ne t$。而两张图在 $V_a$ 上均限制成 $t_a$。在同一个 $M_C$ 中，$a_C=a$ 时，一个 $V_d$ 上的函数图若属于 $M_C$，就完全由其在 $V_a$ 上的限制决定。其唯一原像图正是那个限制。由此即有 (2)。

另一方面，145 的整个方块说明

$$
                  \widehat t[M_A]\subseteq M_A\cap M_{A'} .
$$

所以逐项固定或逐项交换的等式不能直接用来判定图作为集合的像。在这里，尽管 $\widehat t$ 把 $M_A$ 的每个成员送回 $M_A$，它把 $M_A$ 本身送往与其互不包含的 $M_{A'}$。

这也给 145 式 (3) 的量词次序一个明确界限。若取随 $A$ 改变的 $Y=M_A\cap V_{d+1}$，则 $Y_A=V_{a+1}$，右边 $t(Y_A)$ 仍是 $V_{a+1}$。但左边 $Q_A^{-1}[\widehat t(Y)]$ 漏掉了 $t_a$，因为 $Q_A(t_a)=t\notin M_{A'}$。故不能把“每个固定 $Y$ 几乎处处成立”加强成“几乎每行同时对全部 $Y$ 成立”，即使只问 $V_{d+1}$ 的子集。

## 二　推前丢失的两项条件

每个 $\mathcal G_k$ 都是 $d$ 完备超滤，临界点投影仍为 $D$，甚至 $(a_A,B_A)$ 的联合分布不变。但当 $k>0$ 时：

* $\mathcal G_k$ 在 $A\mapsto M_A$ 上不细。实际上 $\mathcal G_k$ 几乎每个 $A$ 都有 $t\notin M_A$。
* 它在该值域上连**单值**正规性也不满足。这一点在忘掉整张行、只保留 $M_A$ 的推前上也成立。

先看 $k=1$。第一项由 (2)。在 $\mathcal G_1$ 的样本 $C=A'$ 上用下式取值：

$$
                          f(C)=Q_C(t\restriction V_{a_C}) .
$$

在不适用的地方填默认值。此值几乎处处属于 $M_C$，但不能在大集上为任何常数 $x$。若为常数，则 (2) 说明 $\mathcal G$ 几乎每个 $A$ 上有 $x\notin M_A$，违反原超滤的细性。这里只读取 $M_C$ 也足够，因为 $a_C=M_C\cap d$，而 $Q_C$ 正是 $M_C$ 的传递坍缩的逆。

对一般 $k>0$，把上述证明用到 $t^k$，因 $\widehat{t^k}=\widehat t^{\,k}$。于是 $t^k$ 在 $\mathcal G_k$ 几乎每个值域中缺失，单值正规性也失败。任何这样的值域若含 $t$ 就必含由它定义的 $t^k$，故原来的 $t$ 也缺失。

## 三　整批推前有两两不交的大集

由 145 式 (6) 取 $n$ 使 $F_t\notin W_n$。按 144 第一节在 $d$ 上递归

$$
            f(\xi)=0\quad(t(\xi)=\xi),\qquad
            f(\xi)=t(f\restriction\xi)(\xi)+1\quad(t(\xi)>\xi).
$$

取 $l>0$ 使 $E_l=\{\xi:f(\xi)=l\}\in W_n$，由可数完备性可以做到。对所有 $r\ge1$ 有 $\widehat t(E_r)=E_{r+1}$。因此令

$$
                  Y_r=\{A\in\mathcal A:s_n^A\in E_r\},
$$

即得

$$
                 Y_l\in\mathcal G,\qquad
          \widehat t(Y_r)=Y_{r+1},\qquad
                       Y_{l+k}\in\mathcal G_k.                        \tag{3}
$$

第二式使用 $s_n^A$ 在 $V_{d+m+1}$ 中按 $A,d$ 的定义。第三式只用 $\widehat t^{\,k}[Y_l]\subseteq \widehat t^{\,k}(Y_l)$。所列 $Y_r$ 两两不交。

因此即使所有图的支撑 $D$ 不动，也没有

$$
                 Z\in\mathcal G\quad\Longrightarrow\quad
                     \widehat t(Z)\in\mathcal G
                            \qquad(Z\subseteq\mathcal A)
$$

这样的保大性质。特别若试图把 $\widehat t$ 继续向上延长，不能同时让更高的作用固定 $\mathcal G$ 本身。这个障碍只比较同一张给定作用的延长，并未排除更高处还有作用把 $\mathcal G$ 送到别的超滤。

同一个样本的各 $M_{\widehat t^{\,k}(A)}$ 在几乎处处也两两不可比。先用 (2) 对每个 $t^k$ 与原始样本比较，取可数交，再向上施以有限次 $\widehat t$ 即可。它们都来自真实行，具有同一个 $a_A,B_A$。这给出同一纤维内的一整列分歧，同时解释了为何用同一张低图逐行推前，不能制造新的正规细取样。
