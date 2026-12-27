# 14　直接极限恰好恢复低尾模型的整段

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [13](13-internal-shifts.md)。对 $t\in X$ 写

$$
 S_t=\mathrm{HOD}_t,\quad T_t(\eta)=V_\eta^{S_t}.
$$

继续用 $S=\mathrm{HOD}_x$，$S^+=S_{a_0}$，$T(\eta)=V_\eta^S$，$a_m=q_m\restriction B$。取图时纳入 [04](04-hod-slices.md) 与 [08](08-tail-model.md) 的所有统一表，对每个 $\eta<\theta$ 和 $t\in X$ 都有规范双射

$$
   F_{t,\eta}:\alpha(t,\eta)\longrightarrow T_t(\eta),\qquad
   \alpha(t,\eta)<\theta.
$$

下文只处理集合高的模型，写成 $J$ 的参数均有足够的域高。

## 1　模型等式

有

$$
 \boxed{J(T_{a_0}(\kappa))=T(\theta).} \tag{1}
$$

右侧由低作用序列的尾等价类 $x$ 作参数。左侧先给低图首项 $a_0$，截到分歧点 $\kappa$，再沿 07 的直接极限取像。

**从左到右。** 记左侧为 $P_0$。固定 $\eta<\theta$，取 $\lambda<\theta$ 对所有 $t\in X$ 严格界住 $\alpha(t,\eta)$，这是 [02 §2](02-separated-pair.md) 的 OD 共尾性界。在充分晚的层有 $\eta<\kappa_m$，且 $q_m$ 固定 $\eta,\lambda$，并满足

$$
 q_m(T_{a_m}(\eta))=T_{a_{m+1}}(\eta),\qquad
 q_m(F_{a_m,\eta})=F_{a_{m+1},\eta}.
$$

故从 $x$ 的代表序列取 $a_m,a_{m+1}$，用 $\pi_\lambda[a_m^+[X]]$ 恢复 $q_m\restriction\lambda$，再用这两张规范双射转换，即可算出整个

$$
     q_m\restriction T_{a_m}(\eta):T_{a_m}(\eta)\to T_{a_{m+1}}(\eta)
$$

尾部。此处各层模型不同，公共宽度界保证一次解码仍可用。系统的传递塌缩是 $P_0\cap V_{I(\eta)}$，因为任一秩低于 $I(\eta)$ 的极限成员可在充分晚的层由秩低于 $\eta$ 的成员表示。连同规范双射一起作极限，就得到从一个序数到该传递集的双射。这个双射在 $\mathrm{OD}_x$ 中，取代表时删去有限个初项及重新编号均不影响结果。因此该传递集的每个成员都是 $\mathrm{OD}_x$。由 $\sup I[\theta]=\theta$ 取并，$P_0$ 的全部成员都属于 $S$，又秩低于 $\theta$，故 $P_0\subseteq T(\theta)$。

**从右到左。** 令 $U=J(T_{a_0}(\theta))$。它是传递的 ZFC 模型，且

$$
     U\cap V_\theta=P_0,\qquad P_0\prec U
$$

来自 $J(\kappa)=\theta$ 和 $T_{a_0}(\kappa)\prec T_{a_0}(\theta)$。$q_0\restriction T(\kappa)$ 属于 $S^+$。事实上，$q_0\restriction\kappa$ 可用 $r_0$ 固定 $\kappa$ 及低作用 $a_0$ 由 $\pi_\kappa$ 恢复，$q_0$ 固定 $x$，对 $\eta<\kappa$ 可用宽度低于 $\kappa$ 的规范双射恢复其在 $T(\eta)$ 上的图。该图的秩小于 $\theta$。因此

$$
      l_0=J(q_0\restriction T(\kappa))\in U.
$$

由 13 (4)，$\operatorname{Fix}(l_0)$ 按成员关系的传递塌缩恰为 $T(\theta)$，塌缩的逆映射是 $i$。塌缩在传递模型 $U$ 中绝对，所以 $T(\theta),i\in U$，于是 $T(\theta)\subseteq U\cap V_\theta=P_0$。这证明 (1)。

## 2　在 $S$ 里迭代

对 $n<\omega$ 定义

$$
 P_n=J(T_{a_n}(\kappa)),\qquad
 L_n=J(q_n\restriction T_{a_n}(\kappa)).
$$

这里 $P_n$ 的下标是本篇的新记号，与 [09](09-same-height.md) 中按高度截取 $P$ 的记号无关。于是

$$
 T(\theta)=P_0\supseteq P_1\supseteq\cdots\supseteq P,\qquad
 L_n:P_n\to P_{n+1}\text{ 初等},\quad L_n\restriction P=l_n .
 \tag{2}
$$

包含由 $S_{a_{n+1}}\subseteq S_{a_n}$ 及 $S\subseteq S_{a_n}$ 得出。初等性在 $n>0$ 时由 $q_n$ 固定 $\kappa$ 和 $q_n(a_n)=a_{n+1}$ 给出。$n=0$ 时，$q_0[T_{a_0}(\kappa)]\subseteq T_{a_1}(\kappa)$ 由秩的点像界给出，而 $T_{a_1}(\kappa)\prec T_{a_1}(\theta)$，故也成立。

