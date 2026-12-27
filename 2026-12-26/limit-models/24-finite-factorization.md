# 保持首次极限参数的见证给出有限分解

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [主稿 25](../main/25-mixed-ultrapowers.md)、[26](../main/26-independent-roots.md)、[30](../main/30-ordinal-support.md) 的原始底集。设

$$
 \begin{gathered}
  N=M[J],\quad N_r=M[J_r],\quad
  \widehat I_r:N_r\longrightarrow G,\qquad I_r=\widehat I_r|M,\\
  u\in N,\quad u(X_*)=X_*,\quad u(k|\theta)=k|\theta,\qquad
  \widehat u:N\longrightarrow T=M[\widehat u(J)]\subsetneq N .
 \end{gathered}
$$

$u$ 是原 $H=L_\theta(X)$ 上的真见证，在 $M$ 上先作 proper 延拓。嵌入作为模型参数时指有界见证图。本文不假设 $G\subseteq G_u$，也不要求 $u$ 对原临界列逐项平移。

**定理。** 存在正整数 $r_0$，使对每个 $r\ge r_0$，

$$
         N_r\subseteq T\subsetneq N
$$

且存在 $T$ 内参数可定义的初等映射

$$
       D:T\longrightarrow N_r,\qquad D(\widehat u(J))=J_r .      \tag{1}
$$

$D\circ\widehat u$ 与 $\widehat I_{0,r}:N\to N_r$ 在所有序数上相同，也在所有从序数和 $J$ 一致定义的参数上相同。特别

$$
 \begin{gathered}
       (D\circ\widehat u)(X_*,k|\theta)=(X_*,k|\theta),\\
       (D\circ\widehat u)(x_i)=x_{i+r},\qquad
       (D\circ\widehat u)(v_i)=v_{i+r}.                           \tag{2}
 \end{gathered}
$$

取 $r$ 充分大时 $d=D|M$ 限于 $H$ 是保 $X_*,k|\theta$ 的真见证，属于 $T$，作 proper 延拓后仍有以上序数在 $\theta$ 以下及 (2) 的结论，其中作用于 $v_i$ 时用混合提升。

再用 [iterations 26 §1](../iterations/26-common-application.md) 的共同应用引理，得到整个类映射的等式

$$
                         D\circ\widehat u=\widehat I_{0,r}.
                                                                    \tag{3}
$$

因而在 $H$ 上 $d\circ u=J^{\circ r}$。这个加强不要求低秩 HOD。

## 1　统一放入有限阶段的值域

记

$$
            \bar I=\widehat u(\widehat I_0):T\longrightarrow G .
$$

其含义是 $T$ 内从 $\widehat u(J)$ 作相同的扩张首次极限迭代。目标仍是 $G$，因为 $u$ 保持定义它的两个参数。按初等性

$$
                 \bar I(\widehat u(F))=u(\widehat I_0(F))
                                           \quad(F\in N).         \tag{4}
$$

右边 $\widehat I_0(F)\in G\subset M$，所以用了 $u$。由 [主稿 30 §2](../main/30-ordinal-support.md) 所用的可定义嵌入唯一性，比较 $\widehat I_0$ 与 $(u|G)\circ\widehat I_0$，得

$$
                        u(I_0(\alpha))=I_0(\alpha)
                                        \quad(\alpha\in\mathrm{Ord}).
                                                                    \tag{5}
$$

这里是同源同目标的两个类嵌入，最小分歧证明并不截在 $\theta$。

令 $h=u|V_\lambda\in X$ 为平坦种子，令 $t=\bar I(h)\in X_*$。由主稿 25，任意 $z\in T$ 可写成 $\widehat u(F)(h)$，其中 $F:X\to N$ 属 $N$。因此

$$
                        \bar I(z)=u(\widehat I_0(F))(t).          \tag{6}
$$

所需的额外参数可以一次取定，与 $F$ 无关。

