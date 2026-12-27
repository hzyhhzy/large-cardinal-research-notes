# 稀疏模型的可数完备种子恰好由值域尾部给出

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [03](03-prikry-presentation.md)、[主 33](../main/33-prefix-reading.md)、[极限模型 12](../limit-models/12-limit-cover.md)、[极限模型 43](../limit-models/43-sparse-approximation.md)。本稿加强 [极限模型 44](../limit-models/44-sparse-seed-incompleteness.md) 的空交例，给出若干底集上每个种子的充要条件，不需要 [39](39-sparse-hypothetical-lift.md) 的全域真图假设。

令 $A$ 无限。取任一初等映射 $F:M_A\to M_A$，假定 $F(X_*)=X_*$、$F(Y)=Y$，其中 $Y=V_{\lambda_*}^P$，且 $F$ 在 $N$ 中有可用的相应集合限制。以下例子包括 $F=(J_0^A)^{\circ n}$。给定 $b\in X_*$，记

$$
        U_b=\{D\in\mathcal P^{M_A}(X_*):b\in F(D)\}.
$$

称 $U_b$ 对 $M$ 可数完备，意为每个属于 $M$ 的 $U_b$ 成员列交非空。并不要求 $U_b\in M$。

**定理。**

$$
  U_b\text{ 对 }M\text{ 可数完备}
    \quad\Longleftrightarrow\quad
  (\forall^\infty i)\ b\in\operatorname{ran}(F(x_i)^+|X_*).
  \tag{1}
$$

只检验 $U_b\cap G$ 的可数完备性就够。这里 $x_i$ 逐个属于 $G$，整列取原始 $\vec x$，不删位。对 $F=(J_0^A)^{\circ n}$，若用 [40](40-incomparable-low-bases.md) 中的 $B_n$，则右边就是 $b\in B_n$，仍要求 $b\in X_*$。

## 1. 必要性

对 $i<\omega$，令 $R_i=\operatorname{ran}(x_i^+|X_*)$。这些集合在 $G$，而且任一 $y\in X_*$ 都在所有充分晚的 $R_i$ 中，由 03 的阶段值域。若右边失败，则有无穷多个 $i$ 使 $X_*\setminus R_i\in U_b$。这些补集组成的实际列在 $M$ 内，因为 $M$ 含有原始根列及所有实数。其交为空，矛盾。

## 2. 从空交名字产生下降秩

设 $\langle C_j:j<\omega\rangle\in M$，每个 $C_j$ 是 $G$ 中 $X_*$ 的子集，且 $\bigcap_j C_j=\varnothing$。取原始 Prikry 强迫的一个名字 $\tau\in G$，取实际滤子内的 $p=(s_0,D_0)$ 强迫 $\tau$ 为 $\mathcal P^G(X_*)$ 内空交序列。把 03 的种子测度记为 $Q$。

在 $G$ 内，对 $s_0$ 以上可出现在 $p$ 以下的 stem $s$，若有条件 $(s,D)\le p$ 强迫 $\tau(j)=\check C$，则给 $(s,j)$ 标上 $C$。同 stem 相容保证唯一性。令

$$
                 A_s=\bigcap\{C:C\text{ 为某一 }(s,j)\text{ 的标记}\},
$$

空交用 $X_*$。

写 $s_i=\vec x\restriction i$。对充分大 $i$，$s_i$ 的每个标记都是相应的实际值 $C_j$。事实上对每个 $s$，$Q$ 几乎所有一步延长同时保留全部已定标记。对单个标记，取作出决定的条件，其尾集保证一步延长也有同样决定，$j$ 只有可数个，故可取交。用 03 §2 对角化，再用 $\vec x$ 的尾部性质，得上述保留在实际前缀上从某步起一直成立。每个实际值最终都由滤子中某个条件决定，故前面保留下来的值必是实际值。

仍在 $G$ 内，给每个 $(s,y)$，$y\in X_*$，按如下规则标秩 $\rho(s,y)$。若 $y\notin A_s$ 标 $0$。其余各对，若 $Q$ 几乎所有合法一步延长 $s^\frown x$ 均已在更早阶段给 $(s^\frown x,y)$ 标秩，则在最早这样的正阶段标秩。以通常的单调迭代取到稳定。

所有这些对都有秩。否则固定一个无秩的 $(s,y)$。对每个 $t$ 若 $(t,y)$ 无秩，则 $Q$ 几乎所有合法的一步延长仍无秩。把这些大集按 $t$ 对角化，缩进 $p$ 的尾集，得到 stem 为 $s$ 的条件，其所有延长的 stem $t$ 都有 $y\in A_t$。取一个加强，决定某个 $j$ 上的值而且该值不含 $y$。这样的加强存在，因为 $p$ 强迫交为空，且每个值是旧集合。于是该加强的 stem 上就有一个不含 $y$ 的标记，矛盾。

