# 在原始高度取稀疏映射的有界种子底集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [05](05-sparse-iteration.md)、[07](07-elementary-subsequences.md)、[11](11-equalizers.md)、[57](57-i1-bounded-ultrapower.md)、[63](63-two-low-parts.md)。原始高度为 $\lambda$，$X=V_{\lambda+1}$，$i_j=J_j|V_\lambda$，$A\subseteq\omega$ 无限，$t_A=\Pi_A|V_\lambda$，下标取集合的递增枚举。$t_A^+$ 由 $X$ 到 $X_A$ 初等，因 $X_A\prec X$，也给出 $X$ 的初等自映射。故可用

$$
       B(p)=[p^+[X]]_{V_\lambda},\qquad
         S_A=B(t_A),\quad \mathcal S_A=L(S_A).
$$

当 $A=\omega$ 采用恒等映射。其余 $A$ 的 $t_A$ 临界列共尾，因为在 $\kappa_n$ 的下标上按严格递增的非恒等枚举作用，从第一个遗漏位置起逐次严格上升。记 $S_A=X^G=V_{\lambda+1}^G$ 当 $A$ 有限。此约定仅用于底集和交公式。

**定理。** 对无限 $A$，有

$$
       S_A=X_A\cap\bigcap_{j\notin A} B(i_j),\qquad
                  S_A\prec X,\qquad S_A\prec X_A.                 \tag{1}
$$

另有

$$
 \begin{gathered}
             S_A\cap S_D=S_{A\cap D},\\
   S_A\subseteq S_D\iff \mathcal S_A\subseteq\mathcal S_D
                     \iff A\subseteq D \quad(A,D\text{ 无限}),     \qquad (2)\\
                 \mathcal S_A=L(R_\omega,\vec x_A),\qquad
                  L(S_A,X_A)=M .                                  \qquad (3)
 \end{gathered}
$$

这里 $R_\omega=[I_0[X]]_Y$，$Y=V_{\lambda_*}^P$。在 (3) 中 $A$ 无限。若 $A$ 余无限，则 $S_A\notin M_A$，且 $\mathcal S_A\cap M_A$ 在 $V_\lambda$ 上失幂集。

## 1. 有限前缀和余下的稀疏图

令 $F=n\setminus A$，$m=|F|$，$p_n=t_{\omega\setminus F}$，$e_n=t_{A\cup n}$。有

$$
        t_A=e_n\circ p_n,\qquad
             B(p_n)=\bigcap_{j\in F}B(i_j).                       \tag{4}
$$

第一式用 05 的复合律，第二式取遗漏位的降序普通复合，逐次使用 57 式 (4)。具体地，若下一删位是 $j$，此前已有 $l$ 次删除，先前的图 $p$ 满足 $p\cdot i_{j-l}=i_j$，因各因子都把足够晚的自应用移位再上移一格。于是 $i_j\circ p=p\circ i_{j-l}$，有界种子底集恰多交一个 $B(i_j)$。

令 $s$ 为遗漏 $\{j-m:j\notin A,\ j\ge n\}$ 的稀疏低图。则

$$
                     p_n\cdot s=e_n,\qquad t_A=p_n\circ s .
$$

为证第一式，$s$ 在 $V_\lambda$ 上是按递增顺序依次施相应 $i_{j-m}$ 的逐点稳定值，由 05 §2，因 $V_\lambda\subseteq G$。这些低图的一列可平坦编码在 $X$ 中，逐点最终求值的定义也是 $X$ 上一阶的。沿 $p_n^+$ 取像，每个 $i_{j-m}$ 送到 $i_j$，故得 $e_n$。第二式由应用恒等式。于是

$$
                 S_A=B(e_n)\cap B(p_n)                            \tag{5}
$$

又用 57 式 (4)。

$S_A\subseteq X_A$ 由 $t_A^+[X]\subseteq X_A$、$V_\lambda\subseteq X_A$ 及其初等性。另一方面 $X_A=\bigcup_n e_n^+[X]$ 由 05 §4。故 (5) 给出 (1) 的等式。初等性见 57 §1 及 07。

## 2. 交和严格性

若 $A,D$ 无限，$X_A\cap X_D=X_{A\cap D}$，用 [04](04-intermediate-models.md)，有限集时取 $X^G$。由 63 式 (3) 对原始全列的应用，

$$
              X^G\subseteq \bigcap_{j<\omega} B(i_j).
$$

事实上 $X^G\subseteq Y\subset L(T_\infty)$，而该模型的 $V_{\lambda+1}$ 即为右侧。于是 (1) 直接给出交公式，包括交有限的情形及本稿约定的有限下标。

若 $A\subseteq D$ 均无限，写 $t_A=t_D\circ t_E$，其中 $E$ 为 $A$ 在 $D$ 中的位置集。由 57 式 (5)，$\mathcal S_A\subseteq\mathcal S_D$。反过来，模型包含蕴涵其 $V_{\lambda+1}$ 包含。给定 $b\in A\setminus D$，$l=|A\cap b|$，有

$$
               t_A^+(i_l)=e_{b+1}^+(i_b)\in S_A .
$$

这是 (4) 对 $n=b+1$ 的逐项应用。将 (5) 用于只在 $b+1$ 以下漏掉 $b$、此后与 $A$ 一致的集合，得

