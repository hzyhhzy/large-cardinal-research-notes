# 不连续点排斥与交错的值域

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [61](61-orbit-order.md)、[63](63-finite-range-division.md)。给定 $i<j<s<r$，本稿解决 63 最后的交错排列。任取 $\Omega=\Theta,X,\lambda,V_\lambda$，有

$$
 \boxed{\qquad
 E_i^s[\Omega]\cap E_j^r[\Omega]
       =\big(J_s^{\circ(r-s)}\circ E_i^s\circ E_j^s\big)[\Omega].
 \qquad}                                                        \tag{1}
$$

特别 $E_0^2=J_1\cdot J$ 和 $E_1^3=J_2\cdot J_1$ 的最小公右倍元是普通立方 $J^{\circ3}$。

## 1　较早的根漏掉较晚根的不连续点

在首次极限的 $P=L(X_*)$ 中算共尾度。给定极限序数 $\beta<\Theta$，记

$$
         \rho=\operatorname{cf}^{P}\beta,\qquad
                     \gamma=\sup v_j[\beta].
$$

若 $k(\rho)>\rho$，则

$$
                    \gamma\notin v_i[\Theta]\qquad(i\le j).
                                                                    \tag{2}
$$

实际上每个 $v_i$ 都移动 $\rho$，否则 $\rho\in v_i[\Theta]$，而在这个值域上 $v_i=k$。因此对共尾度为 $\rho$ 的任何极限序数 $\delta<\Theta$，有

$$
                     \sup v_i[\delta]<v_i(\delta).
$$

用 $v_i|\rho\in P$、$v_i(\rho)$ 在 $P$ 中正则，再对 $\delta$ 的一条 $P$ 内的严格递增共尾列施 $v_i$ 即可。此类有界图都在 $P$，见 [57 §3](57-one-coordinate-test.md)。这里用到 $v_i$ 对 $P$ 的初等作用，或只对能计算这些共尾度的 $H_*$ 用其真提升。

于是 $\gamma<v_j(\beta)$，即得 $i=j$ 的情形。现取 $i<j$。先说明对足够大的 $\zeta<\Theta$，可以有

$$
                      v_i|v_j(\zeta)=v_j(t)
$$

其中 $t:\zeta\to\Theta$ 严格递增。事实上取任意大的 $\alpha\in I_0[\Theta]$，在 $I_0$ 值域内取 $X_*$ 到 $\alpha$ 的满射 $\varphi$。则 $k(\varphi)$ 仍在 $I_0$ 值域内，且 $v_i(\varphi)=k(\varphi)$。由

$$
               v_i(\varphi(a))=k(\varphi)(x_i^+(a))
$$

可用 $\varphi,k(\varphi),x_i$ 定义 $v_i|\alpha$。这些参数全在 $v_j$ 值域中，最后一个用 $i<j$。取 $v_j(\zeta)=\alpha$ 得所需表示。取 $\zeta>\beta$。

假设 $\gamma\in v_i[\Theta]$。则沿着 $v_j$ 反射，对于每个 $\tau<\beta$，

$$
                  \exists d<\zeta\quad \tau<t(d)<\beta .
$$

因为在像中的区间 $(v_j(\tau),v_j(\beta))$ 内，$v_j(t)$ 已有值 $\gamma$。令

$$
            \nu=\operatorname{otp}(\operatorname{ran}t\cap\beta),
               \qquad \delta=\sup v_j[\nu].
$$

那么 $t[\nu]$ 共尾于 $\beta$，$\nu$ 是极限，且

$$
 \operatorname{cf}^{P}\delta
        =\operatorname{cf}^{P}\nu=\rho,\qquad
 \gamma=\sup_{d<\nu}v_j(t(d))
        =\sup_{d<\nu}v_i(v_j(d))
        =\sup v_i[\delta].
$$

第一式再次用图 $v_j|\nu\in P$。但 $v_i$ 在 $\delta$ 不连续，所以最后的上确界不在它的值域内，矛盾。

## 2　最小不动上界

对 $u<\Theta$ 及 $s<\omega$，置

$$
                   c_s(u)=\sup_{n<\omega}J_s^{\circ n}(u).
$$

这是 $u$ 以上（含 $u$）最小的 $J_s$ 不动点，即 $I_s[\Theta]$ 中最小的不小于 $u$ 的点。用可数连续性及 [迭代 14 §3](../iterations/14-shifted-nonreflection.md)。

**推论。** 若 $J_s(u)>u$ 且 $u\in v_j[\Theta]$，其中 $j<s$，则

