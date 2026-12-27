# 152　短外图下的梯子计算，收尾校核稿

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> 本篇只列迁移步骤，完整证明仍待核对。

本篇是[150](150-many-lowenheim-skolem-heights-from-one-unbounded-family.zh-CN.md)、[151](151-every-ultrafilter-rank-layer-has-a-low-code.zh-CN.md) 的后续**待独立复核**推论。采用该两篇的 (P)、(F) 与记号，不把 p 直接作用到 d 上的超滤。以下逐项注明如何替代[原稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md) 的长外图前提。

令 $\mathscr U$ 为全部 d 完备超滤，$o(B)=\operatorname{otp}({}^dd/B)$，$K=\sup_{B\in\mathscr W}(\rho(B)+1)$。取 $D_\eta=\{A\subseteq d:\eta\in p(A)\}$，$s_0=d,\ s_{n+1}=\rho(D_{s_n})$。拟得

$$
 K=\sup_n s_n=\sup_{B\in\mathscr U}o(B)=
       \sup_{B\in\mathscr W}o(B)=\Theta^{W_0}(V_{d+1})
           <\Theta^{V_L}(\mathcal P(d)).
$$

各 $s_n$ 严格递增且正则。K 在 $V_L$ 可数共尾，在 $W_0$ 正则。

1. 每个 $D_\eta$ 都 d 完备，且函数商按种子求值为良序。由[固定方程路线 59 第二节](../stronger-ranks/59-short-outer-map-and-all-ultrafilter-ranks.md)，$\rho(B)\le o(B)<\Theta^{V_L}(\mathcal P(d))<L$。各主超滤按集中点次序严格递增且都是 $D_d$ 的前驱，所以 $K>d$。
2. 对 $d\le\eta<K$ 取 $H_\eta=\{p(f)(\eta):f:d\to V_d\}$，$\sigma_\eta$ 为首漏序数。沿 p 搬运有界相对化定义可见 $H_\eta$ 对 $V_L$ 内有限参数的唯一定义封闭。d 由 $\eta$ 读出为首个满足 $\Theta(\mathcal P(\alpha))>\eta$ 的 $\alpha$，故 $X=V_{d+1}\subset H_\eta$。若 $\gamma\in H_\eta\cap K$，则由 151 第二节得整个秩层 $\mathscr W_\gamma$ 的每一项均在 $H_\eta$ 中。由 $o(B)\ge\gamma$ 及所有代表函数在 X 内，此交为初段。按 25 第二节的对角递归，$D_\eta\notin H_\eta$，故 $\rho(D_\eta)\notin H_\eta$。于是 $\eta<\sigma_\eta\le\rho(D_\eta)<K$。取 $\eta=\max(d,\rho(B))$ 可得 B 和 $o(B)$ 均在 $H_\eta$，后者以下所有序数亦在其中，故 $o(B)<K$。
3. 由函数商按种子求值，给定 $\beta<\sigma_\eta$，可从 $D_\eta,\beta$ 唯一读出 $D_\beta=f_*D_\eta$，其中 $[f]_{D_\eta}=\beta$。若 $\lambda=\sup_n s_n<K$，则 $D_\lambda$ 能读出所有 $D_{s_n}$。由[144](144-a-short-outer-map-repairs-an-arbitrary-family.zh-CN.md) 单图尾项能使一张 $V_L$ 自图固定 d 和 $D_\lambda$，临界点低于 d，与[原稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 冲突。因此 $\lambda=K$，两种函数商上确界也均为 K。
4. 证明 $\sigma_{s_n}=s_{n+1}$ 时用归纳。对 $\eta=s_n$，表 $A\mapsto p(A)\cap\eta$ 属于 $H_\eta$。首步是恒等表，后续由前一张超滤的秩是 $\eta$，借 151 使它进入 $H_\eta$，再用上一步的推前公式复原。故 $D_\eta$ 的每个前驱都由该表及一个 $p(w)(\eta)$ 给出，w 为地方表。比较关系传递，前驱的秩取遍 $\rho(D_\eta)$ 以下的序数，给出所需等号。
5. 正则性用 25 第四节的商序作用。若 $\nu=\operatorname{cf}\sigma_\eta<\sigma_\eta$，取非平凡低图 t，要求 $F_t\in D_\eta$，商作用 $[f]\mapsto[t^+(f)]$ 良定保序，把 $\sigma_\eta$ 映入自身且在 $\nu$ 连续。144 的尾项同时固定 $d,\eta,\sigma_\eta$，故其低限制给出非空性。取最小临界点 t。$p(t)$ 固定 $\eta$ 和 d，在 $\sigma_\eta$ 以下等于商作用，故在 $\sigma_\eta$ 连续并固定它。它遂固定 $D_\eta$ 及候选族的最小临界点，与延长 t 冲突。
6. $W_0$ 中有全部所用超滤，商序型可从 X 编号。若有 X 的子集共尾到 K 的函数，固定其低参数，最小化能定义某个合格函数的公式及序数资料，则某个合格函数在 $V_L$ 中只由 d 和低参数定义。它与全部输入都在 $H_d$，值域有界，矛盾。于是 $W_0$ 内的满射界等于 K 且正则。外部 $\operatorname{cf}\Theta(\mathcal P(d))\ge d$ 按 25 第五节用 150 第三节的低秩命中集代替长外图的小收集，故外部严格不等式成立。

上述六处没有另用所有 d 完备超滤的一张共同良序。独立复核优先检查 150 的子模型闭包、151 的整层判别、此处第四步的跨种子读取及第五步的连续性。尚未以形式系统校验。
