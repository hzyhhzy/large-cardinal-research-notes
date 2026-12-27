# 稀疏低秩底集在扩张地面上的生成

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [89](89-sparse-bounded-bases.md)、[90](90-coordinate-bases.md)，写 $K=K[A]$。$G=P[k]$ 是原始系统扩张首次极限，$P=L(X_*)$，$s:P\to P_\omega$ 是从 $k$ 开始再作一次首次极限的纯部分。

**定理。** 若 $A\subsetneq\omega$，则

$$
               G[K[A]]=M,\qquad
            K[A]\in M_E\iff \omega\setminus E\text{ 有限}.       \tag{1}
$$

当 $A=\omega$ 时 $K[A]=X_*\in P$。下文对无限真子集使用 $G$ 的高图，尚未在一般情形将 (1) 的 $G$ 换为 $P$。

## 1. 两次平稳判据合成

先设 $A$ 无限。写 $b=b_{t_A}:M\to\mathcal D_A$。在 $P$ 内按 [极限模型 30](../limit-models/30-stationary-generation.md) 取 $\mathrm{HOD}^P$ 在 $\Theta$ 上规范分割的各块 $B_\xi^P$，用 $B_\xi^K$ 表示 $L(K)$ 内同样的分割。因此 $b(B_\xi^P)=B_{b(\xi)}^K$，且 $b(\Theta)=\Theta$。对最后一点，$b$ 经有界种子因子分解 $\Pi_A:M\to M_A$，而 $\Pi_A(\Theta)=\Theta$，两因子在序数上不降。具体地，

$$
      r_A:\mathcal D_A\to M_A,\qquad
          r_A(b(f)(c))=\Pi_A(f)(c),\qquad c\in V_\lambda
$$

由低图 Łoś 关系得到初等性，正如 [60 §2](60-finite-powers.md)。

有

$$
         \{\eta:B_\eta^K\text{ 在 }M\text{ 中平稳}\}
                        =(b\circ s)[\Theta].                      \tag{2}
$$

为证，先在 $P\subseteq G=P[k]$ 用 ad 30 式 (1)，知 $B_\xi^P$ 在 $G$ 平稳当且仅当 $\xi\in s[\Theta]$。又 $M$ 的每个 $\Theta$ 上 club 都含 $G$ 的一个 club，见 ad 30 §1，所以此处可将 $G$ 换成 $M$。

在 $M$ 中 $b|\Theta$ 存在。取其极限闭点 club $C$，凡 $\alpha\in C$ 在 $M$ 有可数共尾列，都有 $b(\alpha)=\alpha$。若 $B_\xi^P$ 在 $M$ 平稳，则

$$
                    B_\xi^P\cap C\subseteq B_{b(\xi)}^K .
$$

因 $\mathrm{HOD}^P$ 中已有所需共尾列，故得 (2) 的向左包含。

反过来若 $B_\eta^K$ 在 $M$ 平稳，其每个点在 $L(K)$ 内已有可数共尾列。故在 $C$ 上这些点均由 $b$ 固定。$b$ 将原分割的定义域送到后一个分割的定义域，所以 $B_\eta^K\cap C$ 中每点都在某个 $B_\xi^P$，并迫使 $\eta=b(\xi)$。由单射性这个 $\xi$ 一致，$B_\xi^P$ 在 $M$ 平稳。由第一段它属于所需存活指标，即 $\xi\in s[\Theta]$，得 (2)。

## 2. 由低端固定点恢复原模型

$G[K]$ 是 $G$ 和 $M$ 之间的内模型，有同样的 $L(K)$ 及其分割。由上述 club 包含性质，(2) 左侧在 $G[K]$ 和 $M$ 中相同。所以 $G[K]$ 拥有 $b\circ s|\Theta$，即该集合的严格递增枚举。

由 $Y$、$k|Y$ 及各次移位的低阶直极限可计算 $s|\lambda_*$。这部分在 $P$ 中，并且

$$
                         b(s|\lambda_*)=s|\lambda_* .
$$

事实上 $Y$ 和 $k|Y$ 在 $M$ 中都有 $\lambda$ 上的良基关系码。$b$ 与 $\Pi_A$ 作用在单个码上一致，后者固定这两个对象。对给定 $\alpha<\lambda_*$，从 $k|Y$ 计算 $s(\alpha)$ 只用各个有限阶段 $\lambda_*$ 以下的序数系统及其传递坍缩。该坍缩绝对，因为在全序数系统内这些位置的代表对前驱封闭，而在 $P$ 中已有低图和良基关系。这一计算同样适用于 $b$ 的目标。

因而

$$
                b(s(\alpha))=s(b(\alpha)),\qquad
                b(\alpha)=\Pi_A(\alpha)\quad(\alpha<\lambda_*).
$$

第二式也用 $\lambda$ 上的关系码。故在 $G[K]$ 中用 $s|\lambda_*$ 反读 (2) 的枚举，得 $\Pi_A|\lambda_*$。

设 $j=\min(\omega\setminus A)$。有

$$
        \operatorname{Fix}(\Pi_A)\cap\lambda_*
           =\operatorname{Fix}(J_j)\cap\lambda_*=I_j[\lambda].
$$

一向因 $\Pi_A$ 可写成 $J_j$ 作首步，再接 $A\cup\{j\}$ 的稀疏映射。若被复合固定，也被 $J_j$ 固定。反向由 [14 式 (2)](14-shifted-nonreflection.md) 作用于移位系统，$J_j$ 的固定点在此恰为 $I_j[\lambda]$，故由其后全部 $J_l$ 固定。$G$ 上的稀疏作用是 [05 §2](05-sparse-iteration.md) 的逐点稳定值，故亦固定它们。由 [58 §4](58-exact-bounded-intersection.md) 对尾集 $[j,\infty)$ 的应用，$G[I_j|\lambda]=M$。这给出 (1) 第一式。第二式由 $G\subseteq M_E$ 及 [04](04-intermediate-models.md)。

## 3. 有限下标不必加高图

若 $F$ 有限，则

$$
            R_\omega=[g_F[K[F]]]_Y,\qquad
                       L(X_*,K[F])=M .
$$

一向由 90 式 (5) 及 $R_\omega\prec X_*$。反向因 $I_0[X]$ 在 $g_F$ 的值域中，用所有前缀根值域的交或按 [28 §1](28-seed-hulls.md) 的有限分解。它的这些原像由 90 式 (5) 全在 $K[F]$ 里，故向外也成立。$g_F$ 的有限低图可作为单独的 $X_*$ 参数使用，得 $R_\omega\in L(X_*,K[F])$，再用 [84](84-two-base-recovery.md)。这也完成有限情形的 (1)。
