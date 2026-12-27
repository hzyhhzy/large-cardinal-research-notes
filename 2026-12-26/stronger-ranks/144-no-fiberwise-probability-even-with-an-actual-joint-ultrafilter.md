# 144　整行取样有真超滤，按临界点逐纤维却连可数可加概率分布都不能指定

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇的禁止部分只用 $P(d,D)$ 中一个很弱的条件。令 $d$ 封闭，$D$ 为 $d$ 上的非主正规 $d$ 完备超滤。假设

$$
    \text{每个 }C\subseteq V_d\text{ 都有非平凡 }t:(V_d,\in,C)
       \prec(V_d,\in,C)\text{，且 }F_t=\{\xi<d:t(\xi)=\xi\}\in D.          \tag{1}
$$

由 [108](108-one-row-and-one-extra-level.md)，[142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的 $\mathsf{RowU}_m(d,D)$ 就满足它。任何一个样本 $A$ 都给一张目标为 $d$ 的行，由 108 得 $P(d,D)$，其响应中的每个成员固定首跳集的尾段。

## 一　固定一张概率分布就几乎逐点固定其序数

设 $t:V_d\prec V_d$ 非平凡，$t(\theta)=\theta<d$。令 $\nu$ 是 $\theta$ 上一张可数可加概率分布，定义在所有子集上，且 $t(\nu)=\nu$。则

$$
                  \nu(\{\xi<\theta:t(\xi)=\xi\})=1 .                  \tag{2}
$$

按 $\xi<\theta$ 递归定义 $f:\theta\to\omega$：

$$
         f(\xi)=
         \begin{cases}
             0 & t(\xi)=\xi,\\
             t(f\restriction\xi)(\xi)+1 & t(\xi)>\xi .
         \end{cases}
$$

第二行的图定义在 $t(\xi)>\xi$ 上，故此递归有意义。并且在被移动的 $\xi$ 处，$t(f)(\xi)=f(\xi)-1$，在固定处两边均为零。取
$E_n=\{\xi:f(\xi)\ge n\}$ 对 $n\ge1$，则

$$
                   t(E_n)=E_{n+1},\qquad \bigcap_{n\ge1}E_n=\varnothing.
$$

$t$ 固定实数，故 $\nu(E_n)=\nu(E_{n+1})$。由可数可加性，$\nu(E_1)=0$，证得 (2)。这里并不要求 $\nu$ 是超滤。

同理，若 $\mu$ 是 ${}^\omega\theta$ 上被 $t$ 固定的可数可加概率分布，则对每个坐标的推前应用 (2)，得到

$$
             \mu(\{s:\forall n<\omega\quad t(s(n))=s(n)\})=1 .        \tag{3}
$$

无须为各项选取任意见证。

## 二　真实外图的全部可数检验列

对封闭的 $a<d$，按 [旧稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 在 $V_d$ 中计算 $\rho_a$。令 $\theta(a)<d$ 是高于 $a$ 和该关系一切秩值的一个规范界，例如它们的上确界再加一。该关系及其秩计算都在 $V_d$ 内完成。对任一真图

$$
                         e:V_{a+1}\prec V_{d+1},
                        \qquad \operatorname{crit}(e)=a,\quad e(a)=d
$$

取

$$
          s_0^e=a,\quad U_n^e=\{X\subseteq a:s_n^e\in e(X)\},
                         \qquad s_{n+1}^e=\rho_a(U_n^e).
$$

记 $\Sigma_a\subseteq{}^\omega\theta(a)$ 为这样的全部 $s^e$。

若 $t:V_d\prec V_d$，$\operatorname{crit}(t)<a$，且 $t(a)=a$，则

$$
                   \Sigma_a\cap
             \{s:\forall n<\omega\quad t(s(n))=s(n)\}=\varnothing.      \tag{4}
$$

若有某列全部固定，由旧稿 63 第三节，固定 $a$ 和 $\rho_a(U_n^e)$ 便迫使 $t(U_n^e)=U_n^e$。由该稿第五节，$F_t\cap a\in U_n^e$ 对所有 $n$ 成立，与其第四节相矛盾。这里不需要 $t$ 保持 $e$。

## 三　逐纤维的排除

**定理。** 在 (1) 下，不存在 $Z\in D$ 及一族
$(\mu_a:a\in Z)$，使每个 $a$ 封闭，$\mu_a$ 是 ${}^\omega\theta(a)$ 上定义于全幂集的可数可加概率分布，且

$$
                            \mu_a(\Sigma_a)>0 .                        \tag{5}
$$

因此不仅没有逐个 $a$ 选择一条检验列的办法，连逐个 $a$ 指定一张给合法检验列正质量的概率分布都做不到。允许各 $\mu_a$ 完全不同，不要求它们把某张给定的全局超滤分解出来。

证明。每个 $\mu_a$ 都在 $V_d$，因为 $\theta(a)<d$。故整族图可作 $C\subseteq V_d$，由 (1) 取 $t$。取 $a\in Z\cap F_t$，且 $a>\operatorname{crit}(t)$。则

$$
                         t(\theta(a))=\theta(a),\qquad t(\mu_a)=\mu_a .
$$

由 (3) 和 (4) 立即有 $\mu_a(\Sigma_a)=0$，矛盾。即使 $\Sigma_a$ 本身不被 $t$ 保持，(4) 仍逐点成立。

对满足 (1) 的任意一张 [07](07-stationary-equations.md) 族 $K$，若 $S_K\in D$，也可用各跳点 $a$ 向后续首跳的转移产生的检验列。其外图目标为某个 $b\in(a,d)$，不必等于 $d$。因 $a,b,d$ 都封闭，$\rho_a$ 的计算在 $V_b$ 与 $V_d$ 中相同，其余论证不变。故 [10 第二节](10-outer-measure.md) 中单值选择的排除还有这个概率版本。只须把 $\Sigma_a$ 换成允许任意封闭目标 $b\le d$ 的合法列，(4) 仍成立，原因是应用到 $t\restriction V_a$ 的旧稿 63 只用 $a$ 处的同一列超滤。

## 四　全局反而有一张真正联合超滤

现在设 $\mathsf{RowU}_m(d,D)$，$\mathcal G$ 是 [142](142-a-single-extra-level-gives-a-normal-law-and-uniformization.md) 的见证。对 $A\in\mathcal A_m(d,D)$ 取

$$
                      s^A=s^{Q_A\restriction V_{a_A+1}}.
$$

联合分布

$$
                    W_*=(A\mapsto s^A)_*\mathcal G                     \tag{6}
$$

是 ${}^\omega d$ 上的 $d$ 完备超滤，第一坐标投影为 $D$，集中在 $\{s:s\in\Sigma_{s(0)}\}$。在给定的纤维上把它分解成 $D$ 对可数可加概率分布的积分，会使 (5) 在一个 $D$ 大集上成立，因此不可能。这里只需把这些分布的作用试在合法列这个事件上。

更精确地，对每个 $A$ 定义

$$
       W_A=\{X\subseteq{}^\omega a_A:s^A\in Q_A(X)\}.
$$

每个可数序列及函数图可用低秩配对编入 $V_{a_A}$ 的子集。为使整张超滤属于 $V_{a_A+2}$，这里将每条有界序列视为 $V_{a_A}$ 中的对象，这由 $a_A$ 正则不可数保证。于是

$$
                       Q_A(W_A)=W_*
                  \quad\text{在 }\mathcal G\text{ 几乎处处}.             \tag{7}
$$

确实由 142 式 (4) 对单值关系取一个固定的 $W$，使 $Q_A(W_A)=W$ 几乎处处。给定 $Y\subseteq{}^\omega d$，细性保证 $Y\in M_A$ 几乎处处。以 $Y=Q_A(X_A)$ 表示，就有

$$
            Y\in W\quad\Longleftrightarrow\quad
                X_A\in W_A\quad\Longleftrightarrow\quad s^A\in Y
$$

在大集上成立，所以 $W=W_*$。特别是 $W_*$ 的整个可数坐标联合分布都由**同一批**真实行送来。对每个坐标取投影可得同一个大集上的全部一元超滤公式。

因此在检验 (1) 与整行取样的相容性时，应当区分 (6)、(7) 和逐个临界点的条件概率表。前者从 142 的高一层前提推出，后者在更弱的假设下已经被排除。本文没有由此证明 142 上界本身的相容性。
