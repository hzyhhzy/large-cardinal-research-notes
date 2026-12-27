# 16　高出一层的固定点塌缩，超滤决断与精确反射

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [14](14-exact-tail-recovery.md) 的 $T(\theta)=V_\theta^S$，$S=\mathrm{HOD}_x$，$S^+=\mathrm{HOD}_{a_0}$。为免与后续层下标混淆，记

$$
 U=J(T(\theta)),\qquad U^+=J(T_{a_0}(\theta)),\qquad
 P=U\cap V_\theta,\qquad U^+\cap V_\theta=T(\theta).
$$

最后一个等式是 14 (1)。$U,U^+$ 均为传递 ZFC 模型，且均认为 $\theta=J(\kappa)$ 强不可达。取图时再加上枚举所有 $V_{\theta+1}^{\mathrm{HOD}_z}$ 及其规范良序的统一表，$z$ 取所有可能的低尾类。表的下标允许超过 $\theta$，在 $Z$ 以前界住即可。于是 $V_{\theta+1}^S$ 的每个成员都最终被 $q_m$ 和 $r_m$ 同时固定，见 [07 §5](07-wellfounded-limit.md)。

## 1　构造

在 $U^+$ 里有一张图

$$
    r=J(r_0\restriction T(\kappa+1)):
          V_{\theta+1}^{U}\longrightarrow V_{\theta+1}^{U}.
$$

其在 $P$ 上的作用就是 [13](13-internal-shifts.md) 的 $l_0$。这里 $r_0$ 固定 $\kappa$ 和 $x$，故对 $T(\kappa+1)$ 是初等自图，且保持该秩段的规范良序。其限制在 $T(\kappa)$ 上等于 $q_0\restriction T(\kappa)$，因为每个更低秩段的规范双射宽度都小于 $\kappa$，两图在 $x$ 和 $\kappa$ 以下的序数上作用相同。这张限制图在 $S^+$ 中。对 $A\in T(\kappa+1)$，

$$
    r_0(A)=\bigcup_{\xi<\kappa} r_0(A\cap T(\xi)).
$$

右边能用上述限制图及 $T(\kappa+1)$ 在 $S^+$ 中计算，因为 $r_0[\kappa]$ 共尾于 $\kappa$。故 $r_0\restriction T(\kappa+1)\in T_{a_0}(\theta)$，沿 $J$ 取像就有 $r\in U^+$。

令 $Y=\operatorname{Fix}(r)$。由规范良序和最小见证，$Y\prec V_{\theta+1}^U$。取传递塌缩 $D$，逆塌缩记作 $j:D\to V_{\theta+1}^U$。这两个对象都在 $U^+$ 中。由 $Y\cap P=\operatorname{Fix}(l_0)=i[T(\theta)]$ 得

$$
   D\cap V_\theta=T(\theta),\qquad j\restriction T(\theta)=i,\qquad j(\theta)=\theta .
$$

这里 $\theta$ 作为 $V_{\theta+1}^U$ 的最大序数属于 $Y$，其前驱的固定部分恰为 $i[\theta]$。$D$ 是高度 $\theta+1$ 的集合结构，不把它当作有全体替代公理的内模型。

## 2　原模型的全部谓词都在塌缩里

对 $A\in V_{\theta+1}^{S}$，取充分晚的 $m$ 使各 $q_k,r_k$ 在 $k\ge m$ 时都固定 $A$。则

$$
    I(A)\cap V_\theta=J_m(A\cap T(\kappa_m))\in V_{\theta+1}^U .
$$

由 $r_m(A)=A$ 和 $r_m(\kappa_m)=\kappa_m$，右端被 $r$ 固定。这里和 13 (2) 一样，用

$$
      r=J_m(r_m\restriction T(\kappa_m+1)).
$$

其传递塌缩正是 $A$，因为对每个 $z\in T(\theta)$ 有 $i(z)\in I(A)$ 当且仅当 $z\in A$。所以

$$
  \boxed{V_{\theta+1}^S\subseteq D\subseteq V_{\theta+1}^{U^+},
         \qquad j(A)=I(A)\cap V_\theta.} \tag{1}
