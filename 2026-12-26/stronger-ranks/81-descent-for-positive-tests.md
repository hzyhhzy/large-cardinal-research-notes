# 81　固定早期全部成员时，正集检验使第二跳上界下降

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[80](80-the-second-jump-must-drop.md) 得到的替代图可以看成同一早期族的另一个延伸。把“另一次返回”换成任意预定集合，得到以下下降法则。这里恢复使用 07 第二式，以保证早期族本身完整保留。

## 一　论域和操作

给定封闭高度 $d$，一族 $H$ 在 $V_d$ 上满足 07 两式，临界点为 $\lambda$，跳点集 $T$ 无界。写 $U$ 为共同导出测度。在更高的封闭高度 $\Omega>d$ 上，若 $K$ 满足两式且有 $j<k$，共同临界点仍为 $\lambda$，

$$
          j(\lambda)=d,\qquad \{i\restriction V_d:i<j\}=H,
$$

称这一选择为 $H$ 的一次延伸。无需预先选择这样的各张图。令

$$
             D_j=j(U),\qquad L_j=j(d),\qquad
             m_H(Y)=\min\{L_j:Y\in D_j\text{ 且 }j\text{ 来自一次延伸}\},
$$

其中 $Y\subseteq d$。没有见证时用符号 $\infty$ 表示。这里按存在某次延伸的性质取最小序数，不需所有 $\Omega$ 组成集合。

对 $Y\subseteq d$ 定义

$$
    \Phi_H(Y)=\{i(\lambda):i\in H,\ Y\cap i(\lambda)\in i(U)\}.
$$

即在每个真实跳点，只要求该处某一成员的测度认可相应截段。若 $b\in T$ 有好几张成员，未选取其中一张。

## 二　严格下降

有

$$
          m_H(\Phi_H(Y))<\infty
           \quad\Longrightarrow\quad
          m_H(Y)<m_H(\Phi_H(Y)).
                                                               \tag{1}
$$

事实上任取使 $\Phi_H(Y)\in D_j$ 的延伸，按 79、80 写

$$
                   c=k(\lambda),\quad e=j\cdot k,\quad G=e(H).
$$

则 $d\in e(\Phi_H(Y))$。$e$ 固定 $U$，且 $e(Y)\cap d=Y$。于是有

$$
                 u\in G,\qquad u(\lambda)=d,\qquad Y\in u(U).
$$

[79 第二节](79-no-return-of-an-entire-member.md) 表明 $G$ 在 $d$ 以下的截断族恰为 $H$。$G$ 在 $c$ 中跳点无界，故可以取 $u$ 之后的一员，得到 $H$ 在高度 $c$ 的另一次延伸。[80 第一节](80-the-second-jump-must-drop.md) 给出

$$
                               u(d)<j(d),
$$

证明 (1)。

更精确地，定义 $w_j=\min(e(T)\setminus(d+1))$。只要 $\Phi_H(Y)\in D_j$，就有 $m_H(Y)<w_j<L_j$。这同一界对所有这样的 $Y$ 成立，无需先挑每个 $Y$ 的见证。

## 三　同一成员同时认可整张表

给一列 $\vec Y=(Y_\xi:\xi<d)$，记

$$
                     Y^*=\{\beta<d:\forall\xi<\beta\ \beta\in Y_\xi\}.
$$

由正规性，

$$
         \Phi_H(Y^*)=
           \{b\in T:\exists i\in H\ (i(\lambda)=b\ \land\
                    \forall\xi<b\ Y_\xi\cap b\in i(U))\}.
$$

因而若右边属于某次延伸的 $D_j$，则有第二跳小于 $w_j$ 的另一延伸 $u$，使每个 $Y_\xi\in D_u$。这是对整张表的一次降低。上式右边只包含在 $\Delta_{\xi<d}\Phi_H(Y_\xi)$ 中。先逐项选择测度认可、再把 $i$ 合并为同一张的做法不在证明内。

## 四　正集族的障碍

记 $\mathscr I$ 为各次延伸的 $D_j$ 都不含的集合所成的理想。若有一批集合 $\mathcal B\subseteq\mathcal P(d)$ 满足

$$
       \forall Y\in\mathcal B\ \exists Z\in\mathcal B
                       \quad Y\setminus\Phi_H(Z)\in\mathscr I ,
$$

则 $\mathcal B\subseteq\mathscr I$。否则取 $\mathcal B$ 中有见证且 $m_H$ 最小的一项 $Y$。达到此最小值的测度必含 $\Phi_H(Z)$，由 (1) 得更小的 $m_H(Z)$，矛盾。

特别地，若 $m_H(T)<\infty$，则每次达到该最小值的见证必有

$$
                            T\setminus\Phi_H(T)\in D_j .
$$

这是在固定整个早期族 $H$ 后作出的限制，不要求 $H$ 原先没有更早的返回。另一方面若有有限次的 $\Phi_H^n(T)$ 被认可，则相应的 $m_H(\Phi_H^k(T))$ 对 $0\le k\le n$ 严格递增。因而不能以一张对所有层都取到最小第二跳的图作见证。

这里只说明正集族若沿 $\Phi_H$ 在该理想模下可以总向前一步，就没有延伸测度能认可其中任何一项。没有证明某个单独的 $D_j$ 必须避开所有 $\Phi_H(Y)$。