在原始底集取双射 $b:\lambda\to V_\lambda$ 的平坦码于 $X$。令 $b_0=I_0(b)$，把码自动解为双射。每个 $c\in X$ 与每个 $m<\omega$ 满足

$$
     I_0(c)\cap V_{\lambda_m}^P=b_0(I_0(\alpha_m)),
       \qquad \lambda_m=I_0(\kappa_m),
       \qquad b(\alpha_m)=c\cap V_{\kappa_m}.
$$

因为 $u$ 保持 $P=L(X_*)$ 的定义，且由 (5) 固定 $\lambda_m,I_0(\alpha_m)$，故

$$
   u(I_0(c))=
       \bigcup_{m<\omega}u(b_0)
          \bigl(b_0^{-1}(I_0(c)\cap V_{\lambda_m}^P)\bigr).        \tag{7}
$$

$\langle\lambda_m:m<\omega\rangle$ 在 $G$ 中由 $k|\theta$ 给出。这个公式不要求 $u$ 固定任意给定的良序。

取 $r_0>0$ 足够大，使 $t,b_0,u(b_0)$ 的平坦码均属于 $I_{r_0}[X]$，由直接极限的有限代表可知。以后每个 $r\ge r_0$ 均合用。由

$$
                    \widehat I_0[N]\subseteq\widehat I_r[N_r]
$$

及 (7)，全部 $u(I_0(c))$ 同时在 $\widehat I_r[N_r]$。又 $k|\theta$ 是原 $J|\theta$ 的极限像且被 $u$ 固定。每个 $F\in N$ 由 $J|\theta$、序数和有限个 $X$ 参数在 $N$ 中定义。将这种定义先过 $\widehat I_0$，再过 $u|G$，由 (5)、(7) 及值域的初等性便有

$$
                 u(\widehat I_0(F))\in\widehat I_r[N_r]
                                           \quad(F\in N).
$$

最后由 (6) 及 $t$ 的选择得

$$
                            \bar I[T]\subseteq\widehat I_r[N_r]. \tag{8}
$$

## 2　目标包含和内部定义

取 (8) 的序数部分。

$$
                         \bar I[\theta]\subseteq I_r[\theta].
$$

左侧在 $T$ 中并且在 $\theta$ 无界。右侧是 $J_r$ 在 $\theta$ 以下的不动点集，由 [iterations 14 §3](../iterations/14-shifted-nonreflection.md)。因此 $T$ 有一组无界的 $J_r$ 不动点，且 $J_r$ 的低码在 $X\subset M$。沿不动点的下一好层恢复 $J_r|H$，见 [主稿 01](../main/01-escape-and-stationarity.md)。故 $N_r\subseteq T$。

现在可在 $T$ 内使用 $\bar I$ 和 $N_r$ 内部的 $\widehat I_r$。由 (8) 定义

$$
                         D=\widehat I_r^{-1}\circ\bar I .
$$

这是 $T\to N_r$ 的初等映射。前面两张类映射均由相应的内部迭代定义，故其限制和唯一原像计算都可在 $T$ 内作出。由 (4)，

$$
   \widehat I_r(D(\widehat u(J)))=u(\widehat I_0(J))=k=\widehat I_r(J_r).
$$

这证明 (1)。对序数用 (4)、(5) 和 $\widehat I_r\circ\widehat I_{0,r}=\widehat I_0$，给出两复合在所有序数上相同。由于还把 $J$ 送到同一参数 $J_r$，由定义传递即得 (2)。其中 $\widehat I_{0,r}$ 在根列上的作用用 [主稿 26 §3](../main/26-independent-roots.md) 的连续首项删除，或直接在 $N_r$ 中从 $J_r$ 计算同一内部迭代。没有用任意两张在序数上一致的图必然相等。

## 3　限制到原始模型

$D(X)=X$，故 $d=D|M:M\to M$ 初等，$d|H\in T$。由 (2) 和保留假设，$d$ 也保留 $X_*,k|\theta$。取 $r$ 再大到 $\kappa_r>u(\kappa_0)$，则