$$

不要求 $V_{\theta+1}^S$ 本身作为一个集合属于 $U^+$，也没有证明任一包含为等号。

## 3　精确反射及其方向

对任意公式 $\varphi$ 和任意有限组 $A_1,\ldots,A_t\in V_{\theta+1}^S$，

$$
 \boxed{\begin{aligned}
 &D\models\varphi(\theta,A_1,\ldots,A_t)\\
 &\ \Longleftrightarrow\quad
 \forall^\infty m\ \
 V_{\kappa_m+1}^S\models
       \varphi(\kappa_m,A_1\cap V_{\kappa_m},\ldots,A_t\cap V_{\kappa_m}).
 \end{aligned}} \tag{2}
$$

事实上沿 $j$ 送到 $V_{\theta+1}^{U}$，再按第 2 节充分晚的表示沿 $J_m$ 反射即可。右边对每个充分晚的 $m$ 各自都和左边等价。

因此当 $\varphi$ 表达对秩段的二阶断言时，真正对应的上层二阶域是 $D$。例如对 $A\subseteq\theta$ 在 $S$ 中，若 $A$ 在 $U^+$ 中平稳，则由 (1)，$D$ 中也没有避开 $A$ 的 club。由 (2)，所有充分晚的 $\kappa_m$ 上 $A\cap\kappa_m$ 都在 $S$ 中平稳。反之，若其中无穷多个不平稳，$D$ 中已有一个 club 避开 $A$，故在 $U^+$ 中也不平稳。不能只假设 $A$ 在 $S$ 中平稳便作此推论。

## 4　相对正规超滤对每份序列的判定

令 $F$ 表示 [06](06-cofinal-indiscernibles.md) 在 $S$ 上的相对正规超滤。若 $\langle A_\xi:\xi<\theta\rangle\in S$，各 $A_\xi\subseteq\theta$，则

$$
              \{\xi<\theta:A_\xi\in F\}\in D . \tag{3}
$$

把序列看成二元关系 $A\subseteq\theta^2$。在 $V_{\theta+1}^U$ 中考虑

$$
      W=\{\gamma<\theta:(\gamma,\theta)\in I(A)\}.
$$

对充分晚的 $m$，$W=J_m(\{\xi<\kappa_m:(\xi,\kappa_m)\in A\})$。该原像被 $r_m$ 固定，所以 $r(W)=W$。于是 $W$ 在 $Y$ 中，其塌缩为所有使 $(i(\xi),\theta)\in I(A)$ 的 $\xi<\theta$，正是 (3) 左侧。

若仅看 $S$，尚未证明 (3) 的决断集属于 $S$，也还不能把它当成 $F$ 在 $S$ 内的弱可容性。这里的好处是所有决断集都能放进同一个 $D$，同时有 (1) 和 (2)。

## 5　与单个不反射集的关系

把[第 20 篇](../main/20-single-nonreflection.md)中的基础 $H$ 换成 $S$，令

$$
          A_S=\{\alpha<\theta:\operatorname{cf}^S(\alpha)=\delta\}.
$$

$S$ 中 $\delta$ 正则，$q_n$ 固定 $x$ 和相应规范表，故该篇的证明仍表明 $S^+$ 在 $\theta$ 保留 $A_S$ 的平稳性，却在每个真初段的不可数共尾处消去反射。

另一方面，$U^+$ 的 $\theta$ 以下秩段恰为 $T(\theta)$，所以它在所有 $\alpha<\theta$ 上与 $S$ 计算相同的共尾性。于是 $A_S$ 在 $U^+$ 中就是共尾性 $\delta$ 的点集，当然平稳。(2) 此时只把平稳性反射回 $S$，在该模型里 $A_S$ 本来就在每个高于 $\delta$ 的正则基数处反射。$D$ 的二阶扩充没有带回 $S^+$ 的局部 club。事实上 $S^+$ 已经有 $\delta$ 的可数共尾列，而 $D$ 在 $\theta$ 以下只有 $S$ 的集合。
