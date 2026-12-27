# 有界种子模型由两组下标决定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [55](55-common-bounded-ultrapower.md)、[56](56-tail-generates-all.md)、[57](57-one-coordinate-test.md) 和 [迭代 58](../iterations/58-exact-bounded-intersection.md)。下标总满足 $A\subseteq B\subseteq\omega$，其中 $A$ 无限。令

$$
    R_{A,B}=[D_0^A[X_B]]_W,\qquad L_{A,B}=L(R_{A,B}).
$$

这是本稿的双下标记号，单下标仍用 iterate 的 $R_A,L_A$。特别

$$
       R_{A,A}=R_A,\qquad R_{A,\omega}=\widetilde R_A,\qquad
       L_{A,A}=L_A,\qquad L_{A,\omega}=\widetilde L_A .
$$

$W=V_{\lambda_*}^P$，方括号表示允许 $W$ 中的参数对函数码作有界求值，$D_m^A$ 取定义在**全 $X$** 的版本。令 $\subseteq^*$ 表示模有限包含。

**主要结论。** 对任意两组这样的下标，

$$
 \begin{aligned}
    G[R_{A,B}]&=M_B,\\
    L_{A,B}\subseteq L_{C,D}
      &\iff C\subseteq A\text{ 且 }B\subseteq^*D,\\
    R_{A,B}\subseteq R_{C,D}
      &\iff C\subseteq A\text{ 且 }
                    (B=^* A\text{ 或 }B\subseteq^*D).
 \end{aligned}                                                     \tag{1}
$$

记 $U=A\cup C,\ E=B\cap D$。则

$$
    R_{A,B}\cap R_{C,D}=
        \begin{cases}
            R_{U,U\cup E}& U\subseteq^* E,\\
            R_U& U\not\subseteq^* E .
        \end{cases}                                                \tag{2}
$$

第一行中只给 $E$ 补有限个下标。第二行右侧是旧底集内的子结构，**整个集合**未必在 $M_E$。这些公式不预设稀疏模型的全阶绝对性。

## 1　上标为变量时的超幂

固定 $A$。用 [55](55-common-bounded-ultrapower.md) 的 $b^A:M\to L_{A,\omega}$。则

$$
 \begin{split}
           b^A(X_B)&=R_{A,B},\qquad b^A(M_B)=L_{A,B},\\
      V_{\lambda_*+1}^{L_{A,B}}&=R_{A,B}\prec X_{\rm tar},
          \qquad X_{\rm tar}=W_A,\\
      R_{A,B}&=R_{A,\omega}\cap M_B,\qquad
      R_{A,B}\cap X_*=R_A.                                      \tag{3}
 \end{split}
$$

模型像指对定义取像。具体地，在 $M_B$ 中工作，以 $\vec x_B$ 为全列，以 $A$ 在它里面的位置为保留集。[迭代 05](../iterations/05-sparse-iteration.md) 把原论证搬成 $M_B$ 的论证。低图 $I_0^A|V_\lambda$ 和 $W$ 并未改变。用 55 的代表比较，把中间域取成 $M_B$，旧域计算的有界种子超幂就是 $b^A|M_B$。其值域坍缩的低部是 $R_{A,B}$，特别 $L_{A,B}\subseteq M_B$。两个交公式分别由 55 式 (4) 取中间域 $M_B,M_A$ 得到，第二个还用 $X_*\subseteq M_A$。

未坍缩的低部初等性可如下验证。$R_{A,\omega}\prec W_A$ 用 $D_0^A:X\to W_A$ 和 [迭代 54 §1](../iterations/54-hull-and-local-roots.md) 的 Tarski–Vaught 检验，底集上的 $\lambda$ 选择给出各个 $V_\lambda$ 输入所需的见证函数，其平坦码在 $X$。再沿 $b^A$ 将 $X_B\prec X$ 送到 $R_{A,B}\prec R_{A,\omega}$。初等性在此均逐公式验证。

固定第一个下标时，模型族满足

$$
 \begin{split}
       L_{A,B}\cap L_{A,D}&=L_{A,B\cap D},\\
       L(R_{A,B},R_{A,D})
                          &= L_{A,B\cup D}.
 \end{split}                                                       \tag{4}
$$

两行都是 [迭代 04](../iterations/04-intermediate-models.md) 的相应公式沿 $b^A$ 的像。这里 $B\cap D$ 包含无穷多个位置，故每个相关的 $M_F$ 都可用 $L(X_F)$ 定义。等式在目标内和外部相同，因为全部相对可构造类都只由给定参数和序数计算。

## 2　一张内部稀疏图

写 $t_{A,B}$ 为在 $M_B$ 内从全列 $B$ 保留 $A$ 的稀疏映射的 $V_\lambda$ 限制，令 $T_{A,B}=D_0^A(t_{A,B})\in R_{A,B}$。由 [迭代 09](../iterations/09-first-limit-enlargement.md) 在 $M_B$ 中的公式，

$$
      T_{A,B}\circ(D_0^A|V_\lambda)= D_0^B|V_\lambda .
$$

两边按共尾截段取正扩张，得

$$
           T_{A,B}^+D_0^A(z)=D_0^B(z)\qquad(z\in X).              \tag{5}
$$

这里对全 $X$ 的等式仅用同一低图和同一有界片段。特别对任意 $F\supseteq B$ 有

$$
               R_{B,F}=[T_{A,B}^+[R_{A,F}]]_W,\qquad
                              L_{B,F}\subseteq L_{A,F}.            \tag{6}
$$

