# 158　原始测度塔的每项共同分支检验都能通过，仍然必须允许任意标签

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[155](155-one-label-and-the-existential-predicate-test.md) 用带一个谓词标签的测度塔刻画自然延长的 $\Sigma^1_1$ 初等性。这里给出严格分离。甚至原来的不带标签塔还可有一个全域高完备超滤作其共同延长。

取 $d$ 最小使
$\mathsf{Row}_\omega^{(1)}(d,L,H,p)$ 成立。写 $D=U_p$，$X_\xi=V_{\xi+\omega}$，$\mathcal A=\mathcal A_\omega(d,D)$，$z=(d,D,H,p)$。在 $V_L$ 内取 [156](156-full-measures-between-adjacent-predicate-levels.md) 第三节从这张图导出的 $\mathcal N_0(d,D)$ 见证 $\mathcal K$。记 $\mathcal G_m=(\pi_m)_*\mathcal K$。由该篇最后一节，$V_L$ 中没有任何 $\mathsf{Row}_\omega^{(1)}$。

## 一　每张样本自己的规范测度塔

对 $A=(a,B,G,Q)\in\mathcal A$，仍写

$$
                 \mathcal U_m(A)
                     =\{Y\subseteq\mathcal A_m(a,B):\pi_m A\in Q(Y)\}.
$$

则有

$$
       \mathcal G_m=\mathcal U_m(z),\qquad
       Q_A(\mathcal U_m(A))=\mathcal G_m\quad(m\ge2)
                         \quad\mathcal K\text{ 几乎处处}.               \tag{1}
$$

第一式因为 156 的构造包含所有真种子 $z$ 通过的第一类检验，特别包含 $\pi_m A\in Y$ 的相应判定。第二式也只是一项第一类检验。在高处它说
$p(\mathcal U_m(z))=p(\mathcal G_m)$，必为真。对全部 $m$ 用可数完备性即可。此处用的是所给 $\mathcal K$ 的具体构造。

由 [157](157-fixed-parameter-reflection-between-two-uniform-levels.md) 式 (2)、156 式 (5)，对 $\mathcal K$ 几乎每个 $A$ 都有

$$
                 \mathcal T_0^{<\omega}(a_A,B_A,\vec{\mathcal U}(A)).
                                                                    \tag{2}
$$

事实上对固定的整个高端塔编码，用 156 式 (5) 对每个 $l$ 对应的 $\mathcal T_0^l$ 断言各反射一次，再取可数交。由 (1)，其局部编码恰好是样本自身的规范塔。

特别对几乎每个这样的 $A$，任意一列
$Y_m\in\mathcal U_m(A)$ 都有共同的真实极限行通过。同时可给定一个任意谓词和任意有限的复杂度界，要求这个分支保持该谓词的相应真值。另一方面，**每一张** $A\in\mathcal A$ 的 $Q_A^+$ 都不保持全部 $\Sigma^1_1$ 公式的真值。其整体资格可在 $V_L$ 内如实核验，否则该模型就有被排除的图。

## 二　这些塔还可以完整延长

固定满足 (2) 的 $A=(a,B,G,Q)$。令 $\mathcal A'=\mathcal A_\omega(a,B)$。则存在 $\mathcal A'$ 全幂集上的超滤 $\mathcal K'$，对 $V_a$ 中的指标交完备，所有有限层投影正是 $\mathcal U_m(A)$。

用所有标签 $(m,Y)$，$Y\in\mathcal U_m(A)$，列出事件 $\pi_m^{-1}[Y]$。任意由 $I\in V_a$ 编号的一批事件，将下标按 $m$ 分组，每组内由 142 的完备性在该有限层取交，空组取整层。所得是一列各层大集，因 (2) 有共同分支。故原来那一批事件也有非空交。

取 $g\in G$，在 $V_d$ 内用其临界点 $a$、首跳 $g(a)$ 重复 156 第三节的末段。由于所有标签及事件的总表都在 $V_{g(a)}$，可在像端一次用所有标签的逐点像求交。任取所得的一张种子，即给出 $\mathcal K'$。没有对所有 $A$ 同时选择 $g$ 或 $\mathcal K'$。

## 三　缺失的标签不能事先固定

给定任意 $W\subseteq X_d$。由 156 式 (2)，几乎每个 $A$ 都有

$$
                    W=Q_A^+(W_A),\qquad W_A=Q_A^{-1}[W].
$$

对这样的 $A$，155 的带 $W$ 标签的第 $m$ 层测度正是把 $\mathcal U_m(A)$ 的每个取样配上常数
$W_A\cap V_{a_A+m}$ 得到。因为这个常数的像就是种子用的 $W\cap V_{d+m}$。因此在满足 (2) 时，这个标签的所有共同分支检验都能通过，只需对常数截面应用原始塔的分支性质。甚至第二节的延长也可直接配上常数 $W_A$。

反过来，155 保证每张 $A$ 都有某个标签使分支检验失败。故得严格的量词次序分离

$$
  \begin{aligned}
      &\forall W\subseteq X_d\quad
             \mathcal K\text{ 几乎每个 }A\text{ 通过标签 }W,\\
      &\forall A\in\mathcal A\quad
               \exists W\subseteq X_d\quad A\text{ 不通过标签 }W .
  \end{aligned}                                                       \tag{3}
$$

第一行甚至可用 $V_d$ 内指标预先给出一批标签，要求在同一大集上全部通过。

## 四　一个统一的多值正规性反例

取 $Z\subseteq X_d^+$ 为以下 $\Sigma^1_1$ 集合。一个谓词属于 $Z$，若它编码一列 $Y_m\subseteq\mathcal P(V_{d+m})$，且存在 $W\subseteq X_d$ 满足全部 $W\cap V_{d+m}\in Y_m$。令 $F(A,y)$ 说 $y$ 是相同格式的局部编码，但在 $a_A$ 处没有这样的 $W$。这是第一类检验，因为关于局部谓词的量词全有界于 $X_{a_A}^+\in V_d$。

由 155 第三条的失败，对每个 $A$ 均有

$$
                  \exists y\in X_{a_A}^+\quad
                         F(A,y)\ \land\ Q_A^+(y)\in Z .
$$

但任何固定的 $Y\in Z$ 都满足 $F(A,Q_A^{-1}[Y])$ 几乎处处为假。直接用 156 式 (5)，或在高处取一张分支 $W$，用细性及可数完备性同时拉回 $Y,W$ 即可。于是 $\mathcal K$ 通过 $\mathcal N_0$ 的全部正规性要求，却对这一个共同的 $\Sigma^1_1$ 集合失去正规性。

特别，若还要求 $\mathcal K$ 对 $A\mapsto\operatorname{ran}Q_A^+$ 有任意外部单值函数的正规性，那么这张具体的非空候选表就连在一个大集上也没有选元函数。否则先选 $y_A$，再给 $Q_A^+(y_A)$ 用单值正规性，便得到上述不可能的固定 $Y$。这里只作单值正规性下的条件推论。

本篇和 154 的情形彼此补充。154 的原始塔自身可以没有分支。本篇通过所有不带标签的共同分支检验，仍有一个随样本而变的标签暴露失败。整个例子仅需一次 $\mathsf{Row}_\omega^{(1)}$ 作为相对上界。
