# Poveda 强迫的高超紧投影与不可达性保持

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 ZFC 背景下分析手稿 *A canonical model of set theory* §2.4 的 Poveda 强迫。本稿说明怎样选取一个锥，使同一锥的**满支撑可数乘积**保持给定高不可达基数。该方法没有给出把强迫齐次化所需的非可数支撑结论。最后一节解释直接改用 $\omega_1$ 多份可数支撑乘积的障碍。

## 1. 设定

固定超紧 $\lambda$，以及 $\Delta>\lambda$。令

$$
  \mathfrak M=(V_{\Delta+\omega},\in,\lambda,\triangleleft,\ldots)
$$

为固定可数语言结构，含这个集合的良序，允许附加手稿中的正规细测度等谓词。固定由良序给出的 Skolem 函数。令 $\Pi$ 为 $\mathfrak M$ 的可数初等子结构，按

$$
 x'\le x\quad\Longleftrightarrow\quad
 x\subseteq x'\quad\land\quad x'\cap\lambda
                      \text{ 是 }x\cap\lambda\text{ 的端延伸}
$$

排序。$\Pi$ 可数闭，递增并为下界。这里 $\Delta$ 也可作为常数加入，或在 $\Delta$ 为极限序数时由结构高度定义。

取 $\lambda<\theta\le\Delta$，假设 $\theta$ 是可测基数且为超紧基数的极限。可以只用下文列出的局部测度。取一个充分大的 $\chi>\Delta+\omega$，使 $\Pi$、它的满支撑可数乘积、这些强迫上的小于 $\theta$ 的序数子集的好名字及长度小于 $\theta$ 的 $\theta$ 中函数的好名字都在 $V_\chi$，并足以容纳下文的基本强迫计算。可取 $\chi$ 为更高的强不可达基数。

取 $\theta$ 上一个 $\theta$-完备超滤子 $F$，包含

$$
       T=\{\mu:\lambda<\mu<\theta,\ \mu\text{ 超紧}\}
$$

及一切尾段。这里只需把 $\theta$ 上的均匀测度由一个递增共尾映射转到 $T$，无需 $T$ 为原正规测度的一集。对 $\mu\in T$，取 $P_\mu(V_\chi)$ 上正规细超滤子 $D_\mu$，以 $D_{\mu,n}$ 表示它在 $P_\mu(V_{\Delta+n})$ 上的投影。序列

$$
                     d_n=\langle D_{\mu,n}:\mu\in T\rangle
$$

逐个属于 $V_{\Delta+\omega}$。无须 $(d_n:n<\omega)$ 整列属于该秩段。

**命题。** 若 $x_*\in\Pi$ 包含 $F$ 和各个 $d_n$ 作为元素，则对非空至多可数指标集 $I$，满支撑乘积

$$
                             P=(\Pi\upharpoonright x_*)^I
$$

保持 $\theta$ 为强不可达。指标可取自然数或 $\omega$。

## 2. 在所有坐标同时加一个高超紧基数

给 $p=(p_i)_{i\in I}\in P$ 和 $\gamma<\theta$。可选同一个 $\mu\in T$，$\mu>\gamma$，使对所有坐标同时成立

$$
             \operatorname{Hull}(p_i\cup\{\mu\})\cap\lambda=p_i\cap\lambda.
                                                               \tag{1}
$$

这里 Hull 均在 $\mathfrak M$ 中取。确实，给一个用 $p_i$ 中有限参数和变量 $\mu$ 写下的 Skolem 项，若值不在 $\lambda$ 则改记为 $0$，得到函数 $f:T\to\lambda$。因 $T=\operatorname{dom}(d_0)$，$f$ 由结构中已有参数定义，且其图属于该结构。故 $f\in p_i$。唯一的 $F$-几乎处处值在 $p_i\cap\lambda$ 中。对可数多个项、元组和坐标取交，再交 $\gamma$ 上方的尾段，即得 (1)。

于是可以加强 $p$ 至 $q$，各坐标都含同一 $\mu$ 和各个 $D_{\mu,n}$。固定这样的 $q,\mu$。以下工作在它的整个下方。

## 3. 高超紧基数给出的投影

取 $r\le q$ 和任意指定的有限多个 $V_\chi$ 参数，例如某个好名字。可取

$$
  Y\prec V_\chi,\qquad \sigma:V_{\bar\chi}\longrightarrow Y
$$

为传递坍缩的逆，使如下条件同时成立。

