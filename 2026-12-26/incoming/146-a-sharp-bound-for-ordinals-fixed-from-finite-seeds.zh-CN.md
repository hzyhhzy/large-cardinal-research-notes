# 146　只用短外图的有限种子上界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇假设[144](144-a-short-outer-map-repairs-an-arbitrary-family.zh-CN.md) 的短外图

$$
                   p:V_{d+1}\prec V_{L+1},\qquad
                              \operatorname{crit}(p)=d ,
$$

以及如下低端条件。对任意 $A\subseteq V_d$，有一个非平凡 $V_d$ 初等自图 t 保持 A 为谓词。原 07 足够。这里不需要每次有族、平稳性或任一条方程。

在 $V_L$ 中计算

$$
 \begin{aligned}
  X&=V_{d+1},\\
  \mathscr W&=\{B:B\text{ 是 d 上超滤，且 }{}^dd/B\text{ 良序}\},\\
  K&=\sup_{B\in\mathscr W}(\rho(B)+1),&
                o(B)&=\operatorname{otp}({}^dd/B),\\
  D_\eta&=\{A\subseteq d:\eta\in p(A)\}\qquad(\eta<L).
 \end{aligned}
$$

$\rho$ 为[原稿 63](../../2026-12-25/main/63-countable-test.zh-CN.md) 在整个 $\mathscr W$ 上的关系秩。每个 $D_\eta\in\mathscr W$，因按 $\eta$ 求值把商序嵌入 L。由[固定方程路线 59 第二节](../stronger-ranks/59-short-outer-map-and-all-ultrafilter-ranks.md)，

$$
                 \rho(B)\le o(B)<\Theta(\mathcal P(d))<L,\qquad
                                    K\le\Theta(\mathcal P(d)).
\tag{1}
$$

$\rho$ 的值域是 K，因为良基秩的值域为初段。任一 $V_L$ 初等自图 q 固定 d 和 $\rho(B)$，就固定 B，见原稿 63 的移动引理。本篇不假设同层隔离或这些超滤可良序。

## 一　固定性给出的界

取非空有限集 $I\subseteq L$，要求 d 由 I 在 $V_L$ 中可定义。例如 $d\in I$ 时可以用 I 中相应的有限位置。若 $I=\{\eta\}$，$d\le\eta<K$，也可以用首个满足 $\Theta(\mathcal P(\alpha))>\eta$ 的 $\alpha$，理由是 d 的封闭性和 (1)。置

$$
                           \mu_I=\max_{\eta\in I}\rho(D_\eta).
$$

对有限个指定的 X 参数 $\vec x$，考虑下列实际高端图

$$
 q=p(t),\quad t:V_d\prec V_d,\quad q\text{ 逐项固定 }
                              I,\ \vec x .
\tag{2}
$$

不需要这些图组成的集合属于 $V_L$。

**定理。** 若 $\delta<K$ 被 (2) 中的全部图固定，则

$$
                               \boxed{\delta<\mu_I.}
\tag{3}
$$

允许 $\vec x$ 随 $\delta$ 改变。

**证明。** 假设 $\mu_I\le\delta<K$，固定一个 $E\in\mathscr W$ 使 $\rho(E)=\delta$。在 $V_L$ 中取一个只由 d 定义的极限 $\Gamma<L$，使其高过 d、K 以及超滤、秩函数、函数商和相应序型计算所用的一切集合的秩，并留出有限余量。可取 $\Theta(\mathcal P(d))+\omega\cdot2$。相应计算均可用低秩关系及其秩函数，(1) 给出秩界。

在 $V_L$ 中考虑所有满足下列条件的图 T。

$$
 \begin{gathered}
      T:V_\Gamma\prec V_\Gamma,\quad \operatorname{crit}(T)<d,\quad
             T(d)=d,\quad T(E)=E,\\
         T\text{ 逐项固定 }\vec x\text{ 和每个 }D_\eta\quad(\eta\in I).
 \end{gathered}
\tag{4}
$$