由 (3)，$T_{A,B}\in R_{A,F}$。在 $L_{A,F}$ 中它是低图，且其在 $R_{A,F}$ 上的正扩张初等。这一点也可从 $L_{A,B}$ 内的结论逐公式经 $R_{A,B}\prec R_{A,F}$ 搬运，低图取像和正扩张的单个成员计算均在底集语言内。由 (5)，一次求值 $D_0^A(f)(y)$ 的像为 $D_0^B(f)(T_{A,B}(y))$，右侧在 $R_{B,F}$。该子结构含全部 $W$ 且初等于 $W_B$，故对进一步有界求值封闭。反向用常值函数给出的 $D_0^B[X_F]$ 即可。因等式右边可在 $L_{A,F}$ 内计算，模型包含也成立。

若 $B\setminus A$ 无限，由 56 在 $M_B$ 内的版本，

$$
             G[T_{A,B}]=G[T_{A,B}|\lambda_*]=M_B .                \tag{7}
$$

原 $G$ 在这次搬运下就是同一个类，因为 $X_*,k|\Theta$ 作为参数不动。若差集有限，$X_A=X_B$ 且 $R_{A,B}=R_A$，用 iterate 58 式 (6)。因而不论差集是否有限都有 (1) 第一行。

## 3　包含关系

若 $L_{A,B}\subseteq L_{C,D}$，先在 $\lambda_*+1$ 处看底集再与 $X_*$ 取交，即由 (3) 得 $R_A\subseteq R_C$。按 iterate 58，$C\subseteq A$。又 $R_{A,B}$ 本身属于 $L_{C,D}\subseteq M_D$，故 $M_B=G[R_{A,B}]\subseteq M_D$，由 iterate 04 得 $B\subseteq^*D$。反过来，若这两个条件成立，则 $D'=D\cup B$ 仅比 $D$ 多有限个点，$X_{D'}=X_D$。先用 (4) 扩大第二个下标到 $D'$，再用 (6) 将第一个下标缩到 $C$，得 $L_{A,B}\subseteq L_{C,D'}=L_{C,D}$。

若只知 $R_{A,B}\subseteq R_{C,D}$，同样有 $C\subseteq A$。当 $B\setminus A$ 无限时，$T_{A,B}$ 作为单个成员已在 $M_D$，故仍可用 (7) 得 $B\subseteq^*D$。当差集有限时 $R_{A,B}=R_A\subseteq R_C\subseteq R_{C,D}$。这证明了 (1) 的其余两行。

## 4　每个下标的单独检验

对于任意无限 $A$，

$$
 R_{A,\omega}=\{z\in W_A:(\forall i\in A)\
                              z\in[x_i^+[W_A]]_W\}.              \tag{8}
$$

向右由 $D_0^A[X]$ 对每个 $i\in A$ 都在 $x_i^+$ 值域内，及有界求值的定义。向左，取 $z=D_m^A(y)$，$y\in X$。令 $F$ 为 $A$ 的前 $m$ 点，$p=g_F|W$，则

$$
              z\in\bigcap_{i\in F}[x_i^+[W_A]]_W=[p^+[W_A]]_W .
$$

后一等式是 iterate 58 式 (1) 的有限形式，由 $X_*\prec W_A$ 搬运。具体地，对固定的有限列，检验有界求值表示是一阶的，作用图 $x_i,p$ 均在 $X_*$。$W$ 内的元素用“属于底集某个元素”判别。

又 $p\in D_m^A[X_A]$，因为先前各个 $x_i$ 都在该值域内，有限复合仍然在内。于是在 $D_m^A[X]\prec W_A$ 中，用 $p,z$ 反映上一行的存在断言。可取一个 $f\in D_m^A[X]$ 作为函数码和一个 $w\in W$，使 $z=p^+(f)(w)$。由 $p^+D_m^A=D_0^A$，即得 $z\in R_{A,\omega}$。证明不要求实际的任意 $W$ 参数都在 $D_m^A[X]$，反映时连求值点一起用存在量词给出。

当 $A\subseteq U$ 时 $W_U\prec W_A$。事实上 [迭代 45](../iterations/45-complement-base.md) 给出 $Z_{A,U}\prec X$，[迭代 46](../iterations/46-pullback-bases.md) 给出

$$
                W_U=\bigcup_{m<\omega}D_m^A[Z_{A,U}].
$$

每一项初等于 $W_A$，且这些项递增。后一条可用 $D_m^A=D_{m+1}^A\circ (J_m^A|V_\lambda)^+$。其中每个 $J_m^A|V_\lambda\in X_A\subseteq Z_{A,U}$，故在该子结构中闭合。于是 (8) 的共同参数检验对 $W_U,W_A$ 一致。令 $U=A\cup C$，用 $W_A\cap W_C=W_U$，便有

$$
                  R_{A,\omega}\cap R_{C,\omega}=R_{U,\omega}.   \tag{9}
$$

## 5　混合交

由 (3)、(9) 和 iterate 04，

$$
             R_{A,B}\cap R_{C,D}=R_{U,\omega}\cap M_E .
$$

若 $U\subseteq^*E$，则 $M_E=M_{U\cup E}$，用 (3) 得 (2) 的第一行。若 $U\not\subseteq^*E$，由 57 式 (3)，$W_U\cap M_E=X_*$，故右侧正是 $R_U$。

例如 $B=A,D=C$ 时，(2) 回到单下标族的交公式。对于模型，若 $U\subseteq^*E$，由 (1) 得 $L_{U,U\cup E}$ 是本族中包含在所取两个模型内的最大一个。若 $U\not\subseteq^*E$，它们在本族中没有公共下界。这里并未由底集交推出混合模型的全秩交，(4) 仅适用于第一个下标相同的情形。