* $Y$ 包含指定参数及 $\mathfrak M,\Pi,P,\theta,\Delta,\lambda,\mu,r,x_*$，且 $\gamma+1,\lambda+1\subseteq Y$。
* $|Y|<\mu$，$\bar\chi<\mu$，$\sigma(\bar\mu)=\mu$，$\operatorname{crit}(\sigma)=\bar\mu>\gamma,\lambda$。记 $\bar\Delta=\sigma^{-1}(\Delta)$。对各 $n$ 记 $Y_n=Y\cap V_{\Delta+n}$，故 $Y_n=\sigma[V_{\bar\Delta+n}]$。
* 令

$$
           s_i=\operatorname{Hull}(r_i\cup\{Y_n:n<\omega\}).
$$

则 $s_i\cap\lambda=r_i\cap\lambda$，故 $s=(s_i)_{i\in I}\le r$。

前两项可按 $D_\mu$ 取几乎所有的 $Y$。在超幂中用 $j[V_\chi]$ 检验，因目标对 $|V_\chi|$ 长的列闭，坍缩就是原来的 $V_\chi$。第三项同样对几乎所有 $Y$ 成立。每个有限 Skolem 项使用的若干 $Y_n$ 均由最高的 $Y_m$ 恢复，该项在 $\lambda$ 中的值按第 2 节的办法由一个

$$
                 f\in r_i,\qquad f:P_\mu(V_{\Delta+m})\to\lambda
$$

计算。此图属于 $V_{\Delta+\omega}$，$D_{\mu,m}$ 属于 $r_i$，故 $f$ 的 $D_{\mu,m}$-几乎处处值在 $r_i$。再取可数交即可。

注意 $s_i$ 含有 $\sigma\upharpoonright V_{\bar\Delta+n}$ 作为元素。它可由 $Y_n$ 上成员关系的传递坍缩恢复，而且图本身在 $V_{\Delta+\omega}$。

**投影断言。** 对 $t\le s$，写

$$
                \pi(t)_i=t_i\cap Y
                   =\sigma[t_i\cap V_{\bar\Delta+\omega}].         \tag{2}
$$

则 $\pi(t)\in P\cap Y$，$t\le \pi(t)$。对每个 $u\le\pi(t)$，若 $u\in P\cap Y$，则 $u$ 与 $t$ 相容。

式 (2) 由各个 $\sigma$ 片段在 $t_i$ 中及初等性立得。$Y$ 在结构 $\mathfrak M$ 上对固定的 Skolem 函数闭，故 $t_i\cap Y$ 仍初等。$Y$ 对可数列闭，可从其坍缩的秩段及临界点看出，故投影在 $Y$ 中。$x_*$ 可数而属于 $Y$，所以 $x_*\subseteq Y$。$\lambda\subseteq Y$，故限制没有改变 $\lambda$ 痕迹。

为证相容，取 $v_i=\operatorname{Hull}(t_i\cup u_i)$。因 $u_i$ 为 $Y$ 中的可数集，$u_i\subseteq Y$。若一个 Skolem 项用 $t_i$ 中参数及 $\vec a\in u_i^k$ 算出 $\xi<\lambda$，取 $n$ 使 $\vec a\in(V_{\Delta+n})^k$。按前面相同办法将该项写成

$$
            f:(V_{\Delta+n})^k\to\lambda,\qquad f\in t_i .
$$

函数

$$
            \bar f(\vec b)=f(\sigma(\vec b)),\qquad
                       \vec b\in(V_{\bar\Delta+n})^k
$$

由 $t_i$ 中参数定义，且属于 $V_{\bar\Delta+\omega}$，故

$$
                         \sigma(\bar f)\in t_i\cap Y\subseteq u_i .
$$

因为 $\sigma$ 固定 $\lambda$ 以下各点，$\sigma(\bar f)(\vec a)=f(\vec a)=\xi$。所以 $\xi\in u_i$。这证明 $v_i\cap\lambda=u_i\cap\lambda$，使 $v_i$ 同时端延伸 $u_i,t_i$，断言得证。

直接推论是，若泛型 $G\subseteq P$ 包含 $s$，则 $G\cap Y$ 遇到每个属于 $Y$ 的稠密开集在 $Y$ 中的部分。事实上对任意 $t\le s$，在 $Y$ 内将 $\pi(t)$ 延伸到该稠密开集，再用相容性即可。所以可用坍缩后的泛型 $\bar G=\sigma^{-1}[G\cap Y]$ 计算每个属于 $Y$ 的低序数集名字。

## 4. 正则性和幂集界

给 $\gamma<\theta$ 及名字 $\dot f:\gamma\to\theta$。由第 2 节和第 3 节，稠密多个条件可按照含此名字的 $Y$ 作如上投影。因 $\gamma\subseteq Y$，每个 $f(\alpha)$ 均由某个 $Y$ 内条件决定，且该值在 $Y\cap\theta$ 中。故 $f$ 的值域被一个地面大小小于 $\theta$ 的集合覆盖，特别地 $\theta$ 仍为正则基数。

