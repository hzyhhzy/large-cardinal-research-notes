# 131　不用依赖选择，有限次左应用能让整个图族同时固定序数

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

[113](113-one-family-fixes-all-measures-but-no-long-list.md) 用了一张图的应用平方尾列。这里改成每一步都可换一张图，并证明**一张有限复合对整族有效**。这也给出对 [10](10-outer-measure.md) 的加强读法，后续可以在高处固定同一批参数的前提下再任意选择低图。

## 一　没有全程移动同一序数的无末端树

固定极限序数 $\Gamma$。称 $f$ 为这里的字母，若它是 $V_{\Gamma+\omega}$ 上的初等自图，固定 $\Gamma$，并延长为某张

$$
       h:V_{\Gamma+\omega\cdot2}\prec V_{\Gamma+\omega\cdot2}.
$$

只要求各自存在延长。下面论证在 ZF 中进行。给非空有限字
$s=(f_0,\ldots,f_n)$，写

$$
           L(s)=(f_0\circ\cdots\circ f_{n-1})
                                     (f_n\restriction V_\Gamma).
                                                                  \tag{1}
$$

前缀为空时按恒等图读。注意 $f_n\restriction V_\Gamma$ 是 $V_{\Gamma+\omega}$ 中的一张集合图，故 (1) 确实给出 $V_\Gamma$ 上的初等自图。写字顺序与普通函数复合式一致。

**引理。** 不存在 $\beta<\Gamma$ 和非空初段封闭的字树 $T$，使每个节点都有直接后继，且

$$
                         L(s)(\beta)>\beta
                    \qquad(s\in T,\ s\ne\varnothing).                 \tag{2}
$$

设有，取在全部此类见证中最小的 $\beta$，以及见证树 $T$。对任意在 $V_{\Gamma+\omega}$ 的初等自图上、所有字母固定 $\Gamma$ 的树 $A$，定义 $m(A)$ 为首个 $\gamma<\Gamma$，使 $A$ 有一棵非空初段封闭的无末端子树，在每个非空节点均满足以 $\gamma$ 为 (2) 输入的检验。没有这样的子树时取 $m(A)=\Gamma$。**在这个函数的定义中不检查字母有更高的延长**。其值和定义所用的检验均在 $V_{\Gamma+\omega\cdot2}$ 中正确，因为自图、有限字、字树和全部子树只需 $\Gamma+\omega$ 以上有限的秩余量。

取 $T$ 第一层的任一个 $f$，再取它的一张高延长 $h$。令

$$
                    A=\{s:(f)^\frown s\in T\}.
$$

这是一棵非空无末端树，字母都有高延长。由最小性 $m(A)\ge\beta$。另一方面，$h[A]$ 是 $h(A)$ 的一棵非空初段封闭的无末端子树。在每个非空 $s\in A$ 处，

$$
       L(h(s))=h(L(s))=f(L(s))=L((f)^\frown s).
$$

前一等号是对 (1) 的初等性，中间等号使用 $L(s)\in V_{\Gamma+\omega}$。故 $h[A]$ 见证 $m(h(A))\le\beta$。现在

$$
                  \beta\ge m(h(A))=h(m(A))\ge h(\beta)>\beta,
$$

最后一个不等式正是第一层的 (2)。矛盾。没有从无末端树选择一条无穷路径，也无需把 $h[A]$ 当作整个 $h(A)$。

## 二　先选一次前缀，以后可以放入任意一张图

给封闭高度 $L$，设 $\mathscr F$ 为 $V_L$ 上初等自图的一族，能由某个 $V_\nu$ 的子集编号，$\nu<L$。不要求在 $V_L$ 中存得下这些整图。给定任意有限列序数 $\vec\beta\in L^{<\omega}$，则存在 $\mathscr F$ 的一个有限普通复合 $w$，允许恒等图，使

$$
                    (w\cdot t)(\beta)=\beta
                 \quad\text{对全部 }t\in\mathscr F,\quad
                                      \beta\in\operatorname{ran}\vec\beta.
                                                                    \tag{3}
$$

此处 $w\cdot t$ 是通常的应用，按全部有界限制的像取并。

首先在 $\vec\beta$ 之上取一个所有图共同固定的极限 $\Gamma<L$。从较高起点递归，每次取严格超过当前点及其全部像的最小序数。由 $L$ 的封闭性，每步在 $L$ 以下。可数上确界也小于 $L$，且由每张图在可数共尾列上的连续性固定。因而所有图在 $V_{\Gamma+\omega}$ 上的限制都是第一节的字母。

只取一个 $\beta$。若没有所需前缀，就从空字起取全部每一非空初段都使 (2) 成立的有限字。按假设，任一已得的有限字都能再写一个字母。确实，只要取已有有限字的任一组原图作为代表，普通复合后仍有使 (3) 失败的最后一张图。其在 $V_\Gamma$ 上的应用恰由 (1) 计算，因为 $\Gamma$ 被逐张固定。这样得到一棵第一节禁止的字树。

