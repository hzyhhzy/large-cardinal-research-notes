# 36　一次共同平移即可让整个共尾族通过任给有限多张超滤

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

**地面定理。** 只用首个幂集方程和首跳集无界，[固定方程分支 01](../stronger-ranks/01-common-support.md) 的共同支撑已经对原来的 U 成立。更强，U 几乎每个低临界点都能作答。自图可以达到任意预先选定的更高首跳高度，还可同时逐点保持若干比较秩层。本篇不使用第二条方程、平稳性或选择。

## 一　先证一条独立的引理

设 b 封闭，$T>b+\omega$，$\Gamma>T+\omega$，H 为 $V_\Gamma$ 上固定 b、T 的初等自图的任意含恒等且闭于普通复合的族。对 $D\in\mathcal W_b$ 与 $\ell\in H$，记

$$
       D_\ell=\{A\subseteq b:\ell(A)\in D\},\qquad
       F_h=\{\xi<b:h(\xi)=\xi\}.
$$

$\mathcal W_b$ 和 $\lhd$ 沿用 [旧稿 63 第二节](../../2026-12-25/main/63-countable-test.zh-CN.md)。这里 $D_\ell\in\mathcal W_b$，因为 $[f]\mapsto[\ell(f)]_D$ 保序嵌入良序。未假设 $D_\ell$ 是 b 完备的，也不需要它正规。

对任意 $h\in H$ 有

$$
\begin{array}{ll}
     D_{\ell\circ h}=D_\ell, & F_h\in D_\ell,\\
     D_{\ell\circ h}\lhd D_\ell, & F_h\notin D_\ell .
\end{array}                                                   \tag{1}
$$

第一行来自 $A$ 与 $h(A)$ 在 $F_h$ 上一样。第二行在每个移动点 $\xi$ 取

$$
                 w_\xi=\{Z\subseteq\xi:\xi\in h(Z)\}.
$$

局部函数商通过 $[f]\mapsto h(f)(\xi)$ 嵌入 b。且 $A\cap\xi\in w_\xi$ 等价于 $\xi\in h(A)$，在 $D_\ell$ 下求和正给 $D_{\ell\circ h}$。

给定有限多张 $D^j\in\mathcal W_b$，取一张 $\ell\in H$ 使各 $\rho_b(D^j_\ell)$ 的有限元组按字典序最小。由 (1) 每个分量都只能不变或下降。因此

$$
               \forall h\in H\ \forall j\quad
               F_h\in D^j_\ell,\qquad
               F_{\ell(h|V_T)}\in D^j .                        \tag{2}
$$

第二式因为 $\ell(F_h)$ 正是 $\ell(h|V_T)$ 在 b 以下的固定点集。没有在不同的 h 上临时更换 $\ell$。有限个分量也可按通常的序数自然和合为一个秩。不可把有限组直接改为可数列，旧稿 63 已给出反例。

## 二　孤立目标上的真共尾族

沿用 [35](35-below-the-first-rank.zh-CN.md) 记号，在 S 中选 $b<d<C<T<\Gamma$。取 H 为恒等及 35 第一节的所有 h，要求固定 $b,C,T$ 并逐项固定 $P_b(X),P_C(X)$。这族对复合封闭，非恒等成员的临界点都是 $\beta$，首跳在 b 共尾。

给定 b 上任意有限多张 $\mathcal W_b$ 超滤，取第一节的 $\ell$，记 $g=\ell(\beta)$。则

$$
                  t_h=\ell(h|V_T)\qquad(h\in H,\ h\ne\mathrm{id})
$$

是地面 $V_T$ 上一族真正的初等自图。它们满足

* 临界点同为 g，首跳 $\ell(h(\beta))$ 共尾于 b，固定 $b,C$。
* 逐项固定 $\ell(P_b)$ 与 $\ell(P_C)$ 的全部值，输入可取整个 $V_{g+1}$。特别地也固定每个 $P_b(X),P_C(X)$，因为 $\ell(P_b)(\ell(X))=\ell(P_b(X))=P_b(X)$，对 C 相同。
* 每张图在 b 以下的固定点集都属于每张预先指定的超滤。

