# 最小层级的下界与等号处的共尾性

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [67](67-height-reductions.md) 的符号。对 $\eta<\lambda_n$，证明

$$
              a_b-p_b\le n\qquad (b\in F).                        \tag{1}
$$

若等号成立，则 $b\in B_0$、$\epsilon_b=0$。因为各数为整数，这就给出 67 式 (1) 必要的下界。

在等号处同时证明以下更强的性质。取 $h\le\min S_b$，取有限多个在优先次序中早于 $b$ 且在自然数顺序中大于 $b$ 的分隔点，组成 $T$（可空），令 $l=|T|$。则

$$
       \delta\in I_h[\Theta],\quad \delta<\lambda_{n+l}
               \quad\Longrightarrow\quad \delta<g_T(\eta).
                                                                    \tag{2}
$$

取 $T=\varnothing,\ h=0$，特别得到所有重编号像的上确界是 $\lambda_n$。因为若上确界更小，它就是 $c_0(\eta)\in I_0[\Theta]$，违 (2)。

按 $(|F|,n)$ 的字典序归纳。空支撑无事可证。由 67 式 (3)，只需对 $b\in B_0$ 证明 (1) 及其等号断言。这样所有非最大元的 (1) 自动严格成立。令 $j=\max F$，$D=\{i<j:e(i)=j\}$，$d=|D|$。

## 1　最后一块

对 $b=j$，有 $p_j=0,\ a_j=d$，由 [62](62-least-height.md) 得 (1)，且等号时 $j$ 是首个块最大元，故 $\epsilon_j=0$。此时 $T$ 只能为空。已知

$$
                  \eta\ge g_D(\kappa_j)=\rho_{S_j}.
$$

对 $h\le\min S_j$，把全部下标从 $h$ 开始连续后移，右边共尾达到 $\lambda_d$，由 [迭代 23](../iterations/23-iterated-root-support.md)。若 $\delta$ 如 (2)，它被每个这样的 $J_h$ 普通幂固定，故不能有 $\eta\le\delta$。得 (2)。

## 2　非单点末块

现设 $b<j,\ d>0$，由上节 $n\ge d$。用 67 §3 的操作一，$\eta=g_D(w)$。则 $w<\lambda_{n-d}$，且 $F'\subseteq F$，归纳适用。令 $d_\pm=|D_\pm|$。由 67 式 (5)，

$$
              a_b-p_b-d\le a'_b-p'_b\le n-d.
$$

得 (1)。若 $a_b-p_b=n$，则两端相等，67 式 (5) 两处均为集合相等。由归纳 $b\in B'_0,\epsilon'_b=0$，故由 67 §4 得 $\epsilon_b=0$。

现在证明 (2)。若 $T\ne\varnothing$，则所有 $t\in T$ 均小于 $D$ 的每个成员。否则最后一块就跨过了 $t$。这也说明若 $D_-\ne\varnothing$，则 $T=\varnothing$。由 67 §4，$T'=T\cup D_+$ 在新型中均为优先于 $b$ 且大于 $b$ 的分隔点。

若 $D_-=\varnothing$，则 $S'_b=S_b$，且

$$
                g_T(\eta)=g_{T'}(w),\qquad
                    n+l=(n-d)+|T'|.
$$

直接用新型的 (2) 即得。

若 $D_-\ne\varnothing$，取 $h'=1+\max D_-$。此时 $S'_b=S_b\setminus D_-$，而每个剩余的 $i<b$ 若 $e(i)\ge b$，其块的最大元严格小于 $j$，故 $i>\max D_-$，否则会与最后一块交叉。于是 $h'\le\min S'_b$。给定 $\delta$ 如 (2)，有唯一的

$$
                     \delta'=g_{D_-}^{-1}(\delta).
$$

因为 $h\le\min S_b\le\min D_-$，从 $I_h[\Theta]\subseteq v_i[\Theta]$ 对 $i\ge h$ 及有限值域交可知原像存在。$J_{h'}$ 固定 $\delta$ 且与 $g_{D_-}$ 交换，故 $\delta'\in I_{h'}[\Theta]$。又

$$
              \delta'<\lambda_{n-d_-}=\lambda_{n-d+|T'|}.
$$

归纳给 $\delta'<g_{T'}(w)$。左乘 $g_{D_-}$，即得 $\delta<\eta$，证毕。

## 3　优先次序中较晚的末单点

设 $D=\varnothing,\ b<_{\pi}j$，用 67 §3 的操作二 $w=c_j(\eta)$。它不大于 $\lambda_n$，且新支撑含 $b$，故不等于 $\lambda_n$，因后者的支撑空。新支撑较小，67 式 (5) 给

$$
                     a_b-p_b\le a'_b-p'_b\le n .
$$

若等号，仍由归纳及 67 §4 得 $\epsilon_b=0$，$S'_b=S_b$，且 $T$ 的分隔点在新型中仍然合格。

对给定的 $\delta$ 如 (2)，有 $z=g_T^{-1}(\delta)$，理由同上。因 $T\subseteq j$，$z$ 被 $J_j$ 固定。若 $g_T(\eta)\le\delta$，则 $\eta\le z$，从而 $w\le z$。这与新型的 (2) 矛盾。得证。

## 4　优先次序中较早的末单点

设 $D=\varnothing,\ j<_{\pi} b$。按 67 §5 令 $w=v_j(\eta)<\lambda_{n+1}$，支撑大小严格下降。此时

$$
                     a_b-p_b+1=a'_b-p'_b\le n+1.
$$

若等号，归纳给 $\epsilon'_b=0$。必有 $j$ 最先出现。否则 $c_j(\eta)<\lambda_n$，因为 66 式 (1) 给出非空支撑。这个上界属于 $I_j[\Theta]$，从而

$$
              w\le v_j(c_j(\eta))=k(c_j(\eta))
                            \le\sup k[\lambda_n]<\lambda_{n+1}.
$$

最后的不等号用 $P$ 中 $\lambda_{n+1}$ 正则及 $k|\lambda_n\in P$。上确界在 $I_0[\Theta]$ 中，因 $J_0$ 保持 $k|\Theta,\lambda_n$。这与新型的 (2) 取空集矛盾。故 $j$ 最先出现，结合 $\epsilon'_b=0$ 即有 $\epsilon_b=0$。

对 (2)，若 $j\in T$，在新型中用 $T\setminus\{j\}$ 及 $S'_b=S_b$ 即可。否则仍可用同一 $T$，令 $z=g_T^{-1}(\delta)$，它在 $I_j[\Theta]$ 内。假设 $g_T(\eta)\le\delta$，则

$$
           w\le v_j(z)=k(z),\qquad
                      g_T(w)\le g_T(k(z))=k_l(\delta),
$$

其中 $k_l$ 是 $k$ 的第 $l$ 次应用平方移位，用 [迭代 23 §1](../iterations/23-iterated-root-support.md) 的 $g_T\cdot k=k_l$。$k_l(\delta)$ 被 $J_h$ 固定，因为 $J_h$ 保持 $k|\Theta$ 及其各移位，并固定 $\delta$。又

$$
                      k_l(\delta)<k_l(\lambda_{n+l})
                                      =\lambda_{n+l+1}.
$$

与新型的 (2) 矛盾。至此归纳完成。