对下一个序数，在 $\{w\cdot t:t\in\mathscr F\}$ 上重做。该族已逐张固定先前序数，在其中取有限复合、再作左应用都保留这些不动点。若新前缀为 $v$，则

$$
                v\cdot(w\cdot t)=(v\circ w)\cdot t,\qquad
                (w\cdot t)\circ w=w\circ t.
$$

因 $v$ 是若干 $w\cdot t_i$ 的普通复合，$v\circ w$ 仍是原图的有限普通复合。归纳即得 (3)。

同理，对任意已给的无限列 $f_n$ 的字母、任何固定 $\beta<\Gamma$，式 (1) 沿该列的初段最终固定 $\beta$。否则在无穷多个使 (2) 成立的末位置分块，把每一块作普通复合。当一块为 $u\circ t$，其中 $t$ 是最后一个字母，先前各块的复合为 $r$，则原作用是 $r\cdot(u\cdot t)$，分块后的作用是

$$
          r\cdot(u\circ t)=\bigl(r\cdot(u\cdot t)\bigr)\circ(r\cdot u)
                          \quad\text{在 }V_\Gamma\text{ 上}.
$$

等式各处只计算 $V_\Gamma$ 上的有界图像，外层普通复合按 (1) 求值。右式在序数上不小于原作用，所以分块后的每一步均移动 $\beta$，违反第一节。各块有高延长只需逐块有限见证。

## 三　在 10 中，固定参数后仍有完整的低图作用

使用 $10(d)$ 的 $p,D,L$。给 $x\subseteq V_d,\ \xi<d$。在 [69](69-condensation-with-a-single-action.md) 的 $I_D$ 内取

$$
          I=\{t\in I_D:t^+(x)=x,\quad
                        t\restriction V_{\xi+1}=\mathrm{id}\}.
$$

这里对保持 $x$ 可加上在带该谓词的结构上初等的要求。它对普通复合及应用均封闭。事实上两张图共同固定的序数仍被应用固定，故其固定点集仍在 $D$。对于谓词，可在每个有界截段按保持该谓词的公式验证，再取并。$p(t)$ 为 $V_L$ 上固定 $d$ 的初等自图。全部 $p(t)$ 由 $I\subseteq V_{d+1}$ 编号。

给定 $\vec\beta\in L^{<\omega}$，用 (3) 得一张 $w\in I$，它为 $I$ 中若干成员的有限复合，满足

$$
           \forall t\in I\qquad p(w\cdot t)\text{ 逐个固定 }\vec\beta.
                                                                    \tag{4}
$$

因为 $p$ 保持普通复合及应用。还可把 $\rho_d(D)$ 放入该列。由旧稿 [63 第三节](../../2026-12-25/main/63-countable-test.zh-CN.md)，这样有

$$
                p(w\cdot t)(D)=D\qquad(t\in I).
                                                                    \tag{5}
$$

若先给 $W_0=L(V_{d+1},\mathscr U_d,R_d)$ 的任一有限批参数，则可把它们的定义所需的 $V_{d+1}$ 输入编码进 $x$，所需的有限序数放入 $\vec\beta$，令 (4) 的所有图同时固定这一批参数。这里用 [114](114-regularity-with-additional-fixed-sequences.md) 的固定参数论证，$W_0$ 在 $V_L$ 中计算。

对所有 $s,t\in I$，变换 $t\longmapsto w\cdot t$ 是单射，保持复合和应用。单射性由 $(w\cdot t)\circ w=w\circ t$ 及 $w$ 单射得到。另外，(4) 对所有把 $w$ 替换成 $w\circ v$ 的版本仍成立，只要 $v\in I$。因为 $(w\circ v)\cdot t=w\cdot(v\cdot t)$。

任取已经在 $I$ 内的一族 $K$，满足 07 两式、共同临界点 $c$ 且首跳集 $S\in D$，则

$$
                              \{w\cdot t:t\in K\}                       \tag{6}
$$

又是一族这样的图，共同临界点 $w(c)$，首跳集为 $w[S]$，包含 $F_w\cap S$，故仍在 $D$。第二式由应用保持。第一式在任意 $s<t$ 的有界图上说到 $s\restriction V_{t(c)+1}$ 和 $t\restriction V_{c+1}$，施用 $w$ 后便对所有 $Y\subseteq V_{w(c)}$ 成立。$K$ 可在 $w$ 确定后再选。特别可使 (6) 还固定形如 $w^+(y)$ 的任意附加低谓词，只要对 $K$ 事先要求保持 $y$。

这里并未声称 (4) 对所有序数同时成立，也没有要求所有原图已经固定 $D$。结论是选定有限参数后，一整份与原复合、应用结构同构的低图族嵌入了高处同时保持参数的部分。
