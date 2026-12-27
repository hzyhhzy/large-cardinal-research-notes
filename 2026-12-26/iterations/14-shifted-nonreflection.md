# 非反射集在首次极限的两个位置

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [20](../main/20-single-nonreflection.md)、[21](../main/21-shift-coloring.md)、[22](../main/22-intersection.md)。使用

$$
   M=L(X),\qquad N_n=M[J_n],\qquad P=M_\omega,\qquad G=P[k].
$$

记 $P'=M_{\omega+\omega}$，$G'=P'[j_{\omega+\omega}]$，$s:P\to P'$ 为迭代，$\widehat s:G\to G'$ 为其扩展。$s$ 的临界点为 $\lambda$，$s(\lambda)=\lambda_*$。令

$$
  H=\operatorname{HOD}^{M},\quad H_*=\operatorname{HOD}^{P},\quad
  A=\{\alpha<\Theta:\operatorname{cf}^{H}\alpha=\lambda\},\quad
  A_*=\{\alpha<\Theta:\operatorname{cf}^{H_*}\alpha=\lambda_*\}.
$$

各模型共用这个 $\Theta$。把 20 的 $F,F_*$ 取为规范的严格递增连续共尾表，在 $A,A_*$ 上的分量写成 $f_\alpha,f^*_\alpha$。本文的星号上标在这两个表里表示换模型，$z^*$ 另表示最终像。

## 1. 全表及有界限制

