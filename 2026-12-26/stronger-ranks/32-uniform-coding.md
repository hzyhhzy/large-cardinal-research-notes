# 32　小幂集的统一枚举

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [30](30-hereditary-small-model.md) 的记号。这里证明在 $W'$ 内有单个函数

$$
      \Pi=\langle\pi_\alpha:\alpha<K\rangle,\qquad
                      \pi_\alpha:X\twoheadrightarrow\mathcal P(\alpha).
$$

$\Pi$ 可作为 $\mathcal C$ 中的一个类参数。证明直接改写 [Goldberg 的 Coding Lemma，Definition 4.6、Lemma 4.11 及 Theorem 4.18](https://arxiv.org/pdf/2006.01084#page=26) 的方法。本处 [31](31-two-external-actions.md) 可在构造完一整张表以后取保持该表的图，因此弱编码只需取像一次。

下文的满射、子集与关系都先在 $W'$ 内取。“小”仍指可由 $X=V_{d+1}$ 的子集满射得到。使用 30 的小并封闭性和可定义的 $\mathrm{Ord}\times X$ 部分满射，没有假设依赖选择。

## 一　先取共尾子关系

对 $0<\eta<K$，考虑 $X$ 到 $\eta$ 的满射 $\phi$，以及 $X$ 上二元关系 $R$。若 $\phi[\operatorname{dom}(R)]$ 在 $\eta$ 共尾，希望有子关系 $R'\subseteq R$ 仍满足此共尾条件。

**引理。** 有一个小的关系族 $\Gamma$，使对任意上述 $\phi,R$，所求 $R'$ 可取在 $\Gamma$ 内。

若无这样的 $\Gamma$，在 $W'$ 内递归作表 $\langle A_\alpha:\alpha<d\rangle$。每个 $A_\alpha$ 是非空的小集，成员是对 $(\phi,R)$。在第 $\alpha$ 步，取所有更早 $A_\beta$ 中的关系 $Q$，以及所有 $t\in X$ 编码的 $V_d$ 初等自图，组成关系族

$$
        \Gamma_\alpha=
           \bigl\{\,\{(t^+(x),t^+(y)):(x,y)\in Q\}:Q,t\text{ 如上}\,\bigr\}.
$$

该族小。按反设，有 $(\phi,R)$ 的域像共尾，却没有 $\Gamma_\alpha$ 中的共尾子关系。用 30 第一节的部分满射，取首次出现这类对的序数下标，再取该下标处所有合格的 $X$ 编码输出作 $A_\alpha$。因此递归步骤单值且不空。

整张表属于 $H$，因为长度 $d$ 小，每项及其所用对象的传递闭包均小，并有小并封闭性。现在在 $V_L$ 中用 31 取 $j:H\prec H$ 固定整表和 $\eta$，临界点 $c<d$。给定的有限个 $H$ 元素可用单点类及标签标出。取 $(\phi,R)\in A_c$。则

$$
                       (j(\phi),j(R))\in A_{j(c)}.
$$

但是 $Q'=\{(j(x),j(y)):(x,y)\in R\}$ 属于 $\Gamma_{j(c)}$，因为 $c<j(c)$，而 $j\restriction X=t^+$ 由一个 $t\in X$ 给出。它是 $j(R)$ 的子关系，且

$$
                 j(\phi)[\operatorname{dom}(Q')]
                        =j[\phi[\operatorname{dom}(R)]]
$$

在 $\eta$ 仍共尾，因为 $j(\eta)=\eta$。这些集合和关系都在 $W'$ 中，给出与构造相反的见证。引理得证。

## 二　逐个覆盖全部下标

对 $0<\eta<K$ 证明加强版。存在小的关系族 $\Gamma$，使每个满射 $\phi:X\to\eta$ 和任一二元关系 $R\subseteq X^2$ 都有 $R'\in\Gamma$ 满足

$$
                  R'\subseteq R,\qquad
            \phi[\operatorname{dom}(R')]=\phi[\operatorname{dom}(R)] .
$$

对 $\eta$ 归纳。空下标只需空关系。后继时对前面部分用归纳假设，再允许多添一个序偶以反映最后一项，若最后一项没有原像则不添。对初段 $\beta>0$，可先将 $\phi$ 在值不小于 $\beta$ 处改为零，同时只考虑原来取值小于 $\beta$ 的域上关系。这就能直接套用 $\beta$ 的满射版本。

设 $\eta$ 是极限。用 30 第一节的统一小命中族，在每个 $\beta<\eta$ 取到至少一份符合归纳假设的小关系族。将所得全部族合并，仍小，再加入空关系，写为满射 $\pi:X\to\Lambda$ 的值域。固定一个满射 $\psi:X\to\eta$，并用第一节得弱编码族 $\Sigma$。

对给定的 $\phi,R$，令 $S(a,u)$ 表示 $\pi(u)$ 是 $R$ 在 $\phi$ 值小于 $\psi(a)$ 的部分上的一个子关系，且它覆盖该部分的全部 $\phi$ 下标。对每个 $a$ 这样的 $u$ 存在。取 $\bar S\in\Sigma$，使 $\bar S\subseteq S$ 且 $\psi[\operatorname{dom}(\bar S)]$ 共尾于 $\eta$。则

$$
                         R'=\bigcup_{u\in\operatorname{ran}(\bar S)}\pi(u)
$$

满足所需等式。让 $\bar S$ 遍历 $\Sigma$ 得到的小关系族对一切 $\phi,R$ 都可用。

## 三　同时为每个 $\alpha<K$ 指定满射

对 $\alpha>0$ 固定一张满射 $\phi:X\to\alpha$。任给 $A\subseteq\alpha$，用第二节处理域为 $\phi^{-1}(A)$ 的关系，可由小关系族中的某个成员读出 $A$。所以 $\mathcal P(\alpha)$ 小，$\alpha=0$ 的情形显然。

现在对每个 $\alpha<K$，在 30 第一节的编码中，取首次出现满射 $X\to\mathcal P(\alpha)$ 的序数下标。把此下标处的全部合格满射同时使用，一项 $X$ 输入指定满射，另一项 $X$ 输入求值，无效输入填空集。通过固定的 $X$ 内配对合成一张满射 $\pi_\alpha$。这个规则对所有 $\alpha<K$ 单值，故在 $W'$ 里有整张表 $\Pi$。

每张 $\pi_\alpha$ 都属于 $H$，因此 $\Pi$ 的图可作 $\mathcal C$ 中的类。由 [31](31-two-external-actions.md)，在选择两张同迹图时，可从一开始就要求它们保持这张表。相应地，任一这样的图 $j$ 都有

$$
                    j(\pi_\alpha(x))=\pi_{j(\alpha)}(j(x)).
$$

若两张图在 $X$ 上相同，则它们在某一个序数 $\alpha$ 上相同，就已经在 $\mathcal P(\alpha)^{W'}$ 上逐点取相同的像。这个结论没有提高到 $\mathcal P(\mathcal P(\alpha))^{W'}$。例如 $\mathscr U_d\subseteq\mathcal P(\mathcal P(d))$，而它在 $W'$ 中不能小，因为其函数商序型共尾于 $K$。
