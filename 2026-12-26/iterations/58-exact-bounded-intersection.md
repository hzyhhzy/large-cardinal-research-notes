# 全部坐标的有界参数子结构给出精确交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [55](55-bounded-seed-factors.md)–[57](57-i1-bounded-ultrapower.md)。为包括有限集合，设

$$
       B_i=[v_i[X_*]]_Y,\qquad
       R_F=[g_F[X_*]]_Y\quad(F\text{ 有限}),\qquad
                     R_\varnothing=X_* .
$$

对无限 $A$ 仍取 54 的原定义。对所有 $A$，$L_A=L(R_A)$。有限 $F$ 时 $R_F\in P$，因为生成只用 $X_*$ 上的低图作用和有界参数。所有 $R_A\prec X_*$，对无限集用 54，对有限集用 57。

**主结论。** 对任意 $A\subseteq\omega$，

$$
                R_A=\bigcap_{i\in A}B_i .
                                                                    \tag{1}
$$

特别，任意非空集合族有 $\bigcap_{A\in\mathcal A}R_A=R_{\bigcup\mathcal A}$。每个 $y\in X_*$ 的排斥下标

$$
                    S(y)=\{i:y\notin B_i\}
$$

是有限集。$\ y\in R_A\iff S(y)\cap A=\varnothing$，且

$$
                  S(x_i)=\{0,\ldots,i\},\qquad S(d_i)=\{i\}.
                                                                    \tag{2}
$$

## 1. 插入最小下标

若 $i<\min B$，允许 $B$ 为空集，则

$$
                        R_{B\cup\{i\}}=R_B\cap B_i .
                                                                    \tag{3}
$$

对无限 $B$，由 56 式 (4) 的第一式，$R_{B\cup\{i\}}=[v_i[R_B]]_Y$，其中 $x_i\in R_B$。由 57 式 (3)，这恰为 $R_B\cap B_i$。

当 $B$ 有限时，$x_i\in g_B[X_*]\subseteq R_B$，因为 $x_i$ 在每个更晚的根的值域内。$[v_i[R_B]]_Y$ 包含 $(v_i\circ g_B)[X_*]$ 及由它和 $Y$ 求值得到的一切。反向，$R_{B\cup\{i\}}$ 是含 $Y$ 的初等子结构，并且 $v_i(g_B(f)(c))=g_{B\cup\{i\}}(f)(v_i(c))$ 对每个函数码 $f$ 及 $c\in Y$ 成立。因此它含 $v_i[R_B]$ 及这些成员在 $Y$ 上的求值。再用 57 式 (3) 得 (3)。从空集开始即得有限 $A$ 的 (1)。

## 2. 有限前缀决定单个输入的归属

取 $r$ 使 $y\in I_r[X]$。对一切 $i\ge r$，有 $y\in v_i[X_*]\subseteq B_i$，故 $S(y)\subseteq r$。同时 $J_i(y)=y$。若 $f$ 是任意固定 $r$ 以下下标的严格递增自然数列，便有

$$
                      \Pi_f(y)=y,\qquad \Pi_f(R_A)=R_{f[A]} .
                                                                    \tag{4}
$$

首式按 [05 §2](05-sparse-iteration.md) 的有限跳号稳定值。第二式对无限 $A$ 用 54 的函数码定义，因 $\Pi_f$ 保持 $X_*,Y$，把 $\vec x_A$ 送到 $\vec x_{f[A]}$，目标 $M_{\operatorname{ran} f}$ 内的 $M_{f[A]}$ 及其低秩极限计算就是实际模型和实际计算。有限 $A$ 则直接用低图。

任意两个无限 $A,C$ 若在 $r$ 以下相同，可取两个这样的 $f,g$ 使 $f[A]=g[C]$。逐项把它们从 $r$ 起的入选点对齐，每个空档留出足够多的位置容纳两边原有的空档。由 (4) 得

$$
                          y\in R_A\iff y\in R_C.
$$

取 $C=(A\cap r)\cup[r,\omega)$。有 $I_r[X]\subseteq R_{[r,\omega)}$，故从后向前反复用 (3) 得

$$
                    y\in R_A\iff(\forall i\in A\cap r)\ y\in B_i .
$$

结合 $i\ge r$ 的自动所属，证明了 (1)。

由 [52 式 (5)](52-internal-seed-sets.md)、[55 式 (5)](55-bounded-seed-factors.md) 及 $x_i\in I_{i+1}[X]$，在 $A=\{j\}\cup[i+1,\infty)$ 上检验 $j\le i$ 即得 $S(x_i)$。$d_i$ 的式子用 55 式 (5) 同样给出。

## 3. 有限集的模型及全部模型的比较

对有限 $A$，用 $g_A|Y$ 对 $P=L(X_*)$ 作 57 的单步超幂即得 $L_A$。特别 $V_{\lambda_*+1}^{L_A}=R_A$。对任意 $A,B\subseteq\omega$ 都有

$$
  R_A\subseteq R_B\iff B\subseteq A,\qquad
  L_A\subseteq L_B\iff B\subseteq A\text{ 且 }|A\setminus B|<\omega .
                                                                    \tag{5}
$$

第一个用 (1)、(2)。第二个的必要性由低部包含及 $R_A\in M_B$，用 55 式 (5)。正向生成只须补证有限 $A$，其中每次删去一个 $i\in A$，记 $D=A\setminus\{i\}$，$t=g_{A\cap i}(x_i)$。$t\in R_D$ 因它在 $g_D$ 的值域中，并且 $g_A=(t^+)\circ g_D$ 在低端成立。因此

$$
                           R_A=[t^+[R_D]]_Y .
$$

证明同第 1 节的有限情形，故 $R_A\in L_D$。归纳即可。这里从任意位置作删除都可，也有 $L_D=L(R_A,t)$，用 56 式 (4) 的唯一原像恢复。

## 4. 整套底集恢复相应子列扩张

对任意 $A$ 有

$$
                          G[R_A]=M_A .
                                                                    \tag{6}
$$

此处左边表示用 $G=P[k]$ 的参数和 $R_A$ 作相对构造。有限 $A$ 时平凡。对无限 $A$，先由 $R_A\in M_A$ 得向内包含。在 $G[R_A]$ 中计算 $L_A$ 的规范平稳分割各块是否平稳。答案和在 $M$ 中一致，因为 $M$ 的每个 $\Theta$ 上 club 都包含 $G$ 中的一个 club。故 55 式 (6) 把 $b_A|\Theta$ 送入 $G[R_A]$。

取 $G$ 中任一双射 $c:\lambda\to V_\lambda$。这是可能的，$G$ 中的 $\lambda$ 不可达。其平坦码属于 $X_A$。令 $c'=b_A(c)$，则这个双射 $\lambda_*\to Y$ 的平坦码属于 $R_A\subseteq X_*$，从而也在 $G$ 中。用这两个单独的参数，

$$
              b_A|V_\lambda=c'\circ(b_A|\lambda)\circ c^{-1}.
$$

因此 $G[R_A]$ 中有 $I_0^A|V_\lambda$。在 $X_*$ 各成员上取此图的逆像，得全体 $X_A$。向内因为计算在 $M_A$ 中可作，向外因为 $I_0^A[X_A]\subseteq X_*$。于是 (6) 成立。此论证不要求在 $G$ 内由 $c$ 选出 $c'$，两个实际参数都属于 $G$ 已经足够。

同一证明还给出

$$
             G[I_0^A|\lambda]=G[I_0^A[\lambda]]=M_A .
$$

第二个参数是序数值域，其严格递增枚举恢复第一个。这两个参数在 $M_A$ 中由低图计算。