令 $p=i|V_{\beta+\omega\cdot2}$，则 $\ell(p)$ 是真正的外图，临界点为 g、目标 b，首个幂集上的限制正是 $\ell(P_b)$。若指定的测度是 $D=i(U)$，已得到共尾族在同一个 D 下的大固定点集。仍然不能直接断言 [固定方程分支 04](../stronger-ranks/04-one-power-set.md)，因为新外图把它自己的导出测度送到 $\ell(D)$，此处的支撑是 D。

## 三　拉回原来的 U，且 U 几乎每个临界点可用

任取 $A\subseteq V_\beta$ 和有限多张 $E_j\in\mathcal W_\beta$。在低处定义 $L\subseteq\beta$，令 $\kappa\in L$ 当且仅当在 $V_T$ 上有首跳共尾于 $\beta$ 的初等自图，临界点同为 $\kappa$，固定 $\beta,A$，在 $\beta$ 以下的固定点集属于所有 $E_j$。可额外要求固定 [35 第二节](35-below-the-first-rank.zh-CN.md) 的各项 $B_0^\beta$ 参数及全部指定秩层上的超滤。

在第二节指定 $D^j=i(E_j)$。则 $g\in i(L)$。要核对额外要求，对 $x=c(f)(\beta)\in B_0^\beta$ 有 $i(x)=P_C(f)(b)$，所以每张 $t_h$ 都固定它，秩层用旧稿 63。现在 $i(L)=P_b(L)$，故 $\ell(i(L))=i(L)$。于是

$$
              \ell(\beta)=g\in\ell(i(L))\quad\Longrightarrow\quad
              \beta\in i(L)\quad\Longrightarrow\quad L\in U . \tag{3}
$$

这里不需要另选一张平移使 $g=\beta$。取 $E_0=U$ 即得开头所述共同支撑。给定哪一张实际的 $i$ 作外图都可以，因低处 U 与首跳代表无关。这个结论也补上 35 第四节只在两条方程下得到的端点支撑。

## 四　高处拉回一层后，端点测度还可作为对象固定

指定 $D_j^b$，$0\le j\le n$，为 [29 第一节](29-true-cofinal-forks.zh-CN.md) 的连续种子测度。令 $r=i\cdot c$，将第二节得到的每张 $t_h$ 换成 $q_h=r(t_h)$。由于 r 固定 T，这是真正的 $V_T$ 自图。其临界点及首跳和 $t_h$ 相同，由 (2) 固定 b 和全部 $s_j^b$，$0\le j\le n$。它在 $V_{b+1}$ 上与 $t_h$ 相同，因为两图在 $V_b$ 上相同，均固定 b，且在 b 上共尾。又 $q_h$ 固定每个 $P_C(X)$，因为 $r(P_b(X))=P_C(X)$。

因此对每个 $x=c(f)(s_n^\beta)\in B_n^\beta$ 都有

$$
                       q_h(i(x))=q_h(P_C(f)(s_n^b))=i(x).
$$

如第三节再次使用 (3)，得到以下加强。对每个固定 $n<\omega$，第二节中低处参数族的允许范围可以从 $B_0^\beta$ 提到整个 $B_n^\beta$，允许固定的完整秩层可以从 $\delta<\sigma$ 提到 $\delta<s_{n+1}^\beta$。给定其余有限多张 $E_j$ 时在 (2) 中一起加入 $i(E_j)$，由于 $q_h$ 与 $t_h$ 在 b 以下相同，支撑不丢失。特别地取 $n=1$ 就可要求低处图把 U 当作对象固定。

这项推广对每个固定的 n 成立。对所有 n 同时指定每一层各一张检验测度会与旧稿 63 冲突。
