# 从稀疏绝对性到原底集真提升

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

取 [39](39-stable-representations.md) 的符号。固定无限 $A\subseteq\omega$，$f$ 递增枚举它。以下假设有 39 式 (5) 的 $h_A:M_A\to M$，初等、固定序数以及每个 $X_A$ 成员，并把 $X_A$ 送到 $X$。等价地，假设该稿的 (4)。只需这一个 $A$ 的假设。我们不假定原始底集真见证保持 $X_*$。

令 $H^A=L_\Theta(X_A)$，$H=L_\Theta(X)$。取 [主 27](../main/27-expanded-sparse.md) 的 $Q_A$ 中的原始生成元

$$
                  F=J_0^A:H^A\longrightarrow H^A.
$$

其低图为 $a=\Pi_f(J|V_\lambda)\in X_A$，$Q_A=M_A[F]\subseteq D_A$。记 $D_A=M[\vec v_A]$，$Y_A=\bigcap_{i\in A}v_i[\Theta]$。

## 1　稀疏生成元在全基底上的延拓

**条件结论。** 存在 $u_A\in D_A$ 为 $H$ 上的真见证，且

$$
 \begin{split}
    u_A|V_\lambda &=a,\qquad u_A|\Theta=F|\Theta,\\
    u_A\circ h_A|H^A&=h_A\circ F,\qquad
         \operatorname{Fix}(u_A)\cap\Theta=Y_A,\\
                         M[u_A]&=D_A .                            \tag{1}
 \end{split}
$$

若 $A$ 余无限，这个 $u_A$ 必有 $u_A(X_*)\ne X_*$。这里对 $X_*$ 的作用取 proper 延拓。因而在 39 的充分条件下，不能从 [主 35](../main/35-no-sparse-lifts.md) 和 [迭代 33](../iterations/33-preserving-the-base.md) 中再去掉最后的保底集条件。

令 $H_\gamma^A=L_\gamma(X_A)$。每个

$$
              p_\gamma=F|H_\gamma^A\qquad(\gamma<\Theta)
$$

属于 $M_A$。这是 [主 01](../main/01-escape-and-stationarity.md) 的有界编码结论搬到 $M_A,Q_A$，可用 [主 27](../main/27-expanded-sparse.md) 的初等映射搬运。取

$$
                 u_A=\bigcup_{\gamma<\Theta}h_A(p_\gamma).
$$

该并在 $D_A$ 中可作，因为整张 $F\in Q_A$，$X_A\in M$，$h_A$ 可在 $M$ 中用构造项逐层定义。各图相容，定义域穷尽 $H$。对每个 $\gamma$，$M_A$ 中的集合满足关系给出

$$
  \forall \vec z\in (H_\gamma^A)^{<\omega}\quad
  H^A\models\varphi(\vec z)
       \iff H^A\models\varphi(p_\gamma(\vec z))
$$

对每个固定公式成立。将这个带 $H^A$ 本身作参数的断言用 $h_A$ 送到 $M$，就得到 $h_A(p_\gamma)$ 在 $H$ 中的部分初等性。故 $u_A$ 初等。$h_A$ 固定所有序数和每个 $X_A$ 的成员，特别固定低图，故有 (1) 首行。相容图的定义同时给出交换式。

有限及首次极限迭代在 $Q_A$ 中由 $F$ 生成，根恰为 $\vec v_A$。由 [主 26 §2](../main/26-independent-roots.md) 的解码同样在 $Q_A$ 中成立，$F|\Theta$ 连同 $X_A$ 与低图可重建 $F$ 及 $Q_A$。因此

$$
         \vec v_A\in Q_A\subseteq M[u_A]\subseteq D_A .
$$

得出最后一式。固定点公式可直接由 [30](30-stationary-generation.md) 和 [迭代 36](../iterations/36-stationary-indices.md) 推出。

## 2　稀疏映射本身

令

$$
                       t_f=(h_A\circ\Pi_f)|H .
$$

若 $f\ne\mathrm{id}$，则 $t_f$ 是 $N$ 中的真见证，并且

$$
              t_f|X=\Pi_f|X,\qquad
              t_f|\Theta=\Pi_f|\Theta,\qquad
                         u_A=t_f\cdot J .                         \tag{2}
$$

实际上 $\Pi_f|H\in N$，可在 $N$ 中对 [主 27](../main/27-expanded-sparse.md) 的稀疏直极限作有界计算，也可用低图及 $\Pi_f|\Theta$ 在构造项上解码。后一张序数图在 $N$ 中由 [迭代 05](../iterations/05-sparse-iteration.md) 的有限前缀稳定值计算。两条限制等式使用 $h_A$ 的固定性。非恒等时，临界点为 $\kappa_b$，其中 $b$ 是第一个遗漏的位置。应用 $t_f\cdot J$ 用 [主 25](../main/25-mixed-ultrapowers.md) 的混合提升计算，低图正是 $t_f(J|V_\lambda)=a$，由 $N$ 内真提升唯一性给出最后一式。

若所有无限稀疏模型都满足 39 式 (4)，取 $t_{\mathrm{id}}$ 为恒等，则

$$
                         t_f\circ t_g=t_{f\circ g}.
$$

这是因为两边在 $X$ 上由稀疏映射的复合律一致，再用唯一性。对有限遗漏，得到的就是原有有限移位普通复合。

## 3　与稀疏低码障碍的兼容性

[迭代 39](../iterations/39-sparse-hypothetical-lift.md) 讨论的正是 (1) 的低图。由该稿，若 $A$ 余无限，$u_A$ 的首次极限底集为 $W_A\supsetneq X_*$，但 $u_A(X_*)$ 和 $X_*$ 互不包含，均真包含于 $W_A$。这个结论与 $u_A\circ h_A=h_A\circ F$ 兼容。实际上

$$
                              h_A(X_*)=W_A.
$$

因为在 $M_A$ 中，$X_*$ 是从 $a$ 出发以自应用移位在基底上取首次极限得到的集合。这个计算只用 $a$ 和 $X_A$，在 $M$ 中对 $a$ 和 $X$ 做同一个计算就得到 $W_A$。详见 [迭代 09](../iterations/09-first-limit-enlargement.md)。因此 $M$ 中 $V_{\lambda_*+1}^{L(W_A)}=W_A$，且 $h_A(k|H_*)$ 是在 $L_\Theta(W_A)$ 上与 $k$ 有同一序数作用的真图。

本稿和 39 给出一个反向检验。若对某个无限 $A$ 能无条件排除 $D_A$ 中低图为 $a$ 的原始见证，则该 $A$ 的绝对性 (4) 失败，进而当前 $J$ 的一致稳定表示也必有失败实例。这里没有把任一方向的额外假设视为已证。
