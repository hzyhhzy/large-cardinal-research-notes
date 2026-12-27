# 有界种子稀疏映射的复合与共同限制

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [55](55-bounded-seed-factors.md)、[57](57-i1-bounded-ultrapower.md)、[89](89-sparse-bounded-bases.md) 和 [90](90-coordinate-bases.md)。对严格递增 $f:\omega\to\omega$，记 $A=\operatorname{ran}f$，设

$$
 \begin{aligned}
    U_f&=b_{t_A}:M\longrightarrow\mathcal D_A,\qquad t_A=\Pi_f|V_\lambda,\\
    B&=b_\omega:M\longrightarrow\mathcal D_\varnothing=L(R_\omega),
            \qquad q_\omega B=I_0 .
 \end{aligned}
$$

这里 $B$ 是 55 中全列的高映射，不是给一张低图取有界种子底集的运算。当 $f$ 取 $\sigma_j$（跳过下标 $j$）时写 $U_{\sigma_j}$。类映射的任意给定集合限制均在 $M$ 里可算。用于比较的 $q_\omega,\Pi_f,I_0$ 不作此断言。

**结论。** 对所有 $f,g$，

$$
         U_f U_g=U_{f\circ g},\qquad U_f B=B,\qquad
                     U_f(\mathcal D_E)=\mathcal D_{f[E]}.         \tag{1}
$$

在 $\mathcal D_\varnothing$ 的共同限制上有

$$
   q_\omega U_f=\Pi_f q_\omega,\qquad
     U_f(y)=\Pi_f(y)\quad(y\in R_\omega).                          \tag{2}
$$

对每个 $z\in\mathcal D_\varnothing$，$U_f(z)$ 只依赖 $f$ 的某个有限初段。所有序数都适用，且对每个固定的 $z$，$U_{\sigma_j}(z)=z$ 对充分大的 $j$ 成立。实际上每个 $z\in\mathcal D_F$（$F$ 有限）都满足这两种稳定性。

## 1. 固定全列极限像

(1) 最后一式见 90 式 (6)。为证中式，$B$ 在 $M$ 由 $I_0$ 的低图与有界求值计算，故它在 $U_f$ 下的定义像 $B'$ 在 $\mathcal D_A$ 中用 $D_0^A|S_A$ 及相同的 $Y$ 计算，目标仍是 $\mathcal D_\varnothing$。这里 $D_0^A=I_0^A|X_A$，见 89 式 (6)、(7)。复合 $B' U_f$ 在 $X$ 上由 $D_0^A t_A^+=I_0|X$ 给出。

并且目标由 $B' U_f[M]$ 和 $Y$ 的求值生成。给一个成员，先写成 $B'(F)(d)$，其中 $F\in\mathcal D_A,d\in Y$。再写 $F=U_f(G)(c)$，其中 $G\in M,c\in V_\lambda$。用 $B'(c)\in Y$ 和 $d\in Y$ 作一次配对求值即可。由 55 §1，同一低图决定这些有界求值表示的等号和隶属关系，所以 $B'U_f=B$，因为传递模型间的满同构是恒等。另一方面由定义传递，$U_f(B(z))=B'(U_f(z))$ 对每个 $z\in M$ 成立，得到 (1) 中式。

## 2. 限制和复合

$U_f|Y=\Pi_f|Y$，这里 $Y$ 指逐个成员的输入，见 89 §3 的关系码论证。每个 $z\in\mathcal D_\varnothing$ 可取 $F\in M,c\in Y$ 使 $z=B(F)(c)$。故

$$
                U_f(z)=B(F)(\Pi_f(c)).
$$

沿 $q_\omega$ 取像，并用 $\Pi_f$ 固定 $I_0[M]$，得 (2) 第一式。$q_\omega$ 对 $R_\omega$ 逐点固定，且 $U_f$ 将 $R_\omega$ 作为集合固定，遂得第二式。

由相同求值公式及 $\Pi_f\Pi_g=\Pi_{f\circ g}$，(1) 首式在 $\mathcal D_\varnothing$ 上成立，尤其在所有序数上成立。它在 $X$ 的各成员上也由低图成立。复合的目标由 (1) 最后一式是 $\mathcal D_{f[g[\omega]]}$，两边都将 $X$ 送到此模型的 $V_{\lambda+1}$。因 $M=L(X)$，给定序数、底集及各成员的像就决定全映射，故得首式。此证不需援引可定义嵌入唯一性。

$Y\subseteq G$，故 $\Pi_f(c)$ 只依赖有限初段，见 [05 §2](05-sparse-iteration.md)。上述公式立即给 $\mathcal D_\varnothing$ 的结论。对有限 $F$，$\mathcal D_F=L(R_\omega,\vec x_F)$ 每个对象由这些集合、一个 $R_\omega$ 成员、序数及 $Y$ 内的参数定义。$U_f$ 把 $x_i$ 送到 $x_{f(i)}$，其余参数已经有稳定性，故得有限层结论。

## 3. 有限起点和无限末段

记 $a$ 枚举余有限集 $C$，所有遗漏都小于 $n$，$m=|n\setminus C|$。若 $e$ 固定 $[0,n)$，令 $h$ 跳过所有 $j-m$，其中 $j\notin\operatorname{ran}e$。有

$$
              U_e|\mathcal D_C=U_a(U_h).                         \tag{3}
$$

右边是按定义在 $\mathcal D_C$ 内计算的映射。事实上 $e\circ a=a\circ h$ 且 $t_C\cdot t_{\operatorname{ran}h}=t_{\operatorname{ran}e}$，见 89 §1。故两边在 $U_a[M]$ 上相同，在 $V_\lambda$ 上相同，由有界参数求值给出 (3)。例如 $i<j$ 时，$U_{\sigma_j}$ 限于 $\mathcal D_{\omega\setminus\{i\}}$ 正是在其中按低图 $i_j=U_{\sigma_i}(i_{j-1})$ 计算的有界种子映射。

回到任意无限 $A$。令 $C_n=A\cup[n,\infty)$，$a_n$ 枚举 $C_n$，$e_n$ 枚举 $A\cup n$。则 $e_n\circ a_n=f$，并有

$$
               \mathcal D_A
                   =\bigcup_n U_{e_n}[\mathcal D_{C_n}].          \tag{4}
$$

右边每一项在左边初等，由 (1) 的类取像。若 $n\notin A$，相邻两层通过 $U_{\sigma_n}|\mathcal D_{C_n}$ 连接，由 (3) 是在当前层内对 $i_n$ 的有界求值。若 $n\in A$，连接取恒等。每个 $z\in\mathcal D_A$ 有表示 $U_f(F)(c)$，其中 $c\in V_\lambda$。取 $n$ 使 $c$ 的秩低于 $\kappa_n$，则 $U_{e_n}(c)=c$，所以 $z=U_{e_n}(U_{a_n}(F)(c))$。这给 (4) 及 $\mathcal D_A$ 是上述系统的传递直极限。

(4) 用到 $A$ 无限。若将每个位置都删去，末段的映射改变 $\lambda$，相应结论为 [63 式 (1)](63-two-low-parts.md)。