## 3. 同时对值域内的全部参数降秩

对每个 $s$，$Q$ 几乎所有合法延长 $s^\frown x$ 满足

$$
    \forall y\in\operatorname{ran}(x^+|X_*)\quad
        \bigl(y\in A_s\ \Longrightarrow\
                      \rho(s^\frown x,y)<\rho(s,y)\bigr).
                      \tag{2}
$$

在 $q:G\to G_1$ 的测度种子 $i_*=k|Y$ 处检验。对应量词的范围恰为 $q\,''X_*$。对每个 $y\in A_s$，按正秩定义有 $Q$ 几乎处处的降秩，故 $q(y)$ 在种子处满足该式。这样便检验了全部需要的参数。这里 $q$ 是 03、[极限模型 14](../limit-models/14-prikry-commutation.md) 的扩张超幂，能作用于 $G$ 中的整张秩表，不要求秩表低于 $\Theta$。

再对 $s$ 作一次 03 的对角交，得 (2) 对所有充分大的 $i$ 在 $(s,x)=(s_i,x_i)$ 成立。对每个这样的 $i$，(2) 的实例全部参数都在 $G$，故在 $M_A$ 中也成立。现在假设 (1) 右边成立，且每个 $C_j\in U_b$。由 §2，充分大的 $i$ 有 $A_{s_i}\in U_b$。确切说，标记列对这个固定 stem 属于 $G$，每个有标记的项都是某个 $U_b$ 成员，因此 $b\in F(A_{s_i})$，不要求实际整列 $C_j$ 属于 $M_A$。

对上述各个 (2) 在 $M_A$ 内的实例施 $F$，取 $y=b$，得到对所有充分大的 $i$ 有

$$
               F(\rho)(F(s_{i+1}),b)<F(\rho)(F(s_i),b).
$$

矛盾。这就证明了 $U_b\cap G$ 对 $M$ 可数完备。

## 4. 从 $G$ 提回 $M_A$

对任意在 $M$ 内的 $U_b$ 成员列 $D_j$，在 $M$ 中为每个 $D_j$ 取 $M_A$ 内的逐点最终相等的 $G$ 集列 $\langle C_{j,n}:n<\omega\rangle$。这种列存在由 ad 12–13 的结论按 $\Pi_A$ 搬运到 $M_A$，同时选取只用 $M$ 的可数选择。对每个 $j$ 施 $F$ 于该列，由 $b\in F(D_j)$ 得 $C_{j,n}\in U_b$ 对充分大的 $n$ 成立。可用一列自然数同时记录各个起始处，即使 $U_b$ 只在 $N$ 中，这列自然数也已在 $M$ 中。由 §3，全部这些尾部的 $C_{j,n}$ 有共同点，它也属于每个 $D_j$。这证明 (1)。按 [极限模型 43 §4](../limit-models/43-sparse-approximation.md)，这还等价于存在到 $\mathcal P^M(X_*)$ 上的唯一可数完备延拓。

## 5. 可直接读出的种子

若 $F=(J_0^A)^{\circ n}$，(1) 的右侧在 [44 式 (3)](44-pointwise-limit.md) 中等价于 $b\in B_n$。那里的自然延拓作用在 $W_A$ 上，但对 $b\in X_*$ 的有无原像与这里一致，由 [46 §2](46-pullback-bases.md) 同一反读方法。特别对余无限 $A$ 及 $n\ge1$，由 40 式 (1)，

$$
 \begin{aligned}
    U_{x_i}\text{ 对 }M\text{ 可数完备}
       &\iff i<a_0\ \text{或}\ i=a_j,\ j\ge n,\\
    U_{d_i}\text{ 对 }M\text{ 可数完备}
       &\iff i\notin A.
 \end{aligned}
$$

其中 $d_i=g_{[0,i)}(x_i)$。

在 $X_A$ 上给定种子 $a\in X_A$ 时，用 $M_A$ 内的单射 $D_0^A:X_A\to X_*$ 推前。由 $F(D_0^A)=D_n^A$，所得种子为 $D_n^A(a)$。可数完备性双向等价，因为单射保证任意一列像集的共同点来自原来各集的同一个共同点。因此

$$
    \{D\in\mathcal P^{M_A}(X_A):a\in F(D)\}
      \text{ 对 }M\text{ 可数完备}
              \iff D_n^A(a)\in B_n .
$$

取 $n=1$、$a=J_0^A|V_\lambda$ 时，$D_1^A(a)=x_{a_0}$，恢复 ad 44 的失败例。这里并未将 $U_b$ 或其延拓视为对全部公式自动满足 Łoś 定理。
