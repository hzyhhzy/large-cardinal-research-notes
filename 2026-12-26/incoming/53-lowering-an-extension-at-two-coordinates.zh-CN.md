# 53　同一延伸的第二跳和测度秩可同时降低，连同预给的正集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[固定方程分支 81](../stronger-ranks/81-descent-for-positive-tests.md) 借助更早的实际成员降低第二跳。本篇允许把整个上方延伸降到原族的一个固定高度，连同同一个正集一起降低两个序数。它也解释了若要继续作最小反证，为什么高度问题不可直接略去。

## 一　结论

在总高度 $\lambda$ 取共同临界点 $\beta$、首跳集 S 无界并满足两条方程的 K。给定 $j,k\in K$，

$$
           d=j(\beta)<c=k(\beta)<\Gamma\in S,\qquad e=j\cdot k,
           \qquad U=U_j,\quad D=j(U).
$$

要保留全部早期图时，假设 $S\cap d$ 无界于 d。令

$$
          H_\Gamma=\{i|V_\Gamma:i\in K,\ i(\beta)<d\}.
$$

则有 $V_\Gamma$ 上的初等自图 h、y，其临界点为 $\beta$，首跳分别为 d、c，满足

* $H_\Gamma\cup\{h,y\}$ 仍满足两条方程，且 $h|V_{\beta+1}=P_d$，$y|V_{\beta+1}=P_c$。
* 对任给 $B\subseteq V_d$，可预先要求 $(h\cdot y)(B)=e(B)$。特别地，若 $B\subseteq d$ 且 $B\in D$，则 $B\in h(U)$。
* 同一张 h 满足

$$
                \boxed{\quad h(d)<j(d),\qquad
                        \rho_d(h(U))<\rho_d(D).\quad}
\tag{1}
$$

因此若 $S\cap d\in j(U)$，取 $B=S\cap d$，新的延伸仍在 d 处命中同一批早期跳点。这里在 $H_\Gamma$ 上添加的是两张新的高图，不断言它们是原族的限制。若只要求两张新图互相满足首式、无须保留 $H_\Gamma$，则只需原来的首式。

## 二　所有允许的第二跳都有一个更小的统一上界

记 $\sigma_d=\rho_d(D)$。考虑 e 在 d 处的首个种子包

$$
          \mathcal H=\{e(f)(d): f\in V_\lambda,\ \operatorname{dom}f=d\}.
$$

由 [29 第四节](29-true-cofinal-forks.zh-CN.md) 和 [旧稿 25](../../2026-12-25/obstructions/25-canonical-regular-ladder.zh-CN.md)，$\mathcal H$ 对 $V_\lambda$ 中有限参数的唯一定义封闭，含 $V_{d+1}$ 且

$$
              \mathcal H\cap K_d=\sigma_d,\qquad
              \mathcal H\cap c=\{e(f)(d):f:d\to d\}.
$$

后一等式只需把函数取值不属于 d 之处改填零。

用 [固定方程分支 80 第一节](../stronger-ranks/80-the-second-jump-must-drop.md) 的截断等式

$$
                  (j\cdot j)(X)=e(X)\cap V_{j(d)}
                                  \qquad(X\subseteq V_d).
$$

故任意 $f:d\to d$ 均有

$$
                   e(f)(d)=(j\cdot j)(f)(d)<j(d).
$$

更准确地，$j(d)$ 封闭，且这些值由 $V_{d+1}$ 内的函数编号。因此

$$
                  \zeta_j=\sup(\mathcal H\cap c)<j(d).
\tag{2}
$$

这个界与 B 和 $\Gamma$ 无关。只要 $\Gamma\in S$ 且 $\Gamma>c$，以下证明总可把 (1) 第一项加强为 $h(d)\le\zeta_j$。

## 三　完整的早期族也在种子包里

有

$$
          H_\Gamma=\{i\in e(H_\Gamma):i(\beta)<d\}.
\tag{3}
$$

为证此式，按 [固定方程分支 09](../stronger-ranks/09-external-coding.md) 观察每张早期 i 都有一个低码。取早期首跳 $a=i(\beta)$ 后再一个早期首跳 b，码为 $(b,i|V_b)$，可在 $V_d$ 内编码。第二式保证相同低码的两张图相同。

在无界情形，$(j\cdot k)\cdot i=i$ 和 e 固定 $\Gamma$ 给出 $e(i|V_\Gamma)=i|V_\Gamma$。反过来，$e(H_\Gamma)$ 中首跳小于 d 的任何成员可在更大且小于 d 的原首跳 b 上截断。其带 b 的码在 $V_d$ 内，沿 e 拉回到原先某个成员的码。像中仍有唯一性，故该成员就是原图。由 (3) 得 $H_\Gamma\in\mathcal H$。

## 四　有界早期族的处理与最小值

若早期跳点集 T 在 d 有界，$e(T)=T$。此时可以保留每个不是末点的早期成员，第三节的低码只需另外指定 b 是原来的一个跳点。若有末点 a，则 $(d,i|V_d)$ 的关系码未必被 e 固定，本篇不据此保留末点的全部成员。在 (R) 的应用中早期跳点自动无界。没有早期图要求时本节不需 (3)。

现在除 (1) 外的所有条件都能用 $\mathcal H$ 中的参数表述。尤其 $P_d$ 的关系码属于 $V_{d+1}$，$P_c=e(P_d)$，$\beta,U,d,c,\Gamma$ 均在包内，$B,e(B)$ 也在其中。实际的 $j|V_\Gamma,k|V_\Gamma$ 满足这些要求。先在全部见证中取最小的 $\rho_d(h(U))$，再在达到这个秩的见证中取最小的 $h(d)$。这两个序数都在 $\mathcal H$。前者小于 $K_d$，故小于 $\sigma_d$。后者小于 c，因为 h 固定 c，故由 (2) 得到所需的界。若 $B\subseteq d$，$(h\cdot y)(B)=e(B)$ 在 d 处给出 $B\in h(U)\iff B\in D$，所用的 $U_y=U$ 由 $y|V_{\beta+1}=P_c$ 得出。