$$
                    c_s(u)\notin\bigcup_{i\le j}v_i[\Theta].
                                                                    \tag{3}
$$

写 $u=v_j(w)$。由于 $J_s$ 与 $v_j$ 交换，$J_s(w)>w$，且

$$
              c_s(u)=\sup v_j[\beta],\qquad \beta=c_s(w).
$$

这里 $\rho=\operatorname{cf}^{P}\beta$ 严格大于 $\omega$。否则把 $I_s$ 下原像中的可数共尾列搬上来，就有共尾多的不动点，违反 $\beta$ 的最小性。另一方面，$\beta$ 在 $M$ 有可数共尾度，故 $\rho$ 也是。它在 $P,G$ 均正则，由 [20 式 (1)](20-regularity-recovery.md) 得 $k(\rho)>\rho$，故 (2) 适用。

## 3　交错的两个检验

先取 $\Omega=\Theta$。对 $\eta$ 置 $u=I_r(\eta)$。若 $\eta\in E_i^s[\Theta]$，则

$$
                         c_s(u)\in v_i[\Theta].                   \tag{4}
$$

确实 $I_s=I_r\circ J_s^{\circ(r-s)}$，故若写

$$
          \tau=\min\{\alpha:\eta\le J_s^{\circ(r-s)}(\alpha)\},
$$

则 $c_s(u)=I_s(\tau)$。而 $J_s=E_i^s\cdot E_i^s$，所以任意充分大的 $\delta<\Theta$，有

$$
                   J_s|E_i^s(\delta)=E_i^s(E_i^s|\delta).
$$

这里的像是在原始 $H$ 上取，限制图在 $H$ 内。也可直接从真提升的混合有界限制得到。选 $\delta$ 足够大，以包含求 $\tau$ 所涉及的有限次迭代值。这样 $\tau$ 由 $E_i^s$ 值域内的参数唯一定义，故也在 $E_i^s$ 值域内。由 63 式 (4) 即得 (4)。

若还要求 $\eta\in E_j^r[\Theta]$，由 63 式 (4)，有 $u\in v_j[\Theta]$。由 (3) 与 (4)，必有 $J_s(u)=u$。写 $u=I_s(\tau)$，那么

$$
                  \eta=J_s^{\circ(r-s)}(\tau),\qquad
                     \tau\in E_i^s[\Theta]\cap E_j^s[\Theta].
$$

后一式用 (4) 及 $u\in v_j[\Theta]$。反过来，若 $\tau$ 满足后一式，则 $u=I_s(\tau)\in v_j[\Theta]$ 确保 $\eta\in E_j^r[\Theta]$，而 $J_s$ 把 $E_i^s$ 的值域映入自身，因 $J_s\circ E_i^s=E_i^s\circ E_i^s$。所以 $\eta$ 也通过第一个检验。用同高度的交公式 63 式 (2) 就得到 (1)。

这一论证也适用于 $i=j$，此时只保留一个 $E_i^s$ 因子，重新给出 63 式 (5)。

## 4　传到底集

限制序数结论给 $\lambda$ 的结论。设 (1) 的等号右边所用的复合为 $L$。由 63 式 (1)，$L$ 有两项为左因子，故在全部域上的包含方向之一都成立。

对另一方向，先看 $a\in V_\lambda$。取充分大的 $n$，使 $\operatorname{rank}a<\kappa_n$，且 $L$ 左整除 $J^{\circ n}$。后一点由 [主 32 §1 式 (2)](../main/32-linear-support.md) 给出。在 $V_\lambda$ 取双射 $e:\kappa_0\to V_{\kappa_0}$。则 $e_n=J^{\circ n}(e)$ 在 $L$ 值域内。若 $a$ 在两个给定项的值域内，$e_n^{-1}(a)$ 也在这两值域中，故在 $L$ 值域中。于是 $a\in L[V_\lambda]$。

最后设 $a\in X$ 通过两项检验。每个充分晚的 $a\cap V_{\kappa_n}$ 都通过两项检验，因为 $\kappa_n$ 也在 $L$ 的值域内。由上段，这些截段均在 $L$ 值域中。令 $b=\{x\in V_\lambda:L(x)\in a\}\in X$，则 $b$ 在 $L^{-1}(\kappa_n)$ 处的截段恰是相应的原像，故 $L(b)=a$。这就证明了所有情形。

合并 63，现已得到任意两项 $E_i^s,E_j^r$ 的值域交的精确公式。任意有限项的情形尚未由此解决。
