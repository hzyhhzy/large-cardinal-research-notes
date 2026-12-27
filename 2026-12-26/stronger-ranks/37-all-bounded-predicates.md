# 37　同一超滤同时支撑每个外加谓词

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

在 [36](36-the-seed-cut.md) 的初等段上可使原先的弱正规超滤服从更强的要求。以下 $H_b=E[b\times X]$，$\mathfrak H=(H,\in,E,\Pi,P,X,d)$，$\mathfrak H_b$ 是取相应论域的限制。外加谓词 $P\in\mathcal C$ 可任意先给。

**定理。** 在 $W'$ 中有任意大的正则 $k<K$，有 $d<k$ 及传递的 $H_k\prec\mathfrak H$，并有一个 $k$ 上的弱正规超滤 $D_*$，满足 [34](34-elementary-cuts.md) 的反射式，且对每个

$$
                     Y\subseteq H_k,\qquad \xi<d
$$

均有一张初等自图

$$
            j:(\mathfrak H_k,Y)\prec(\mathfrak H_k,Y),
            \qquad \xi<\operatorname{crit}(j)<d,\qquad
            \{\alpha<k:j(\alpha)=\alpha\}\in D_* .
                     \tag{1}
$$

给定 $\xi_0<d$，还可要求 $D_*$ 对所有长度不超过 $\xi_0$ 的交封闭。任意一个 $W'$ 中的 $K$ 上闭无界集可在事前列为谓词，故这些 $k$ 在 $W'$ 中平稳。

## 一　在同一固定高度取最小上目标

在 $V_L$ 中固定足够高的 $\eta<L$，使 $\mathfrak H$ 及其所用的集合、全部 $\mathcal C$ 成员与有界限制图都在 $V_\eta$ 内。为方便下节使用 [24](24-finite-ordinal-parameters.md)，将 $\eta$ 取大到对 $d$、所需的有限个序数、某个 $X$ 成员定义的 $P,E,\Pi,\mathfrak H$ 等具有一处共同正确的反射高度，并把该高度也列为固定标记。有关定义的存在见 [26](26-inner-feedback-model.md) 与 [28](28-bounded-sequences.md)。所有事前的固定标记可一次编入 [31](31-two-external-actions.md) 取图的要求，特别是 $\eta$ 本身。

考虑 $V_{\eta+\omega}$ 的初等自图类 $\mathcal J$，要求它们固定上述诸对象和标记，临界点小于 $d$。这只是 $V_L$ 内一个集合。用 31 给出的两张高图限制到 $V_{\eta+\omega}$，取得一个可任意大的 $k$ 及一对图。固定这处 $k$，在 $\mathcal J$ 中所有满足下列条件的对 $u,v$ 中取最小的 $\ell$。

$$
\begin{gathered}
       u(k)=k<v(k)=\ell,\qquad
       u\restriction X=v\restriction X,\qquad
       u\restriction k=v\restriction k,\qquad
       \operatorname{crit}(u)=\operatorname{crit}(v)>\xi_0 .
\end{gathered}
$$

两图在 $K$ 中不再有相同下标的共同像。若 $\beta>k$ 时 $u(\beta)=v(\beta)$，用 $\pi_\beta$ 以一项 $X$ 输入读出 $k$，将推出 $u(k)=v(k)$。故 [33](33-omitted-images.md)、[34](34-elementary-cuts.md)、[36](36-the-seed-cut.md) 的相应结论仍全部适用。令

$$
                    D_*=\{A\in\mathcal P(k)^{W'}:k\in v(A)\}.
$$

## 二　任何同高度且固定 $k$ 的图都通过

取 $w\in\mathcal J$ 固定 $k$。令 $q=u\cdot w,\ p=v\cdot w$，其中应用按有界秩段取像后并起。这里各图固定 $\eta$，因而也逐项固定 $\eta+n$，$n<\omega$。在每个充分高的共同固定秩段上，新图是原来限制图的像。因而它们是 $V_{\eta+\omega}$ 的初等自图，可将每个有限公式的参数置于有余量的固定秩段验证，或用下段给出的等价证明。低于 $\eta$ 的各标记仍固定。

为避免把秩段的满足误当成整域满足，也可以一开始只在 $V_\eta$ 上取两张新图，先用 $V_{\eta+\omega}$ 中的 $w\restriction V_\eta$ 取像。对整域应用的初等性，若 $w$ 为 $V_{\eta+\omega}$ 的自图，则对任一有限公式 $\varphi$，其在 $V_{\eta+\omega}$ 上对参数 $x\in V_{\eta+n}$ 的真值可以逐个公式定义为 $V_{\eta+n}$ 上的一个子集。该子集属于 $V_{\eta+\omega}$，并在此域内由同一公式和 $\eta+n$ 定义。$u,v$ 均保持它，$w\restriction V_{\eta+n}$ 也对这些参数保持该子集。因此两张像限制在 $V_{\eta+n}$ 上保持同一真值。取遍 $n$ 即得整域初等性。

在 $H$ 上，$q=u(w\restriction H), p=v(w\restriction H)$。它们在 $X$ 上相同，因为低图 $w\restriction V_d$ 编码在 $X$ 中，两图对它取相同的像。对任一 $\alpha<k$，图 $w\restriction\alpha$ 属于 $H_k$。用 $w\restriction V_d,\alpha,w(\alpha)$ 与 $\Pi$ 即可唯一读出它，所有参数已在 $H_k$ 中。故

$$
          q\restriction u(\alpha)=u(w\restriction\alpha)
              =v(w\restriction\alpha)=p\restriction v(\alpha).
$$

由 $u[k]$ 共尾于 $k$，$q,p$ 在 $k$ 以下一致。它们的共同临界点为 $u(\operatorname{crit}w)=v(\operatorname{crit}w)$。

若 $\operatorname{crit}(w)>\xi_0$，则这两张新图均符合临界点下界。由 $q(k)=k$，$p(\ell)=\ell$，若 $p(k)>k$ 就得到严格小于 $\ell$ 的新上目标。故必有 $p(k)=k$。沿 $v$ 求值即得

$$
        \{\alpha<k:w(\alpha)=\alpha\}\in D_* .
$$

这一论证对于加了临界点下界的最小化，只断言给临界点也超过该下界的 $w$。去掉最小化中该下界时，对 $\mathcal J$ 内每张固定 $k$ 的图都成立。

## 三　任意谓词的检验

给定 $Y\subseteq H_k$ 属于 $W'$，因 $H_k\in H$，有 $Y\in H$。故 $Y=E(\beta,y)$，其中 $\beta<K,\ y\in X$。用 [24](24-finite-ordinal-parameters.md) 取高处自图，除第一节的标记外再固定 $k,\beta,y$，临界点大于 $\max\{\xi,\xi_0\}$。具体地可将所有 $X$ 输入和临界点下界用低标签合并，固定下界并用首跳无界，使全族临界点超过下界。限制至 $V_{\eta+\omega}$ 后得 $w\in\mathcal J$，它固定 $H_k$ 及 $Y$。

第二节已证明它的固定点集通过 $D_*$。限制到 $H_k$ 即为 (1) 的图。该图本身在 $H$ 中，由 [30 第三节](30-hereditary-small-model.md) 即得。初等性及 (1) 均为 $W'$ 内集合的检验。由是可得内部陈述，无须把整张高图放入 $W'$。

本篇保证每个谓词单独可处理。它不要求有一个选择函数同时给全部谓词指定响应，也没有把 $D_*$ 当作 $k$ 完备超滤。
