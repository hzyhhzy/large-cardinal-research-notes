# I1 上三张低图的有界种子交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

这是 [98](98-bounded-crossing.md) 的一般形式。仅用 I1，不要求存在 I0 的真提升，也不需要先作极限迭代。取 $Y=V_\mu$，$X=V_{\mu+1}$，低图的作用均指在 $X$ 上的自然延拓，$B(p)=[p^+[X]]_Y$。假设同 [57](57-i1-bounded-ultrapower.md)，可在外部 ZFC 下计算，或在相应秩段有选择和 $\mu$ 选择的共同模型中计算。所有低图的临界列都共尾于 $\mu$。不同的低图不要求具有同一条临界列。

**定理。** 设 $u,v,w$ 为 I1 低图，写 $a=w\cdot u$。若

$$
                 w\in B(u),\qquad v\in B(w),\qquad
                      a=v\ \text{或}\ a\in B(v),                 \tag{1}
$$

则

$$
    B(u)\cap B(v)\subseteq B(w),\qquad
    B(u)\cap B(v)=
       \begin{cases}
          B(v\circ w)& a=v,\\
          B(a\circ v\circ w)& a\in B(v).
       \end{cases}                                               \tag{2}
$$

若 $a=v$，(1) 的第二项自动成立，且 $v\circ w=w\circ u$。特别对任意 $w\in B(u)$，

$$
          B(u)\cap B(w\cdot u)=B(u)\cap B(w)=B(w\circ u).         \tag{3}
$$

(2) 的复合中的图不必都是给定低图的普通左因子。这里只断言有界种子底集的交。

## 1. 截断与共尾度

记 $\delta_n(p)=p^{\circ n}(\operatorname{crit}p)$。对不可达 $\delta<\mu$，令

$$
       H(p,\delta)=\{p^+(F)(c):F:Y\to X\text{ 有平坦码},\
                                                 c\in V_\delta\}.
$$

有 $H(p,\delta)\prec X$，含 $V_\delta$ 各个成员。对有限多个参数，先把有界输入配成一个，在源中对有解输入用 $\mu$ 选择取见证，再由 $X$ 内平坦码求值即得。尤其 $H(p,\delta)$ 对以已有参数作的一阶单值定义和存在时的唯一反读封闭。对每个有界序数 $\beta<\mu$，$H(p,\delta)\cap\beta$ 可在 $X$ 内由 $p,\delta,\beta$ 单值定义。这里 $p$ 本身无需在 $H(p,\delta)$ 里。

给 $l\ge1$，取 $\delta=\delta_l(p)$，$T=H(p,\delta)$。若 $\gamma\in T\cap\mu$，$\operatorname{cf}\gamma=\rho>\delta$，则

$$
                              \sup(T\cap\gamma)<\gamma .          \tag{4}
$$

取 $t\ge l$ 使 $\delta_t(p)<\rho\le\delta_{t+1}(p)$。$T\cap\rho$ 各点均能把表示函数限制成从 $V_{\delta_{l-1}(p)}$ 到 $\delta_t(p)$ 的函数，坏输入改为零。故

$$
       |T\cap\rho|\le\delta_t(p)^{\delta_{l-1}(p)}\cdot\delta
                         =\delta_t(p)<\rho .
$$

这里 $\delta_t(p)$ 不可达，且所有计算只涉及 $Y$ 内的有界层。$\rho$ 的正则性给出有界性。在 $T$ 中取 $\rho$ 到 $\gamma$ 的严格递增共尾映射，即得 (4)。

## 2. 对低序数作一次比较

固定截断 $D=H(u,\alpha)$，$E=H(v,\beta)$，使 $w\in D$，$\beta=\delta_m(v)$（$m\ge1$）。若 $a\ne v$，还要求 $a\in E$。可任意加大这两个截断。选择 $l\ge1$ 足够大，使

$$
          \delta=\delta_l(a)=w(\delta_l(u))\ge\beta,\qquad
                      v\in H(w,\delta)=H .
$$

第二项由 $v\in B(w)$。因 $\delta_l(u)$ 在 $u$ 的普通值域，故 $\delta\in D$。另置 $T=H(a,\delta)$。本节证明统一的比较式

$$
                      D\cap E\cap\mu\subseteq H.                 \tag{5}
$$

取 $\xi\in D\cap E\cap\mu$，令 $\gamma$ 为 $H\cap\mu$ 中不小于 $\xi$ 的最小点。$w[\mu]$ 共尾，故它存在。它由 $\xi,w,\delta$ 在 $X$ 中单值定义，故 $\gamma\in D$。在 $D$ 内选函数码 $F$ 使

$$
                           \gamma=w^+(F)(d),\qquad d\in V_\delta .
$$

实际选取的 $d$ 也可在 $D$ 内。由 $F\in D$，写 $F=u^+(G)(c)$，$c\in V_\alpha$。这里还需 $w(c)\in V_\delta$，故选择 $l$ 时一并要求 $\delta_l(u)\ge\alpha$。于是

$$
                 w^+(F)=a^+(w^+(G))(w(c))\in T.
$$

由 $d\in V_\delta$ 得 $\gamma\in T$。