再固定 $\gamma<\theta$ 和泛型 $G$。先在 $G$ 中取第 2 节的 $q$，因而固定一个 $\mu$。令

$$
              S_i=\bigcup_{p\in G}p_i,\qquad
              B_i=S_i\cap V_\mu^{\rm ground}.
$$

以下所有名字共用这一组 $B_i$。对每个 $A\subseteq\gamma$，取地面的好名字 $\dot A$，由第 3 节在 $q$ 以下的稠密性，可取 $s\in G$ 及相应 $Y,\sigma$，使 $\dot A\in Y$。记 $\bar P=\sigma^{-1}(P)$，$\bar A=\sigma^{-1}(\dot A)$。则 $A=(\bar A)_{\bar G}$。逐项验证即可，对 $\alpha<\gamma$，相应反链或决定 $\alpha$ 归属的稠密集在 $Y$ 内，$\sigma$ 固定 $\alpha$。

要点是 $\bar G$ 可从 $\bar P,\lambda,\langle B_i:i\in I\rangle$ 恢复。对 $a\in\bar P$，

$$
 a\in\bar G\quad\Longleftrightarrow\quad
 \forall i\in I\ \bigl(a_i\subseteq B_i\
     \land\ B_i\cap\lambda\text{ 端延伸 }a_i\cap\lambda\bigr).       \tag{3}
$$

确实，在 $G$ 中低于 $s$ 的条件上，(2) 逐坐标成立。故 $a_i\subseteq B_i$ 等价于 $\sigma(a_i)\subseteq S_i$，且 $\lambda$ 痕迹不变。这里 $a_i$ 可数，故 $\sigma(a_i)=\sigma[a_i]$。必要性随即成立。

反之，若满足右边，对所需的各个点选取 $G$ 中各自含该点的条件。所有要求仅可数多个，因 $P$ 可数闭，这个条件列就在地面。泛型 $G$ 中有一个条件同时延伸全列。理由是对每个已选条件 $p$，与 $p$ 不相容或延伸 $p$ 的条件构成稠密开集，它们的可数交仍稠密。于是 $G$ 中有条件逐坐标包含所有 $\sigma(a_i)$。由 (3) 右边的端延伸要求，它也逐坐标延伸 $\sigma(a_i)$，故 $\sigma(a)\in G$。这证明 (3)。

因此固定 $\mu$ 和泛型的一组 $B_i$ 后，所有 $A\subseteq\gamma$ 均由一对地面参数 $\bar P,\bar A\in V_\mu^{\rm ground}$ 加这一组共同参数确定。原因是 $\bar\chi<\mu$，而所有坍缩后的对象在 $V_{\bar\chi}$ 中。地面 $V_\mu$ 的大小小于 $\theta$，故 $\gamma$ 的新幂集大小也小于 $\theta$。这完成第 1 节命题的证明。

## 5. 对齐次化的一个限制

对任一偏序 $P_0$，若有大小为 $\theta$ 的反链，则其 $\omega_1$ 份可数支撑乘积把 $\theta$ 的大小降到不超过 $\omega_1$。将反链补成极大反链，每个坐标给一个所遇反链成员的指标。对任何原指标，从任意条件挑一个新坐标，要求它遇到该指标是稠密的。这个问题在 $\theta$ 很大且每个单独因子保持 $\theta$ 时也存在。

原始无指定锥的 $\Pi$ 确实有如此大的反链。置 $\zeta=\omega_1<\lambda$。对每个 $f:\zeta\to\theta$，取一个含它和 $\zeta$ 的可数 Skolem 包 $x_f$。令 $s_f=x_f\cap\lambda$。若对每个长度 $\alpha<\zeta$ 的 $\theta$ 中序列 $t$，都只有少于 $\theta$ 个 $\xi$ 可使

$$
       \exists f\supseteq t^\frown\langle\xi\rangle\
                                 (\alpha\notin s_f),
$$

就可沿 $\zeta$ 递归，每次选余下的一个值，最终得到某个 $f$ 满足 $\zeta\subseteq s_f$，矛盾。故某个 $t$ 有 $\theta$ 个这样的后继。取见证并固定相同的 $s_f=s$，这是可能的，因为 $\theta$ 强不可达且正则。不同见证函数的首个分歧点 $\alpha$ 恰好不在 $s$，且 $\alpha<\zeta\in s$。任何同时延伸两个包的条件包含两个函数，因此能算出 $\alpha$，违反端延伸。

这说明不能仅凭满支撑可数乘积保持不可达，就把乘积扩大到 $\omega_1$ 个坐标以利用坐标置换。上述大反链论证没有处理任意指定锥，故未排除修改偏序或支撑的其它办法。