$H\subseteq G$。事实上每个序数最终固定，因此 $\operatorname{OD}^M$ 的每个元素最终固定，故由 [Schlutzenberg 引理 6.4](https://arxiv.org/pdf/2006.01077) 得出包含关系。特别 $A,F\in G$，且

$$
     \widehat s(A)=A_*,\qquad \widehat s(F)=F_* .
$$

因为左边等于相应 $I_n$ 像的最终值，而所有 $I_n:M\to P$ 对定义使用同样的 $\lambda\mapsto\lambda_*$ 及 $\Theta\mapsto\Theta$。

对每个 $\beta<\Theta$，$A\cap\beta\in P$，表中有界的序数关系也在 $P$。这是 $P,G$ 在 $V_{\lambda_*+2}$ 上一致及对 $\Theta$ 以下有界序数关系的编码。$\langle f_\alpha:\alpha\in A\cap\beta\rangle$ 可按 $\beta\times\lambda\times\beta$ 上的关系处理。因此

$$
   s(A\cap\beta)=A_*\cap s(\beta),\qquad
   s(f_\alpha)=f^*_{s(\alpha)}\quad(\alpha\in A).
   \tag{1}
$$

此处没有断言整张 $F$ 或整个 $A$ 属于 $P$。

## 2. 共尾度与平稳性分离

对 $\alpha\in A$，在 $G$ 中有 $f_\alpha:\lambda\to\alpha$ 连续严格递增共尾，且 $\lambda$ 正则。故在 $G$ 和 $P$ 中 $\operatorname{cf}(\alpha)=\lambda$，在 $M$ 中则为 $\omega$。对 $\alpha\in A_*$，在 $P$ 中共尾度已经为 $\omega$。于是

$$
       A\cap A_*=\varnothing .
$$

$A$ 在 $G$ 中平稳，因它在 $M$ 中平稳。然而 $A_*$ 在 $P$ 中平稳、在 $G$ 中非平稳。后者用 $k\restriction\Theta\in G$ 的闭点 club 再取聚点，如 20。这样同一个 $\Theta$ 上，$\widehat s$ 把 $G$ 的一个平稳集送到 $G'$ 的平稳集，后者返回 $G$ 时失去平稳性。这个现象不要求 $G'$ 内部比较两者。

在 $G$ 中 $\lambda$ 不可达。对任何 $\beta<\Theta$，若 $\operatorname{cf}^G(\beta)>\lambda$，则在 $G$ 中 $A_*\cap\beta$ 已经非平稳。理由是 $P$ 有 20 的局部 club，且共尾度计算一致。此处不能把 $A_*$ 换成 $A$ 使用同一理由。

## 3. 固定点的精确枚举及共同迹

有

$$
    I_m\,''\Theta=\{\xi<\Theta:J_m(\xi)=\xi\}.
    \tag{2}
$$

左向右是 [Schlutzenberg 定理 4.2 证明中的 Claim 8](https://arxiv.org/pdf/2006.01077#page=22)。反过来，若 $J_m(\xi)=\xi$，则所有更晚的移位固定 $\xi$，所以 $I_m(\xi)=s(\xi)$。而 $s\restriction\Theta$ 在 $\widehat I_m$ 的值域中。事实上 $I_m\restriction\Theta$ 是 $N_m$ 中由初始测度的内部迭代给出的图，施 $\widehat I_m$ 正好得到 $s\restriction\Theta$。在值域内由 $s(\xi)$ 和这个单射取唯一原像，可知 $\xi$ 在 $\widehat I_m$ 的值域中。序数的原像仍是序数，故在 $I_m$ 的值域中，且原像小于 $\Theta$。这给出 (2)。

令 $C_s\in G$ 为 $s\restriction\Theta$ 的极限闭点 club。对 $\alpha\in A\cap C_s$ 有

$$
          s(f_\alpha)(\lambda)=\sup s\,''\alpha=\alpha .
    \tag{3}
$$

这里 $f_\alpha$ 在 $P$ 中，且 $\operatorname{crit}(s)=\lambda$。因此，只要 $J_m(\alpha)=\alpha$，即有

$$
          I_m(f_\alpha(\kappa_m))=\alpha.
    \tag{4}
$$

因为 $I_m(f_\alpha)=s(f_\alpha)$，且 $I_m(\kappa_m)=\lambda$。反之 (4) 由 (2) 蕴含 $J_m(\alpha)=\alpha$。在 $G$ 中还可从 (1)、(3) 写成 $f^*_{s(\alpha)}(\lambda)=\alpha$。

由此可把 20 的一条破坏机制写得更具体。在 $N_m$ 内的尾部

$$
       S_m=\{\alpha\in A\cap C_s:J_m(\alpha)=\alpha\}
$$

上，旧的回归函数 $\alpha\mapsto f_\alpha(\kappa_m)$ 是单射，且逆向求值由 $I_m$ 给出。$S_m$ 随 $m$ 增加，全部覆盖 $A\cap C_s$。但若 $\bigcup_m S_m$ 在 $M$ 平稳，绝不能仅凭每个有界部分都可计算而在 $M$ 中使用这列分解。这是 [22](../main/22-intersection.md) 的界限。

## 4. 保留平稳性的旧集合

定义

$$
       B=\{\alpha<\Theta:\operatorname{cf}^{H_*}\alpha=\lambda\}.
$$

则 $B\in H_*\subseteq P$，而且

$$
       A\cap C_s\subseteq B.
       \tag{5}
$$

事实上 (3) 给出 $f^*_{s(\alpha)}(\lambda)=\alpha$，其中 $f^*_{s(\alpha)}$ 是 $H_*$ 中的严格递增连续共尾表，且 $\lambda$ 在 $P$ 中正则，故在 $H_*$ 中也正则。这直接给出 (5)。另一证法是用 (4)，因为 $\kappa_m$ 在 $H$ 中正则，$\operatorname{cf}^H f_\alpha(\kappa_m)=\kappa_m$，施 $I_m$ 即得所求。

于是 **$B$ 在 $P,G,M$ 中都平稳，在 $M$ 中的每个真不等于 $\Theta$ 的不可数共尾度点都不反射**。平稳性用 (5) 及 $C_s\in G\subset M$，再向下绝对。非反射性用 20 的同一检验，但取 $H_*$ 的规范共尾表。$J_m$ 固定 $P$ 作为相对化的类，因为 $P=L(X_*)$，而 $X_*$ 被固定。所以 $J_m$ 固定 $H_*$ 的定义和这张表。$B$ 中的点在 $P,G$ 中共尾度为 $\lambda$，在 $M$ 中为 $\omega$。在给定 $\beta<\Theta$ 且 $\operatorname{cf}^M(\beta)>\omega$ 处，取 $J_m(\beta)=\beta$，其闭点 club 的聚点集在 $M$ 中避开 $B$。同样的结论对每个无限子列 $M_D$ 成立，用 05 的 $\Pi_f$ 搬运，因为 $B$ 被每个 $J_m$ 固定，故也被 $\Pi_f$ 固定。

低于 $\lambda$ 时在同一 club 上可双向计算。对 $\alpha\in C_s$ 和 $\tau<\lambda$ 有

$$
      \operatorname{cf}^{H}\alpha=\tau
        \quad\Longleftrightarrow\quad
      \operatorname{cf}^{H_*}\alpha=\tau .
      \tag{6}
$$

任一边都保证 $\operatorname{cf}^P(\alpha)<\lambda$。左边用该共尾序列在 $P$ 中的有界编码。于是 $s(\alpha)=\alpha$。由 $\widehat s$ 的最终像计算，$s(\operatorname{cf}^{H}\alpha)=\operatorname{cf}^{H_*}\alpha$，而 $s$ 固定 $\lambda$ 以下所有序数。

## 5. 反向投影的精确公式

若 $S\in H$ 且 $S\subseteq A$，令 $S_*=\widehat s(S)$。则在 $G$ 中

$$
   S\cap C_s =
     C_s\cap\{f^*_\beta(\lambda):
                       \beta\in S_*,\ k(\beta)=\beta\}.
     \tag{7}
$$

从左到右取 $\beta=s(\alpha)$，用 (3) 即可。反向用 (2) 在 $P\to P'$ 层的对应版本，$k$ 的固定点恰为 $s$ 的序数像。于是 $\beta=s(\xi)$ 且 $\xi\in S$。令 $\alpha=f^*_\beta(\lambda)=\sup s\,''\xi$，有 $\alpha\ge\xi$。若 $\xi<\alpha\in C_s$，则 $s(\xi)<\alpha$，与 $\alpha\le s(\xi)$ 矛盾，故 $\alpha=\xi$。

在这一固定点切片上还可反向读出

$$
   \beta=\sup_{j<\omega} k^j\bigl(f^*_\beta(\lambda)\bigr).
$$

这是因为 $f^*_\beta$ 被 $k$ 固定而 $k^j(\lambda)=\lambda_j$ 共尾于 $\lambda_*$。投影因而在此切片上单射。无须向 $P$ 下降这张固定点表，也不能由 (7) 推出 $S\in P$。

## 6. 一个 club 同时检验所有 HOD 共尾度层

对每个无限的 $H$-正则基数 $\delta<\Theta$ 定义

$$
   \bar\delta=\sup s\,''\delta,\qquad
   \Phi(\delta)=\operatorname{cf}^{H_*}(\bar\delta).
$$

上述函数在 $G$ 中。这里 $H$ 的正则基数表属于 $H\subseteq G$，其 $\widehat s$ 像是 $H_*$ 的表，因为所有 $I_m$ 都把相应定义搬到 $P$。

对任意极限 $\xi<\Theta$ 有

$$
  \operatorname{cf}^{H_*}(\sup s\,''\xi)
      =\Phi(\operatorname{cf}^H\xi).
  \tag{8}
$$

为证此式，取 $\delta=\operatorname{cf}^H\xi$ 和 $H$ 中连续严格递增的共尾函数 $a:\delta\to\xi$。则 $a\in P$，且 $s(a)\in H_*$，后者既可由全表的 $\widehat s$ 像计算，也可由 $I_m(a)$ 的最终值计算。若 $\bar\delta=s(\delta)$，则 $\sup s\,''\xi=s(\xi)$，而 $s(\delta)$ 是 $H_*$-正则基数。若 $\bar\delta<s(\delta)$，则

$$
                \sup s\,''\xi=s(a)(\bar\delta),
$$

由连续严格递增性得到 (8)。特别在 $C_s$ 上，

$$
       \operatorname{cf}^{H_*}\alpha=\Phi(\operatorname{cf}^H\alpha).
       \tag{9}
$$

从共尾序列直接比较还得 $\operatorname{cf}^G\Phi(\delta)=\operatorname{cf}^G\delta$，且 $\Phi(\delta)=\delta$ 对 $\delta\le\lambda$ 成立。

令 $D\in G$ 是任意一组小于 $\Theta$ 的无限 $H_*$-正则基数，令

$$
       T_D=\{\alpha<\Theta:\operatorname{cf}^{H_*}\alpha\in D\}.
$$

则以下四者等价。

1. $T_D$ 在 $G$ 中平稳。
2. $T_D$ 在 $M$ 中平稳。
3. $D\cap\operatorname{ran}\Phi\ne\varnothing$。
4. $T_D\cap\operatorname{acc}(\operatorname{Fix}k\cap\Theta)\ne\varnothing$。

由 (9)，1 推 3。对任意 $\delta$ 的整个 $H$-共尾度层都在 $M$ 平稳，因在 $H$ 中平稳且 [19 §1](../main/19-i0-nonreflection.md) 给出 club 比较。因此 3 推 2，2 推 1 由向下绝对性得出。在 (2) 的平移版本中 $\operatorname{Fix}k\cap\Theta=s\,''\Theta$，其所有聚点正是 $\sup s\,''\xi$，$\xi<\Theta$ 为非零极限。由 (8) 及 $\delta$ 自身也是这样的极限，3 等价于 4。

因而每个 $G\subseteq Q\subseteq M$ 的 ZF 内模型也给出相同的平稳性判定。若 $D=\{\tau\}$，$\operatorname{cf}^P\tau<\lambda$，则四者还等价于

$$
                     \tau\in\operatorname{acc}(\operatorname{Fix}k\cap\Theta).
      \tag{10}
$$

充分性直接取 $\tau$ 为交点。必要性是若 $\tau=\Phi(\delta)$，则 $\operatorname{cf}^P\delta=\operatorname{cf}^G\delta=\operatorname{cf}^G\tau<\lambda$，故 $s$ 在 $\delta$ 连续，从而 $\tau=s(\delta)=\bar\delta$。用到了 $P,G$ 对 $\Theta$ 以下有界序数关系的一致性。

## 7. 送回有限扩张

1 与 4 的等价是 $G$ 中关于 $k\restriction\Theta,X_*,\Theta$ 的一阶命题。(10) 的附加结论也只用了这些参数，因为 $\lambda=\operatorname{crit}(k)$。由 $\widehat I_m:N_m\to G$ 的初等性向下得到

$$
  N_m\models\quad
   \{\alpha<\Theta:\operatorname{cf}^H\alpha\in D\}\text{ 平稳}
   \quad\Longleftrightarrow\quad
   \exists\gamma\in\operatorname{acc}(\operatorname{Fix}J_m\cap\Theta)
      \quad\operatorname{cf}^{H}\gamma\in D ,
      \tag{11}
$$

其中 $D$ 可以是 $N_m$ 中任意一组无限 $H$-正则基数。单点 $D=\{\tau\}$ 且 $\operatorname{cf}^M\tau<\kappa_m$ 时，(11) 右边又等价于 $\tau\in\operatorname{acc}(\operatorname{Fix}J_m\cap\Theta)$。

固定 $H$-正则 $\tau$。其共尾度层在每个 $N_m$ 都非平稳，当且仅当 $\operatorname{cf}^M\tau=\omega$ 且对所有充分大的 $m$，$J_m$ 的固定点在 $\tau$ 以下有界。事实上若 $\operatorname{cf}^M\tau>\omega$，选 $m$ 充分大使 $J_m(\tau)=\tau$，在 $\tau$ 下迭代求可数共尾度的固定点，即得 $\tau$ 为聚点。若共尾度为 $\omega$ 就用单点判据及 $N_m$ 的递降性。特别 $\lambda$ 处的永久失去平稳性属于后一类，同时具有一个可见的共同终段，即 $[\kappa_m,\lambda)$ 无固定点。