若 $\xi<\gamma$，则 $\gamma$ 是极限且 $\operatorname{cf}\gamma>\delta$。否则取 $H$ 内的一条共尾列，全部下标都在 $H$，违反最小性。这里 $\delta\in H$，因为 $\delta=w(\delta_l(u))$。在 $H$ 内可计算任意给定 $\delta_n(v)$，因其有参数 $v$，特别 $\beta\in H$。于是 $\sup(E\cap\gamma)\in H$。这个上确界不小于 $\xi$，故等于 $\gamma$。由 (4) 得 $\gamma\notin E$。

若 $a=v$，则 $E\subseteq T$，与 (4) 作用于 $T$ 矛盾。若 $a\ne v$，则 $a\in E$，故 $\delta$ 以及任意给定的 $\delta_N(a)$ 都在 $E$ 内。取 $N$ 使 $\delta_N(a)>\gamma$。于是 $T\cap\delta_N(a)\in E$。对每个 $\zeta\in E\cap\gamma$，取这个集合中不小于 $\zeta$ 的最小点。因 $\gamma\in T$，此点存在且至多为 $\gamma$。由初等性它属于 $E$，所以严格小于 $\gamma$。这些点在 $\gamma$ 内共尾，仍违反 (4) 作用于 $T$。由此 $\gamma=\xi$，得到 (5)。

## 3. 共同枚举的截断可以预先选定

令

$$
                 L=\begin{cases}
                         v\circ w & a=v,\\
                         a\circ v\circ w & a\ne v.
                     \end{cases}
$$

存在一对固定的 $\alpha,\beta$，使

$$
                         L^+[X]\subseteq D\cap E .                \tag{6}
$$

若 $a=v$，则 $L=w\circ u$。由 $w\in D$，$D$ 包含其对 $u^+[X]$ 各点的逐点作用，$E$ 含 $v^+[X]$，即得。

若 $a\ne v$，先选不可达 $\varepsilon$ 使 $v\in H(w,\varepsilon)$。对任意 $x\in X$，$v^+(w^+(x))\in H(w,\varepsilon)$，故可写成 $w^+(F)(c)$，$c\in V_\varepsilon$。于是

$$
              L^+(x)=w^+(u^+(F))(a(c)).
$$

只需预先加大 $\alpha$ 使 $\alpha\ge a(\varepsilon)$ 且 $w\in D$，便有 $L^+(x)\in D$。又 $a\in E$ 且 $v^+(w^+(x))\in E$，得 $L^+(x)\in E$，故 (6) 成立。

给 $y\in B(u)\cap B(v)$，把 $\alpha,\beta$ 再加大使 $y\in D\cap E$，同时满足 §2 各项。此后固定 $l,\delta,H$。取一列不可达 $\eta_n$ 严格递增共尾于 $\mu$，例如 $u$ 的临界列。对每个 $n$ 取双射 $p_n:\eta_n\to V_{\eta_n}$。则 $L(p_n)$ 及 $L(\eta_n)$ 由 (6) 都在 $D\cap E$。用 $L(p_{n+1})$ 将 $y\cap V_{L(\eta_n)}$ 编为一个低于 $\mu$ 的序数 $\xi_n$，它属于 $D\cap E$。按 (5)，$\xi_n\in H$。为从该码解回截段，需有 $L(p_{n+1})\in H$。这是成立的，因为 $v\in H$，而 $a=w\cdot u\in H$，且 $w^+[X]\subseteq H$。故

$$
                       y\cap V_{L(\eta_n)}\in H
                                   \quad(n<\omega).
$$

用可数选择写成 $w^+(F_n)(d_n)$，其中 $d_n\in V_\delta$。$\vec d\in Y$，用 $F(\vec t)=\bigcup_n F_n(t_n)$（坏输入补空集）统一求值，得 $y=w^+(F)(\vec d)\in B(w)$。这就给出 (2) 首式。

## 4. 求交公式

由 [57 式 (4)](57-i1-bounded-ultrapower.md)、[80 式 (3)](80-bounded-mutual-obstruction.md) 和 $w\in B(u)$，

$$
        B(u)\cap B(w)=B(w\circ u)=B(a)\cap B(w).
$$

所以所求交等于 $B(a)\cap B(v)\cap B(w)$。后两者之交为 $B(v\circ w)$，由 $v\in B(w)$。若 $a=v$，即得结论。若 $a\in B(v)$，则 $a$ 也在 $B(w)$，故 $a\in B(v\circ w)$。再用 80 式 (3)，得到 (2) 末式。

对 [98](98-bounded-crossing.md) 的情形，取 $u=e_i^s$、$w=i_s^{\circ(r-s)}$、$v=e_j^r$。$w\in\operatorname{ran}u^+$，$v=w\cdot e_j^s$，$a=e_i^r$。$i=j$ 则 $a=v$，$i<j$ 则 $a\in\operatorname{ran}v^+$。后者可把 $J_{r-1}\circ\cdots\circ J_{i+1}$ 中的 $J_j$ 移到最外，得到 $E_j^r$ 为第一个因子。故 (1) 成立，利用 $(w\cdot q)\circ w=w\circ q$ 即给出 98 式 (1)。这里无需先有 98 的证明。
