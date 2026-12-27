# 在 $M$ 中把所有 $\lambda$ 大小的外部投影都纳入检验

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这里加厚 [05](05-normal-filter.md) 的滤子。大滤子在 $M$ 中构造，未声称它在 $K_0$ 中。用 [04](04-small-copies.md) 的输入及同一个 $\delta$。

## 1　把 $X$ 也纳入小副本

用 $X=V_{\lambda+1}$ 作为底集。令 $\mathcal E^X_\delta$ 由以下初等嵌入的射程 $T$ 组成

$$
 h:(X_\gamma,\in,\gamma,V_\gamma,W_\gamma;B_\gamma)
 \ \longrightarrow\ (X,\in,\lambda,V_\lambda,W;B).
$$

分号后的 $B,B_\gamma$ 是一元谓词。要求 $\kappa=\operatorname{crit}(h)<\gamma<\delta,\ h(\kappa)=\delta$，$h$ 逐点固定 $V_\kappa$，$\operatorname{cf}(\gamma)=\omega$，$V_\kappa\prec V_\gamma\prec V_\lambda$，且 $[h|B_\gamma]\in B$。所以

$$
             T\cap B=h[B_\gamma]\in\mathcal E_\delta,\qquad T\cap V_\lambda=h[V_\gamma].
$$

和 05 一样取基本集合 $C^X(R,\beta)$，要求 $\kappa>\beta$ 且 $T$ 对给定的可数列附加关系 $R\in M$ 初等。它们在 $M$ 内产生真、细、对角正规、$\delta$-完备的滤子 $F^X_\delta$。非空用 04，正规性用 05 中所有成功的最小代码参数的论证，此时模型是 $L(X)$，参数在 $X$ 中。可把底集换成 $a=T\cap V_\lambda$，由 05 的并集公式 $T=\{\bigcup_n a_n:(a_n)\in a^\omega\}$ 唯一复原。$h$ 的整张图可用 $X$ 平编码，因定义域 $X_\gamma\in V_\lambda$。

任一 $F^X_\delta$-正集 $P\in M$ 意指 $P\subseteq \mathcal E^X_\delta$，且它与每个基本集合相交。注意这里只考虑 $M$ 中的展开。

## 2　真实平稳的投影

**命题。** 若 $P\in M$ 是 $F^X_\delta$-正集，则对每个外部大小至多 $\lambda$ 的任意 $Y\subseteq X$，

$$
                    \{T\cap Y:T\in P\}
$$

在外部 $\mathcal P_\delta(Y)$ 上平稳。这里 $\mathcal P_\delta(Y)$ 指大小严格小于 $\delta$ 的子集，club 指关于包含关系无界且对长度小于 $\delta$ 的非空递增链取并封闭。

证明。先取外部的一个 club $C$。对每个有限 $s\subseteq Y$，在 $C$ 中递归取 $c_s$，包含 $s$ 和每个真子集 $t\subset s$ 的 $c_t$。若 $u\in\mathcal P_\delta(Y)$ 对此操作封闭，即对每个有限 $s\subseteq u$ 有 $c_s\subseteq u$，那么 $u\in C$。事实上

$$
                      u=\bigcup_{s\in[u]^{<\omega}} c_s .
$$

对任意大小小于 $\delta$ 的 $u$（不要求封闭），上式右边属于 $C$，用 $|u|$ 归纳即可。有限集由单调性，无限集的情形把 $u$ 写成长度 $\operatorname{cf}(|u|)$ 的递增并，每项更小，再用链封闭。

给每个 $s$ 取从某个 $\xi_s<\delta$ 到 $c_s$ 的枚举。$Y$、这些枚举和 $\xi_s$ 的整张表均在 $M$ 中。将 $Y$ 按至多 $\lambda$ 的序数重标号，表中出现的 $X$ 元素总数亦至多 $\lambda$，连同参数位置标记可平编码进 $X$。把表作为关系加入展开，任取 $P$ 中对此展开初等的 $T$。当 $s\subseteq T\cap Y$ 有限，$\xi_s\in T\cap\delta=\kappa$，所以每个小于 $\xi_s$ 的指标也在 $T$ 内。这使 $c_s\subseteq T\cap Y$，如愿。空的 $Y$ 显然。证毕。

对 $Y=V_\lambda$ 得到的是实际平稳多的 $h[V_\gamma]$，对 $Y=W$ 同理。若同时给定 $\lambda$ 长的整列 $(Y_i,C_i)$，外部每个 $Y_i\subseteq X$ 大小至多 $\lambda$，则同一编码还给出某个 $T\in P$，对每个 $i\in T\cap\lambda$ 都有 $T\cap Y_i\in C_i$。用闭包表作参数即可，不要求各 $C_i$ 本身在 $M$ 内。

## 3　和局部投票的关系

对 $A\subseteq D_B$ 属于 $K_0$，放

$$
                 P_A=\{T\in\mathcal E^X_\delta:
                 A\cap D_{T\cap B}\text{ 含外部 club}\}.
$$

由 05 的局部测度表，$P_A\in M$，甚至判定单个 $T$ 只须先取 $S=T\cap B$ 再算 $v(A)$。按 $P_A\in F^X_\delta$ 取大的 $A$ 仍给出对 $K_0$ 的族封闭的正规细真滤子，包含 05 中的 $G_\delta$。这一限制作为集合在 $M$ 中可得。每个 05 的基本展开可直接翻译为 $X$ 上的展开。若 $P_A$ 及 $P_{D_B\setminus A}$ 都是正集，则**两个**投票方向对所有上述 $Y$ 都给出真实平稳的投影。

此外，若 $Y\subseteq B,\ |Y|\le\lambda$，且 $A\cap D_Y$ 含外部 club，那么对 $F^X_\delta$-几乎所有 $T$，$A\cap D_{T\cap Y}$ 都含外部 club。只须把 $Y$ 和见证的可数列有限元操作放进展开。补侧相同。采用 [确定性 分支 03](../determinacy/03-reflected-games.md) 的附加条件时，每个这样的 $Y$ 都有一个方向适用。注意 $T\cap Y$ 的投票不必和 $T\cap B$ 相同。

更一般，假定某个外部证书是一列 $f_n:B^{m_n}\to B$，使对这些操作封闭的每个可数集合均在 $A$ 内。若存在 $M$ 中的一族 $H_n(t)\subseteq B$，使

$$
             f_n(t)\in H_n(t),\qquad |H_n(t)|<\delta
             \quad (n<\omega,\ t\in B^{m_n}),
$$

则 $P_A\in F^X_\delta$。的确，取 $T$ 对全部这些关系初等，并加入表示“存在 $\xi<\delta$ 上的该纤维的枚举代码”的关系。每个单独的枚举代码都在 $X$ 中；对 $t$ 来自 $T\cap B$，可取 $\xi$ 及代码在 $T$ 里，因而 $H_n(t)\subseteq T\cap B$。于是小板自身对证书封闭，给出所求投票。这个证明不要求联合选取全部枚举。

尚缺的是把 $\lambda$-大小投影上的平稳性提升到完整 $B$ 或 $X$，或充分控制完整证书的输出范围。后者即便在 $M$ 中可行，还须另证所得测度在所要的内模型中可得。
