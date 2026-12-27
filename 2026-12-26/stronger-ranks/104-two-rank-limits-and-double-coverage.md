# 104　方块给出两种真实的初等直极限和大集上的双重覆盖

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [103](103-two-jumps-and-a-square-of-actual-embeddings.md) 的符号。单个 $\mathsf{Fork}$ 已在两个目标之间给出实际初等包含。整个 $\mathsf{Grid}$ 又能同时控制两个低处高度。这次两座极限模型都是实际秩段，无须对超积另作外延性假设。

## 一　来自截段等式的初等包含

设 $\mathsf{Fork}(a,\gamma,r,p)$，$b=p(a)$。对每个 $X\subseteq V_a$，有

$$
                (V_\gamma,\in,r(X))
                          \prec(V_b,\in,p(X)).
                                                               \tag{1}
$$

这里取实际包含，也允许有限个这样的谓词。给定公式 $\varphi$，将其在 $(V_a,\in,X)$ 上的有穷元组真值集编码为 $Y\subseteq V_a$。则 $r(Y)$ 和 $p(Y)$ 分别是两侧的对应真值集，且 $r(Y)=p(Y)\cap V_\gamma$。这对所有低处元组判断真值完全一致，证得 (1)。

相应的整个生成集也能直接认出：

$$
   \{p(f)(x):f:V_a\to V_a,\ x\in V_\gamma\}
                               =V_\gamma .
$$

因为第一式作用到函数图给出 $p(f)\restriction V_\gamma=r(f)$。反向用恒等函数。特别

$$
                     V_a\prec V_\gamma\prec V_b .
$$

此处没有将 $V_\gamma$ 换成较短的 $V_{a+\omega\cdot2}$，不能据此省去 100 的检验。

## 二　一张图在自己的目标以下有无界多个共同实现

令 $D_a=U_r=U_p$，给定 $(X_i:i\in V_a)$，每个 $X_i\subseteq V_a$。则在 $V_\gamma$ 内有无界多个 $\eta<\gamma$ 可取

$$
   v:V_{a+\xi}\prec V_{\eta+\xi},\quad
       \operatorname{crit}(v)=a,\quad v(a)=\eta,\quad U_v=D_a,
           \qquad
    v(X_i)=r(X_i)\cap V_\eta\quad(i\in V_a).
                                                               \tag{2}
$$

还可要求

$$
             v(X)\cap V_{a+\theta}=r(X)\cap V_{a+\theta}
                                               \quad(X\subseteq V_a)
                                                               \tag{3}
$$

对**所有**输入同时成立。

把整批 $X_i$ 编成 $X\subseteq V_a$。在 (1) 右侧以 $a,D_a$、任意下界 $\zeta<\gamma$ 及整张低截段表

$$
           F:Z\longmapsto r(Z)\cap V_{a+\theta}\quad(Z\subseteq V_a)
$$

为参数，这些参数都属于 $V_\gamma$。要求有一个大于 $\zeta$ 的目标、实现 $D_a$ 的图，作用在整批输入上等于谓词 $p(X)$ 的对应截段，且在所有输入上给出 $F$。由 $r$ 本身和 103 式 (1) 成立。沿实际初等包含 (1) 下拉，得到 (2)、(3)。同理可把 $a+\theta$ 换成任何预先指定的小于 $\gamma$ 的截段高度。

## 三　方块的两个低处高度

现在取 $\mathsf{Grid}(d,\Gamma,q)$，$D=U_q$。对给定任一允许的小批输入，记 $Z$ 为能用同一方块覆盖这批输入的全部 $(a,\gamma)$。则

$$
        Z\in D^2,\qquad
        D^2=\{Y\subseteq d^2:\{a<d:\{\gamma<d:(a,\gamma)\in Y\}
                                               \in D\}\in D\}.
                                                               \tag{4}
$$

先看 $A\in D$，把 $A$ 也放入原输入，对得到的 $t$ 可写 $A=t(A_0)$。因 $t(U_r)=D$ 且 $U_t=U_r$，

$$
              a\in A\iff A_0\in U_r\iff A\in D.
$$

由 103 式 (1)，同时 $\gamma\in A$。所以 $Z$ 遇到每个 $D$ 大集的递增二元组。

若 $Y\in D^2$，令 $B=\{a:Y_a\in D\}$。对 $a\in B$ 取 $Y_a$，其余处取 $d$，对这张表作正规对角交再与 $B$ 交，得 $A\in D$ 且 $A$ 的全部严格递增二元组都在 $Y$ 中。故 $Z$ 遇到每个 $D^2$ 大集，而 $D^2$ 为超滤，得到 (4)。此处只用超滤性，没有称这个乘积本身为正规测度。

## 四　两个实际直极限

方块记作 $t$，附带 $a_t,\gamma_t,r_t$。用下列严格顺序并加自反性：

$$
         t<s\iff \gamma_t<a_s,\qquad
                          \operatorname{ran}t\subseteq\operatorname{ran}s .
$$

任意 $V_d$ 内集合编号的既有方块族都有严格共同上界，把它们的全部像放入一批，再删去临界点的一个有界部分即可。上界的两个低处高度仍可取在 $D^2$ 大集上。

对每个 $t<s$，同一对模型间有

$$
    V_{\gamma_t}\prec V_{\gamma_s}\quad\text{按实际包含},\qquad
    u_{ts}=s^{-1}t\restriction V_{\gamma_t}:
                                    V_{\gamma_t}\prec V_{\gamma_s}.
$$

第一条由两者都按包含初等于 $V_d$ 得到，第二条的临界点为 $a_t$，把 $a_t$ 送至 $a_s$。这两种转移各自组成初等有向系统，其直极限依次为

$$
                              V_d,\qquad V_\Gamma .
$$

第一条因低处目标无界，第二条因 $t\restriction V_{\gamma_t}$ 的像覆盖 $V_\Gamma$。高处的 $t$ 和转移 $s^{-1}t$ 还能同时处理整个 $\nu$ 余量，后一套在这时的直极限为 $V_{\Gamma+\nu}$。第一套的实际初等包含只在已证的高度上使用。

此外，对任意固定 $A\subseteq V_d$，保留像中含 $A$ 的方块，每个 $t$ 都有

$$
             (V_{\gamma_t},A\cap V_{\gamma_t})\prec(V_d,A).
$$

在第二套转移中，此处的谓词也按真像运输。若 $A=t(X)$，则 $A\cap V_{\gamma_t}=r_t(X)$ 且

$$
        t(r_t(X))=q(t(X))=q(A).
$$

故第二个直极限带谓词 $q(A)$。同一论证可并行处理 $V_d$ 内集合编号的一批既有谓词。

## 五　和原来覆盖表的联系

只保留 $t\restriction V_{a_t+\theta}$，便得到 90 的 $\mathsf C_{<\omega}(d,D,E^q)$ 的合格入射图。其整批覆盖由 103 式 (3) 直接给出，各图的规范作用在多一后继层上确实初等，因为原 $t$ 的定义域更高。低处谓词表从 $t$ 和从 $r_t$ 计算相同，$t(r_t)=q$ 因而把各项送到 $E^q$。这次同一张入射图可以负责所有有限级别。双重覆盖 (4) 和 (1) 所述的真实模型关系则是由较长方块额外保留下来的数据。
