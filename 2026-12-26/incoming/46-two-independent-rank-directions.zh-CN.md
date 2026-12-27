# 46　逐层分歧之外，同一低秩限制图还可有共尾高的上层像

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[44](44-normalized-kernel-at-all-steps.zh-CN.md) 控制 $K_g$ 内的一列秩，[45](45-first-ordinal-with-unbounded-images.zh-CN.md) 控制 $K_b$ 内的一个像。这里证明二者可以分开。即使先选定一整条低处秩列，仍可在更高的秩上界内分歧。记号取自这两篇。

## 一　右侧复合保留合格性

固定 [43 第一节](43-cofinal-normalized-forks.zh-CN.md) 的要求，包括给定地面谓词、共同支撑和 42 的真值表要求时，规定须把相关真值表也收入 $M_\ell$。令 $\mathcal N=\bigcup_g\mathcal N_g$。对任给 $\ell\in\mathcal N$ 和 $h\in H$，

$$
                             \ell\circ h\in\mathcal N.
\tag{1}
$$

对谓词捕获用 41 第一节，对真值用 42 第一节。共同支撑方面，若每个 $F_u\cap b$ 都属于 $(E_j)_\ell$，则由 36 的逆像公式 $(E_j)_{\ell\circ h}=(E_j)_\ell$。这给出 (1)。原有的其他截面要求可一并保留其真值标记。

## 二　将所有可能的有界性记录到一个类里

写

$$
                     x(\ell)=\ell(\lambda_b),\qquad
                     v(\ell)=\langle\ell(s_{j+1}^\beta):j<\omega\rangle .
$$

对 $\alpha<g=\ell(\beta)$ 令

$$
                a_\alpha(\ell)=(\alpha,g,v(\ell),\ell|V_\alpha).
$$

这个记录属于 $V_b$，因为 $\ell(\alpha)<b$，$v(\ell)\in K_g^\omega$，且 b 封闭。令 $t=\ell(h|V_T)$，那么

$$
                   t(a_\alpha(\ell))=a_\alpha(\ell\circ h).
\tag{2}
$$

在 $V_\alpha$ 上 t 逐点固定输入，且 $t\circ\ell=\ell\circ h$。对于秩列则用 t 固定所有自然数。

定义 $f:V_b\to\omega$。当 $\{x(u):u\in\mathcal N,\ a_\alpha(u)=a\}$ 在 $K_b$ 共尾时令 $f(a)=0$，其中 $\alpha$ 由记录首项读出。否则取使该集合严格低于 $s_j^b$ 的最小 j，令 $f(a)=j+1$。无效记录按空集处理。该函数的图为 $V_b$ 的一个子集。它的定义使用高处秩列，但取值只是自然数。

对任何把 f 收进 $M_\ell$ 的合格 $\ell$，每个 $\alpha<g$ 都有

$$
                          f(a_\alpha(\ell))=0 .                     \tag{3}
$$

否则 t 固定 f，故 (2) 使所有右侧复合都有同一个严格上界。但由 45，

$$
              \sup_{h\in H}x(\ell\circ h)
              =\sup_{h\in H}\ell(h(\lambda_b))=K_b ,
$$

矛盾。这里用的是序数上不减和 $\ell(K_b)=K_b$，无需假定它在 $K_b$ 连续。

## 三　还可同时取得逐层可分歧的稳定集

令 $T_g^*$ 为那些由满足 (3) 的合格图产生的 $v(\ell)$ 所成的集合。每个 $T_g^*$ 在 $V_b$ 中。把 f 与整张 $g\mapsto T_g^*$ 的表一起加入捕获要求。此时由 (3)，当次得到的 $v(\ell)$ 就在 $T_g^*$ 中，又 $T_g^*$ 在 $p_\ell$ 的首个种子包内。于是逐字应用 44 第二节的删除论证，D 几乎所有 g 都给出非空稳定集。

对任一保留下来的 v，可取一张满足 (3) 的图 $\ell$ 来实现。对每个 $\alpha<g$，保留同一个 g、**全部 v** 及 $\ell|V_\alpha$ 时，所有合格图中的 $x$ 仍在 $K_b$ 共尾。同时对每个 n，留住前 n 项时稳定集内第 n 项在 $K_g$ 共尾。

## 四　固定 b、d 的双向结论

沿 r 在 b 处取值，由 $r(\lambda_b)=\lambda_d$ 得到如下结论。给定任何 $Y\subseteq V_b$ 和上述有限组支撑要求，存在非空地面集 $\mathcal V\subseteq K_b^\omega$，其成员是 44 第三节所给高图 z 的秩列。每个 $v\in\mathcal V$ 满足两条。

* 对任一 n，$\mathcal V$ 内与 v 保持相同前 n 项的列，其第 n 项在 $K_b$ 共尾。所有相应的图在 $B_n^\beta$ 上有相同作用。
* 存在实现 v 的一张图 z，使对每个 $\alpha<b$，在所有同样合格且满足 $v(z')=v$、$z'|V_\alpha=z|V_\alpha$ 的图中，

$$
                        \sup_{z'} z'(\lambda_d)=K_d .
\tag{4}
$$

这里 z 与各 $z'$ 的临界点都是 $\beta$，首跳都是 b，均满足 $z'(P_d)(Y)=r(Y)$。保留整列还使它们在 $K_\beta$ 以下所有序数上相同。因 $\lambda_d<k(\rho_\beta(U))$，(4) 同时给出

$$
                  \sup_{z'}\rho_d(z'(k(U)))=K_d.
$$

每张图仍自带临界点 b、首跳共尾于 d、固定该图的全部 $z'(P_d)$ 值的高层图族，其固定点集属于所给全部 $r(E_j)$。得到 (4) 的图不必再次满足对更长限制的 (3)，但仍保留整列 v 和所有预定的共同支撑。

可以在 $\alpha$ 处附加一张固定的低处表及其像，只要该表的秩低于 b。不能据此把 $\alpha<b$ 同时换成 $\alpha=b$，因为 (2) 需要 t 逐点固定记录中的所有输入。