这样的图存在。用低端条件取一张保持全部 $\vec x$ 的低图，再用 144 的单图尾项稳定 d、$\Gamma$ 以及 E 和有限张 $D_\eta$。稳定后的图仍保持 $\vec x$，限制到所需高度即得 (4)。这些 T 是 $V_L$ 的集合。

取临界点 c 最小的 T，令 $t=T\restriction V_d$，$q=p(t)$。由 T 固定各 $D_\eta$ 及原稿 63 第五节的对角引理，

$$
                       F_t\in D_\eta,\qquad q(\eta)=\eta .
$$

因此 q 固定 d，且 $q\restriction X=T\restriction X=t^+$，所以满足 (2)。由假设 q 固定 $\delta$，故也固定 E。

对每个 $\eta\in I$，若 $\rho(D_\eta)=\delta$，q 已固定它的秩。若 $\rho(D_\eta)<\delta$，由 $\delta\le o(E)$ 取 $f:d\to d$ 使

$$
                           [f]_E=\rho(D_\eta).
$$

这里方括号记商序号。因 $q,T$ 同时固定 E、对 f 作用相同，T 又固定 $D_\eta$ 和 d，

$$
          q(\rho(D_\eta))=[q(f)]_E=[T(f)]_E
                            =T(\rho(D_\eta))=\rho(D_\eta).
$$

故 q 对每个 $\eta\in I$ 都固定 $D_\eta$。于是 q 固定 (4) 定义所用的全部参数，必须固定最小 c。这与 $q(c)=t(c)>c$ 矛盾。

关键在于 (4) 只把各 $D_\eta$ 作为参数，没有把 p、(2) 的整个图族或任何外部选择表列入定义。q 本身也不需要是 $V_L$ 内的元素。

## 二　可加入同层的全部超滤

令 $H_I$ 为 $V_L$ 中以下有限步骤能生成的全部对象。定义生成过程时可在外部使用 p。

* 从 I 中的各项、X 的各个元素以及 $p(f)(\eta)$ 开始，其中 $\eta\in I$ 且 $f:d\to V_d$。
* 加入已有有限参数在 $V_L$ 中唯一刻画的对象。
* 当 $\gamma\in K$ 已经生成时，加入全部 $\rho(B)=\gamma$ 的 $B\in\mathscr W$。

每个生成对象都只用到有限个 X 参数。第一种求值的参数还包括 $f\in X$。若 q 符合 (2) 并逐项固定这些 X 参数，则固定该生成对象。对于第一种求值，用

$$
                  q(p(f)(\eta))=p(t^+(f))(\eta)=p(f)(\eta).
$$

这是把有界截段取并的公式沿 p 搬运，并用 q 固定 $\eta$。计算只需在 $p(f)$ 的一个足够长截段中看到所求值的有序对。最后的生成步骤用移动引理。故 (3) 给出

$$
            \boxed{\quad H_I\cap K\text{ 是不超过 }\mu_I
                                      \text{ 的一个序数初段}.\quad}
\tag{5}
$$

初段性是因为若 $\gamma\in H_I\cap K$，取该层一张 E，则 $\gamma\le o(E)$，每个更小序数都可用 E 和一个 X 中的代表函数读出。这里把某层**全部的**超滤作为生成规则，未宣称它们在原来的单种子求值集合内。

## 三　几个立即推论

用 $I=\{d\}$ 知 $\rho(D_d)>d$。以后对每个 $d\le\eta<K$ 用 $I=\{\eta\}$，得到

$$
             \eta<\rho(D_\eta)<K,\qquad
       \{p(f)(\eta):f:d\to V_d\}\cap K\subseteq\rho(D_\eta).
\tag{6}
$$

特别 K 为极限。若 $\rho(B)=\eta$，则 $H_{\{\eta\}}$ 含 B 和所有代表，因此 $o(B)\le\rho(D_\eta)$。对 $\eta<d$，可改用 $H_{\{d\}}$。所以

$$
                         o(B)<K,\qquad K=\sup_{B\in\mathscr W}o(B).
\tag{7}
$$

这些界只用了短外图和低谓词输入。没有假定比 d 高两层的初等性或 $\mathscr W$ 上的任何良序。
