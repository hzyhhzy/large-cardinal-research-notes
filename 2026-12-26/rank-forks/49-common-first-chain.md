# 49　将同高度条件改成共用首项的长初等链

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

延续 [48](48-program-prefix-reflection.md)。本篇是独立的一次运行。改动同高度条件以后，最低成功临界点及低失败程序表都可能改变。不能将 48 §5 的结论用于本篇的同一个 $W$。

## 1　条件

在给定 $S,W$ 下，令 $D$ 为 $D(S,W,L)$ 成立的所有高度 $L$。令 $A_D(\lambda)$ 表示

$$
  \lambda\in D\quad\text{且对每个非零序数 }\alpha\text{，
  有严格递增列 }(L_i:i<\alpha)
$$

使 $L_0=\lambda$，每个 $L_i\in D$，并且 $i<j$ 蕴含 $V_{L_i}\prec V_{L_j}$。这里只比较纯集合论结构，$D$ 的谓词见证可逐个存在，不要求组成一张表。检验仍在 $V_\delta$ 内运行，故“每个序数”在这里包括任意 $\alpha<\delta$。

将 48 (2) 的同高度一行改为

$$
                           \exists \lambda\ A_D(\lambda).        \tag{1}
$$

较短初段仍然要求恰好伸到当前程序的高度。

真实测度仍满足 (1)。在 48 §1 的情形，取 $\lambda=p(c)$。对任意 $\alpha<\delta$，取 $M=p^n(c)>\lambda,\alpha$。$V_M$ 带有真扩张谓词 $P_M$，且 $(V_\lambda,P_\lambda)\prec(V_M,P_M)$。由 $M$ 正则以及低参数无共尾函数，所有 $\eta<M$ 使

$$
                        (V_\eta,P_M|V_\eta)\prec(V_M,P_M)
$$

的 $\eta$ 组成 club。故可以 $\lambda$ 为首项，在它以上接足 $\alpha$ 长度的列，所有项仍见证原 $D$ 条件，且具有所需初等关系。$\alpha=1$ 时无须接入。

短初段通过的证明也保持。若 $b<c$ 有 $D(S|b,W,c)$，将扩张谓词截去首项并沿 48 §1 的高图抬升。可固定 $c$ 本身为所需长链的第一项，随后用同样的 club 论证。故 $V_\delta$ 满足 (1)，由 $V_c\prec V_\delta$ 拉回。这里 $b<c$，因而参数都在 $V_c$ 中。

## 2　第一项的限制

如 48，有一个同高度的失败 $W$，使 $D=D(S,W,\cdot)$ 满足 (1)，而 $S_1$ 在 $W$ 处不能求值。令

$$
           D_1=\{L<\delta:D(S_1,W,L)\}\supseteq D.
$$

每个 $M\in D$ 都满足

$$
                   V_M\models\neg\exists \xi\ A_{D_1}(\xi).       \tag{2}
$$

否则把源表的有效性转移到 $(V_M,P')$ 后在 $c$ 处应用即可。在 $V_M$ 内 $D_1$ 当然指按公式重算的类，逐点就是 $D_1\cap M$。

若 $A_D(\lambda)$，则

$$
  \boxed{\nexists\,\xi\in D_1\cap\lambda\quad V_\xi\prec V_\lambda .} \tag{3}
$$

否则由 (2)，在 $V_\lambda$ 内可以用 $\xi,c,S_1,W$ 定义第一种无法以上述 $\xi$ 为首项在 $D_1$ 上实现的非零长度 $\alpha$。取一条从 $\lambda$ 出发的足够长的链，取其中一个后继高度 $M$，使在 $M$ 以下已经有不少于 $\alpha$ 项。可直接取长度 $\alpha+\omega$，在下标 $\alpha+1$ 处截断。由 $V_\lambda\prec V_M$，原来的 $\alpha$ 仍然无法实现。但在 $V_M$ 内把 $\xi$ 接在 $\lambda$ 前面，再取已有的链的初段，就实现了该长度。有限元组编码和初段列本身的秩都低于 $M$，因为其值已在更早的链点处有界。矛盾。

故每个这种 $\lambda$ 必有 $\operatorname{cf}\lambda=\omega$。否则在见证 $D(\lambda)$ 的带谓词结构中，可按 48 §5 取任意高的初等子段给出 (3) 禁止的 $\xi$。

## 3　第二项必须逃逸

给定这样的 $\lambda$ 和任意界 $\rho<\delta$，从 $\lambda$ 出发的链只要长度充分大，第二项就大于 $\rho$。

事实上，对每个 $M\in D\cap(\lambda,\rho]$ 且 $V_\lambda\prec V_M$，由 (2) 可以在 $V_M$ 中用首项 $\lambda$ 取得一个最小的失败长度 $\alpha_M<M$，这里的失败相对于 $D_1$。若 $M$ 是某条长链的第二项，取更晚点 $N$。$V_M\prec V_N$ 使 $\alpha_M$ 仍然失败，但当 $N$ 的下标大于 $\alpha_M$ 时，包含首项的早期列给出反证。因此 $\rho+\omega$ 以上的长度已经足以排除全部第二项 $\le\rho$。

这一计算并未说任意两个 $D$ 点都不可比较。它只排除了可作任意长链首项的 $\lambda$ 还有更早的 $D_1$ 点与之初等可比，并且迫使共同首项后的第二点不能统一有界。