$$
                       d(u(\kappa_0))=\kappa_r
$$

显示其临界点小于 $\lambda$。因此可把限制于 $H$ 的见证适当化，作用于 $H$ 不变。对 $X_*$ 及其子集的码也不变。这些是 $H$ 内的参数，可由 $\lambda$ 上的良基关系编码 $W$，再用 $X$ 子集编码 $X_*$，如 [21 §1](21-second-ground.md)。具体地 $M$ 中有双射 $\lambda\to W$，沿它取编码并在 $H$ 中坍缩。

对 $k|\theta$ 的保持也可只用 $X_*$ 和低码 $k|W$ 的保持，在 $M$ 中用 [主稿 26 §1](../main/26-independent-roots.md) 的提升唯一性得出。对 $v_i$ 用同样唯一性识别混合提升。等价地，对 $\widehat u(J)$ 的每个有界限制，适当化以后作用不变，故在 $T$ 上取混合超幂仍将 $\widehat u(J)$ 送到 $J_r$。

## 4　共同应用和全图分解

在 $V_\lambda$ 上考虑 $a=(D\circ\widehat u)|V_\lambda$，$b=\widehat I_{0,r}|V_\lambda$ 及 $j=J|V_\lambda$。由第 2 节 $a,b$ 在序数上相同，且

$$
                   a\cdot j=J_r|V_\lambda=b\cdot j.
$$

后一个等式是把 (1) 及 $\widehat I_{0,r}(J)=J_r$ 用到各有界限制上，再取并。$b=j^{\circ r}$ 由应用恒等式得到。故 $a,b,j$ 的临界列都共尾于 $\lambda$。三者的有界限制在 $V_\lambda$，而它满足 ZFC。由 [iterations 26 §1](../iterations/26-common-application.md) 得 $a=b$。

因此 $D\circ\widehat u,\widehat I_{0,r}$ 在 $X$ 上也相等，因为每个 $X$ 参数的像是有界限制像之并。再用序数、$X$ 参数及 $J$ 的定义码，得到 (3)。限制在 $H$ 上，普通复合 $J_{r-1}\circ\cdots\circ J_0=J^{\circ r}$ 同样由应用恒等式得到。若另有 $V_\lambda\models V=\mathrm{HOD}$，也可直接由 (5) 固定 $I_0[V_\lambda]$ 并取有界片段之并来证明这一点。

结合 (3)、(4) 有一个常用的推论

$$
                u(\widehat I_0(F))=\widehat I_0(F)
                                     \qquad(F\in N).              \tag{9}
$$

所以回看 (6)，**只要** $t\in I_r[X]$，就可使用 (8) 和 (1)–(3)，无需再放入良序码。这里先用足够大的 $r$ 证明 (9)，然后再降低 $r$，没有预设这个推论。

同样，若 $u\in D_A$，对任意余有限 $E\supseteq A$，有 $u\in D_E$。由 [主稿 27](../main/27-expanded-sparse.md)、[30](../main/30-ordinal-support.md)，在 $D_E$ 里以 $J_0^E$ 作为原始见证，底集仍是 $X$，首次极限参数仍是 $X_*,k|\theta$。因此 (9) 用于该模型即给出

$$
                u(\widehat I_0^E(F))=\widehat I_0^E(F)
                                     \qquad(F\in D_E).            \tag{10}
$$

这里只在各自的模型中比较相应嵌入。它们对 $M$ 所给的 $u$ 相同，这是 [主稿 29 §1](../main/29-support-of-lifts.md) 的紧致性计算。

若用 $\widehat d$ 表示由上述真见证在 $N$ 上作的混合提升，则对每个 $A\subseteq\omega$ 按参数定义的模型都有

$$
        \widehat d(\widehat u(D_A))=D_{A+r},
               \qquad d(u(M_A))=M_{A+r},
$$

其中 $A+r=\{a+r:a\in A\}$。这里只取相对化的目标类，未把点像等同于整个目标类。
