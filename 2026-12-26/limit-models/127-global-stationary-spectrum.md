# 任意高处的平稳分割和全序数固定点谱

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

将 [30](30-stationary-generation.md) 的结论升到全体序数。仍以同一外层 ZFC 中给出的 $X=V_{\lambda+1}$、$M=L(X)$ 为原底，$J,U$ 为原底集上的真见证，类作用按 proper 延拓取。记 $N_J=M[J]$、$N_U=M[U]$。不要求任何极限底集相同。

**定理。** 有

$$
 \boxed{\begin{aligned}
  N_U\subseteq N_J
   &\quad\Longleftrightarrow\quad
      \operatorname{Fix}J\subseteq\operatorname{Fix}U,\\
  N_U=N_J
   &\quad\Longleftrightarrow\quad
      \operatorname{Fix}J=\operatorname{Fix}U
    \quad\Longleftrightarrow\quad
      D_\omega^J=D_\omega^U .
 \end{aligned}}                                                     \tag{1}
$$

所有固定点集及 $D$ 图都在**全体序数**上比较。更具体地，外层有任意大的正则 $\chi$，使 $M$ 用同一规范表 $(B_\xi:\xi<\chi)$ 对所有见证 $j$ 满足

$$
                  B_\xi\text{ 在 }N_j\text{ 中平稳}
                       \iff j(\xi)=\xi.                            \tag{2}
$$

外层只用来找任意高的这样的 $\chi$，并不把选取 $\chi$ 的外层基数公式带入 $M$ 或 $N_j$。

## 1　公共的高正则点

在外层取任意无限基数 $\beta\ge |X|$，令 $d=2^\beta,\ \chi=d^+$。则 $d^{|X|}=d$。$\chi$ 在外层及所用各内模型中均为不可数正则基数，不存在 $X$ 到 $\chi$ 的共尾函数。

对任一 $j$ 和任一 $\rho<\chi$，

$$
                 D_\rho^j(\alpha)<\chi\quad(\alpha<\chi),\qquad
                           D_\rho^j(\chi)=\chi.                    \tag{3}
$$

确实 [118 §1](118-veblen-iteration.md) 的长度 $\rho$、值域界 $\alpha$ 的项在外层至多 $d$ 个。有限支撑只有至多 $d$ 种，函数为 $X$ 的有限幂上的 $\alpha$ 值函数，外层总数不超过 $d$。所以商序的序型严格小于 $\chi$。值域界换成 $\chi$ 时，每一项所用的函数都值域有界，故常值项在商里共尾，给出第二式。所用函数仍只取自 $N_j$，外部计数只给上界。

特别地，$j$、$\widehat I=q_{0,\omega}^j$ 及 $\widehat s=q_{\omega,\omega+\omega}^j$ 均固定 $\chi$，最后一个用 (3) 在两段端点的值。令 $G=N_\omega^j$，有 $G\subseteq M$，且 $\widehat s|\chi\in G$，这是以 $G$ 自己的初始测度作内部迭代。

## 2　规范分割在 $M$ 内平稳

在 $H^0=\mathrm{HOD}^M$ 中按规范良序取 $\chi$ 上可数共尾点的一个平稳分割 $(B_\xi:\xi<\chi)$。存在性和参数统一性同 [主 19 §1](../main/19-i0-nonreflection.md)，那里使用的是 HOD 内的 ZFC。这里分割的定义只需 $M$ 的原底和序数 $\chi$，所以每个 $j$ 固定整张表作为集合。

每个 $B_\xi$ 在 $M$ 中平稳。给任一 $M$ 中的 club，取其下一点函数，从某一组序数及一个 $X$ 参数定义。固定其中序数和公式，让集合参数走遍 $X$，失败处补零。在每个输入处对各输出加一取上确界，所得仍小于 $\chi$，且给出 $H^0$ 中的函数。它的极限闭点构成原 club 内的 $H^0$ club。这正是 30 §1 的论证。

## 3　转移

