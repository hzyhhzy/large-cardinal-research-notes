# 首次极限扩张的显式 Prikry 表示

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[Schlutzenberg 定理 6.8 脚注 14](https://arxiv.org/pdf/2006.01077) 已提到 Goldberg 曾通报用某种 Prikry 强迫得到这一 ground。下面给出一个独立的具体实现，未核对是否是同一版本。这里不主张这个表示本身具有文献上的新颖性。

## 1. 迭代和种子

仍用 [01](01-mixed-cofinalities.md) 的记号，$X=V_{\lambda+1}$，$X_*=(V_{\lambda_*+1})^P$。记

$$
 i_n=j_n\restriction V_\lambda,\qquad
 i_*=j_\omega\restriction(V_{\lambda_*})^P,\qquad
 x_n=I_{n+1}(i_n)\in X_* .
$$

有限阶段的 $i_n$ 和 $i_*$ 均按平坦图编码。令 $k=j_\omega:P\to P$。用到 [同文命题 3.5、引理 3.12、定理 4.2 和 4.4](https://arxiv.org/pdf/2006.01077)。在 $G=P[k]$ 中有测度

$$
  U=\{A\subseteq X_*:\ i_*\in k(A)\}.
$$

它度量 $G$ 的全体 $X_*$ 子集，因为这些子集都已在 $P$。同样，长度小于 $\lambda$ 的 $X_*$ 子集序列都在 $P$ 中，故 $U$ 在 $G$ 中 $\lambda$ 完备。$k$ 的临界点为 $\lambda$。

每个 $x_n$ 作为 $(V_{\lambda_*})^P$ 上的自嵌入有

$$
 \operatorname{crit}(x_n)=\kappa_n,\qquad x_n(\kappa_n)=\lambda,\qquad
 x_n^+(x_n)=i_*.
$$

其中正号表示由有界片段拼出的自然延拓。最后一个等式由 $i_n^+(i_n)=i_{n+1}$ 搬运。$x_n^+$ 是 $X_*$ 上的初等自嵌入。令 $Z\subseteq X_*$ 收集满足这些自嵌入条件、临界点小于 $\lambda$、把临界点映到 $\lambda$ 且平方为 $i_*$ 的所有 $x$。则 $Z\in U$，可直接把 $i_*$ 代入 $k(Z)$ 检验。下文在 $Z$ 上用同一字母 $U$ 表示限制。

**准确的尾判据。** 若 $A\subseteq Z$ 在 $P$ 中且 $A\in\operatorname{ran}I_m$，则

$$
  A\in U\quad\Longleftrightarrow\quad x_n\in A
       \qquad(n\ge m).
$$

写 $A=I_n(B)$，则

$$
  k(A)=I_n(j_n(B)),\qquad
  A=I_{n+1}(j_n(B)),\qquad i_*=I_n(i_n).
$$

代入即得。每个 $G$ 中的 $A\subseteq Z$ 都能放入某阶段的值域，故 $U$ 恰是由序列 $\vec x=\langle x_n:n<\omega\rangle$ 最终所属给出的旧集合超滤。

## 2. 对角交

在 $Z$ 上定义

$$
  y\prec x\quad\Longleftrightarrow\quad
  \operatorname{crit}(y)<\operatorname{crit}(x)
       \ \wedge\ y\in\operatorname{ran}x^+ .
$$

不要求传递性。对每个 $y\in Z$，有 $\{x:y\prec x\}\in U$，因为 $k(y)=i_*^+(y)$ 且 $k(\operatorname{crit}(y))=\operatorname{crit}(y)<\lambda$。对 $a<b$ 有 $x_a\prec x_b$。事实上 $x_a=I_b(y)$ 对某个 $y\in X$ 成立，而

$$
 I_b(y)=x_b^+(I_{b+1}(y)).
$$

若 $F:Z^{<\omega}\to U$ 在 $G$ 中，则

$$
  \Delta F=\{x\in Z:\ \forall s\in Z^{<\omega}\
     ((\forall y\in\operatorname{ran}s\ y\prec x)\ \Longrightarrow\ x\in F(s))\}
      \in U .
$$

$F$ 的成员关系表由 $X_*$ 的子集编码，故 $F\in P$。在 $k(\Delta F)$ 中检查种子 $i_*$，每个需检查的 $s$ 的坐标必须在 $\operatorname{ran}i_*^+=k\,''X_*$ 内，故 $s=k(t)$ 对某个 $t\in Z^{<\omega}$ 成立。所需的 $i_*\in k(F(t))$ 由 $F(t)\in U$ 成立。

## 3. 单个尾集的强迫

在 $G$ 中取条件 $(s,A)$，其中 $s$ 是 $Z$ 中有限序列，任意较早项和较晚项均满足 $\prec$，且 $A\in U$。延长须保留原 stem，新加点均在原 $A$ 内，仍满足全部先后项的关系，新的尾集须包含于旧尾集。令 $H$ 为 $\vec x$ 经过的条件，即 $s$ 是其前缀且整个后尾在 $A$ 中。显然 $H$ 是滤子。由第 1 节，$\vec x\in M$，可用首次极限低秩映射的统一编码，或直接用 $X_*$ 由有限系统给出的直极限构造。

**命题。** $H$ 是 $G$-泛型。

取任意 $G$ 中的稠密集 $D$，在 $G$ 中称一个合法 $s$ 为好，若存在 $A$ 使 $(s,A)\in D$。给好 stem 标秩 $0$，之后在阶段 $\xi>0$ 把尚未标秩、但有 $U$-多一步延长已在更早阶段标秩的 stem 标为 $\xi$。如此递归直到稳定，稳定性只用每个被标 stem 的最小阶段组成集合。

若某个 $s$ 永不标秩，则它的 $U$-多一步延长也不标秩，因所有合法一步延长的末点组成测度一集。对每个未标的 $t$，令 $F(t)$ 为仍不标秩的合法延长末点集，其他参数令 $F(t)=Z$。由第 2 节，$(s,\Delta F)$ 的任意延长之 stem 都不标秩，违背稠密性。因此所有合法 stem 都有秩。对正秩 $t$ 再把 $F(t)$ 改为严格降低秩的合法延长末点集，零秩及非法参数处仍取 $Z$。$\vec x$ 的尾部全在新的 $\Delta F$ 内，所以任意靠后的某个前缀 $s_m=\vec x\restriction m$ 为好。

还须避免同时选取好 stem 的见证。用定理 4.4 及引理 3.12 的扩展迭代

$$
 \widehat I_m:M[j_m]\longrightarrow G,\qquad I_m\subseteq \widehat I_m .
$$

$G$ 的每个元素，包括 $D$，都属于充分晚的 $\widehat I_m$ 的值域。这由扩展直极限得出，也可由 $G=L(X_*,k\restriction\Theta)$ 逐项检查，因 $k\restriction\Theta=\widehat I_m(j_m\restriction\Theta)$，有限个 $X_*$ 和序数参数都在充分晚的 $I_m$ 值域内。选足够晚且好的 $s_m$。$s_m\in\operatorname{ran} I_m$，因为对 $a<m$ 有 $x_a\in\operatorname{ran} I_m$。由初等性，有 $A\in\operatorname{ran}\widehat I_m$ 使 $(s_m,A)\in D$。$A$ 是 $X_*$ 的子集，故其原像是 $X$ 的子集，已在 $M$ 中。于是 $A\in\operatorname{ran}I_m$。第 1 节的准确判据给出对每个 $n\ge m$ 有 $x_n\in A$，故 $(s_m,A)\in H$。泛型性得证。

## 4. 重建原模型

$\vec x$ 可由 $H$ 的 stem 并集读出。对任意 $y\in V_\lambda$ 有

$$
 I_0(y)=x_0\circ x_1\circ\cdots\circ x_{m-1}(I_m(y)).
$$

当 $\kappa_m>\operatorname{rank}(y)$，末项 $I_m(y)=y$。故在 $G[H]$ 中可读出 $I_0\restriction V_\lambda$。对任意 $b\subseteq V_\lambda$，有 $I_0(b)\in P$，将其沿上述映射取原像便得到 $b$。所以 $X\subseteq G[H]$ 且 $X$ 本身也属于 $G[H]$。反向包含由 $G\subseteq M$ 和 $H\in M$ 给出。由 $M=L(X)$，得到

$$
 G[H]=M.
$$

同理，任何无限子列 $\langle x_{n_\ell}:\ell<\omega\rangle$ 也为同一强迫的 $G$-泛型。只须在第 3 节对长度 $\ell$ 的前缀使用 $\widehat I_{n_\ell}$，而非 $\widehat I_\ell$。若只删去有限项，则余下的序列仍给出 $M$，因为被删掉的有限序列属于 $P$。任意无限子列是否都生成 $M$ 未由这一步推出。

## 5. 两种反链的区别

同一 stem 的条件相容。不能从这一点自动推出强迫的布尔完备化有 $\nu$ 链条件，因为在 $G$ 中未必能从每个非空开集选择一个条件。这里一个适用的检验是 [02](02-antichain-spectrum.md) 第 3 节，它对任意给出 $M$ 的泛型扩张都有效，在所取泛型中某个条件以下得到长度任意接近 $\Theta$ 的反链下界（条件可随长度而变）。第 4 节把布尔反链统一改成实际条件的论证专用于 Vop，不能原样套给这里的强迫。