$$
     B(e_{b+1})\cap B(i_b)=B(e_{b+1}\circ i_b)
          =B(e_{b+1})\cap B(e_{b+1}\cdot i_b).
$$

由 57 式 (2)，$e_{b+1}\cdot i_b$ 不属于自己的有界种子底集。它在 $B(e_{b+1})$，故不属于 $B(i_b)$，从而不属于 $S_D$。这证明 (2)。

## 3. 一个拉回公式

令 $D_0^A=I_0^A|X_A:X_A\to X_*$，由 $\vec x_A$ 的低阶逐点有限复合和自然延拓计算。由 [09 式 (3)](09-first-limit-enlargement.md) 有

$$
         D_0^A\circ t_A^+=I_0|X,\qquad
                    S_A=(D_0^A)^{-1}[R_\omega].                   \tag{6}
$$

为说明第二式，若 $z=t_A^+(f)(c)$，$c\in V_\lambda$，则
$D_0^A(z)=I_0(f)(D_0^A(c))\in R_\omega$。反向取 $z\in X_A$，$D_0^A(z)=I_0(f)(d)$，其中 $d\in Y$，$f:V_\lambda\to X$ 用 $X$ 内平坦码表示。因 $I_0(f)=D_0^A(t_A^+(f))$，把“有一个有界参数可代入该函数码得到指定值”反映到 $X_A$，便有 $z=t_A^+(f)(c)$，$c\in V_\lambda$。此外

$$
                   R_\omega=[D_0^A[S_A]]_Y .                     \tag{7}
$$

向内由 (6) 及 $R_\omega\prec X_*$，向外因 $D_0^A[S_A]$ 含 $I_0[X]$。

计算 $\mathcal S_A$。由 57 有 $b_{t_A}:M\to\mathcal S_A$，作用在 $X$ 的成员上是 $t_A^+$。取 $M$ 中同时编码 $Y$ 和 $\vec x$ 的良基外延关系于 $\lambda$ 上，由 [09 §1](09-first-limit-enlargement.md) 中的枚举可以做到。其 $b_{t_A}$ 像与 $\Pi_A$ 像相同，由坍缩绝对性，

$$
                 b_{t_A}(Y)=Y,\qquad b_{t_A}(\vec x)=\vec x_A .
$$

故 $\mathcal S_A$ 中可计算 $D_0^A$ 的低图及对 $S_A$ 的自然延拓。由 (7) 即 $R_\omega\in\mathcal S_A$。

反向，在 $L(R_\omega,\vec x_A)$ 里对每个 $w\in R_\omega$ 取

$$
             z=\{c\in V_\lambda:D_0^A(c)\in w\},
$$

并检验把 $z$ 按自然延拓送回是否得 $w$。$w\in X_*$，而 $Y,D_0^A|V_\lambda$ 均在 $M_A$，故所取 $z$ 实际都在 $X_A$。由 (6)，所有通过检验的 $z$ 恰为 $S_A$，得 (3) 第一式。

第二式由 $X_*\in M_A$ 及 [84 式 (1)](84-two-base-recovery.md) 在全列上的应用。若 $A$ 余无限，则 $M_A\ne M$ 由 04，故 $S_A\notin M_A$。此时 $\mathcal S_A$ 和 $M_A$ 共同拥有的 $V_\lambda$ 子集恰为 $S_A$ 的成员，整族不在共同部分。

## 4. 只用 $\lambda$ 高度的恢复法

在 $L(X_A,S_A)$ 内，对全体 $X_A$ 上 I1 低图 $q$ 及恒等图，要求

$$
                        S_A\subseteq [q^+[X_A]]_{V_\lambda}.
$$

对每个 $\alpha<\lambda$，这些 $q(\alpha)$ 的上确界恰是 $t_A(\alpha)$。须注意，$q^+$ 在 $X_A$ 上初等未必只凭 $X_A\prec X$ 就能推出在 $X$ 上初等。这里还用 $q\in X_A$，并将每个固定公式的保持性写成带 $q$ 参数的底集一阶陈述。自然延拓的计算对共同输入相同。故零散地逐公式传递足以应用 [84 式 (2)](84-two-base-recovery.md)，给出上界 $q(\alpha)\le t_A(\alpha)$。

为取下界，令 $q_n=e_n\cdot p_n$。低图在 $X_A$，初等性和共尾性由 $e_n^+:X\to X_A$，有界种子底集包含由

$$
      S_A=B(e_n\circ p_n)=B(e_n)\cap B(q_n)
$$

及 57 式 (3)。对每个 $\alpha<\lambda$，当 $n$ 充分大时 $e_n(\alpha)=\alpha$。故 $t_A(\alpha)=q_n(e_n(\alpha))=q_n(\alpha)$。即得上确界。

在 $M_A$ 中取一个双射 $c:\lambda\to V_\lambda$ 的平坦码，再取 $c'=t_A^+(c)\in S_A$。两张码作为单独参数即已在 $L(X_A,S_A)$。于是可由
$t_A=c'\circ (t_A|\lambda)\circ c^{-1}$ 恢复低图。按 57 式 (2) 得 $M=L(S_A,t_A)$，独立给出 (3) 末式。