由 [Schlutzenberg，引理 6.4](https://arxiv.org/pdf/2006.01077#page=32)，任意 $x\in M$ 属于 $G$ 当且仅当遗传最终稳定，且在此情形 $\widehat s(x)$ 等于其充分晚阶段到极限的稳定像。该引理针对任意 $M$ 成员，无秩小于 $\Theta$ 的限制。特别 $H^0\subseteq G$。确实每个序数最终被有限移位固定，因而每个由序数定义的成员亦然，在 HOD 中再对传递闭包内的各成员分别使用。

若 $B_\xi$ 在 $N_j$ 平稳，取其中一个 $j|\chi$ 的极限闭点 $\alpha$。$N_j$ 内有该图，因完整迭代在其中定义。又 $\alpha$ 在 $H^0$ 中有可数共尾列，故 $j(\alpha)=\alpha$，于是

$$
              \alpha\in B_\xi\cap j(B_\xi)
                        =B_\xi\cap B_{j(\xi)}.
$$

由互不相交得到 $j(\xi)=\xi$。

反之若 $j(\xi)=\xi$，则 $B_\xi$ 被 $j$ 固定，亦被所有后续有限移位固定，后一断言由应用恒等式逐步传递。
所以

$$
                       \widehat I(B_\xi)=\widehat s(B_\xi).
$$

取 $\widehat s|\chi$ 的极限闭点 club $C\in G$。$B_\xi\cap C$ 内的每个点在 $H^0$ 中已有可数共尾列，故被 $\widehat s$ 固定。于是

$$
                   B_\xi\cap C\subseteq\widehat I(B_\xi).
$$

左边在 $M$ 中平稳，右边属于 $G$，故右边在 $G$ 中平稳。由 $\widehat I$ 的初等性回到 $N_j$ 即得 (2)。

## 4　全谱及应用

若 $N_U\subseteq N_J$，则 $N_J$ 中平稳的 $B_\xi$ 在 $N_U$ 内仍平稳。将 $\chi$ 取到任意高即得 (1) 的正向。反向只需截到 $\Theta$ 并用 30 的恢复。最后一个等价用 [118](118-veblen-iteration.md) 或 [119](119-all-veblen-levels.md) 的 $D_\omega$ 公式。

因此 [123](123-same-iteration-fixed-sets.md) 的固定点结论可不再把序数值截在 $\Theta$。具体说，若扩张相同，则

$$
 \begin{gathered}
     F_\nu^J=F_\nu^U\quad(\nu>0),\qquad
     a_\nu^J=a_\nu^U,\qquad T^J=T^U,\qquad W^J=W^U,\\
           \operatorname{Fix}D_\rho^J
                        =\operatorname{Fix}D_\rho^U\qquad(\rho\in\mathrm{Ord}).
 \end{gathered}
$$

这些由全序数上的 $F_1$ 等式、119 式 (2)、[122](122-absorbing-lengths.md) 及 123 的同一论证得到。

若另有 $U$ 保持 $J$ 的首次极限参数，则 [125](125-limit-stage-comparison.md) 中每个 $H_\xi$ 都逐点固定全部序数。证明与 [126 §3](126-absorbing-products.md) 相同，在第一段用 (1) 代替右复合所给的不动点等式。向后搬运时，第一段比较的序数值域是有限阶段的可数个可定义类的并，「每个序数均在其内」在 $N_J$ 中可一阶表述，由初等性搬运这句话即可。不必在较晚阶段重新假定外层 ZFC 中的原始底集。于是对每个极限长度 $\rho$，有

$$
     D_\rho^J=D_\rho^U,\qquad
     \mathrm{HOD}^{N_\rho^U}=\mathrm{HOD}^{N_\rho^J},\qquad
     \mathcal P(\alpha)^{N_\rho^U}
                   \subseteq\mathcal P(\alpha)^{N_\rho^J}
                                 \quad(\alpha\in\mathrm{Ord}).
$$

后两项同样适用于纯底模。仍有 [27](27-incomparable-grounds.md) 的不可比较例子，序数集包含没有把整个极限底集放入另一模型。