整个序列 $\langle P_n,L_n:n<\omega\rangle$ 在 $S$ 中。对 $P_n$，只需在第 1 节左到右的证明中，将计算第 $m$ 层模型时的 $a_m$ 换成 $a_{m+n}$，层间图仍用 $q_m$。对 $L_n$，则在 $I(\eta)$ 以下用第 $m$ 层的 $q_{m+n}\restriction T_{a_{m+n}}(\eta)$ 逐点求值，和 [13 (3)](13-internal-shifts.md) 完全一样。公共的 $\lambda$ 对移位后各张双射仍适用。

$L_n$ 也是 $P_n$ 上的内部类，具体而言

$$
       L_n\in U_n=J(T_{a_n}(\theta)),\qquad
       P_n=U_n\cap V_\theta .
$$

因为 $q_n\restriction T_{a_n}(\kappa)$ 可由 $a_n$ 恢复，做法仍是用 $\pi_\kappa$ 和规范双射。$n>0$ 时 $q_n$ 自身固定 $\kappa$，首项时才需改用 $r_0$ 的恢复公式。

可在最初的固定标记中加入 $\delta<\chi<\kappa$，其中 $\chi$ 是外界正则基数。先由 [03](03-outer-reflection.md) 取一个，再要求新的分歧点高过它。于是 $J(\chi)=I(\chi)=\chi$，所有 $L_n$ 固定 $\chi$，且 $d_n<I(\delta)<\chi$。此时 (2) 的每步包含都严格。若 $P_n=P_{n+1}$，则 $L_n$ 是该模型的初等自图，且 $L_n\restriction\chi\in P_n$。在 $P_n$ 中分割 $\chi$ 以下共尾性 $\omega$ 的点为 $d_n$ 个平稳集，沿 $L_n$ 取像。新分割下标 $d_n$ 的一项平稳，却避开 $L_n\restriction\chi$ 的极限封闭点 club，矛盾，见 [09 §3](09-same-height.md)。

并且 $P\subsetneq\bigcap_n P_n$。每个 $S_{a_n}$ 都含整条 $\langle c_j:j<\omega\rangle$，从 $a_n$ 算出尾部，用有限多个序数参数补上初段。因而 $\langle d_j:j<\omega\rangle$ 在每个 $P_n$ 中，却不在 $P$ 中，因 $I(\delta)$ 在 $P$ 正则。

## 3　(2) 的直接极限就是 $i$

对每个 $m$ 定义

$$
     k_m=J_m\restriction T_{a_m}(\kappa_m).
$$

这里把它看成到 $T(\kappa_m)$ 的映射。事实上，在原来的第 $m$ 层开始，将每一层的模型都截在同一个 $\kappa_m$，用

$$
     q_j:T_{a_j}(\kappa_m)\to T_{a_{j+1}}(\kappa_m)\quad(j\ge m).
$$

第一步的点像落在相应秩段，之后每一步固定 $\kappa_m$。因此其直接极限为

$$
 J_{m+1}(T_{a_{m+1}}(\kappa_m))
   =J(T_{a_0}(\kappa))\cap V_{I(\kappa_m)}
   =T(\kappa_m),
$$

用到 (1) 和 [09 (1)](09-same-height.md)。初始图即为 $k_m$。这些都是 $V_Z$ 内有足够秩余量的集合计算。把整个定义沿 $q_m$ 搬运，重新编号后得到

$$
      q_m(k_m)=k_{m+1}.
$$

逐项取像时，计入 $q_j$ 在固定 $V_\zeta$ 上的限制即可，与 [13 §1](13-internal-shifts.md) 相同。于是对 $v\in T_{a_m}(\kappa_m)$，

$$
    q_m(k_m(v))=k_{m+1}(q_m(v))=k_m(v).
$$

因此 $z=k_m(v)$ 同样被以后各 $q_j$ 固定。

将 $m=0$ 处的整个截段系统沿 $J$ 取像，恰得 (2)。其传递塌缩为 $J(T(\kappa))=P$，初始图为 $J(k_0)$。任意 $z\in T(\theta)$ 按 (1) 写为 $z=J_m(v)=k_m(v)$，$v\in T_{a_m}(\kappa_m)$。于是

$$
      J(k_0)(z)=J_m(k_m(v))=J_m(z)=i(z).
$$

因此无须借用同靶唯一性定理来辨认极限图。

## 4　全域固定点多于 $i$ 的像

[13 (4)](13-internal-shifts.md) 给出 $\operatorname{Fix}(l_0)=i[T(\theta)]$。将 $l_0$ 换成 $L_0$ 后，右边严格变小。一个明确的额外固定点来自临界序列。令 $v$ 为 $\langle c_j:j<\omega\rangle$ 在 $\delta^\omega$ 中的尾等价类，允许两边分别去掉有限个初项。它属于 $T_{a_0}(\kappa)$，因为每条等价序列都可由原列和有限多个序数给出，且整个等价类同样可定义。$q_0(v)=v$，故 $L_0$ 固定 $J(v)$。但 $J(v)$ 含有 $\langle d_j:j<\omega\rangle$，所以不可能在传递模型 $P$ 中。

这也说明从 $L_0$ 的全域固定点不能直接按 13 的方法恢复 $i$。$L_0$ 的域和目标不同，不能假设它固定全域上的规范 HOD 良序。
