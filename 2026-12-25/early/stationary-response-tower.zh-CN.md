# 从单行回应到平稳回应塔

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

沿用[全参数平稳对称塔](parameter-symmetry.zh-CN.md)的无选择二阶背景。集合部分满足 ZF，允许带类参数的分离、替代和初等类概括。类结构的初等性逐个公式理解，集合结构的初等性由普通满足关系定义。本稿给出候选原则、向下构造秩模型的证明，以及一个条件性反证。没有得到新候选的相对一致性或矛盾性。

## 1　定义

固定一座[全序数长度的吸收塔](absorption-tower.zh-CN.md) $J$，记其共同终点类为 $A_J$。原来的 $\mathsf{PS}$ 允许任意附加类 $P\subseteq V$，要求有一行保持 $J,P$ 的吸收嵌入，临界点在 $A_J$ 内，且该行的终点类平稳。

新的**平稳回应塔原则**要求对每个 $P$，都有另一座全序数长度的吸收塔 $B$，满足

$$
\begin{aligned}
K_i^\xi &: (V,\in,J,P,B_{<\xi})\longrightarrow
              (V,\in,J,P,B_{<\xi})\quad\text{初等},\\
\operatorname{crit}(K_i^\xi)&=d_\xi>\xi,\qquad d_0\in A_J,\\
K_i^\xi\circ K_t^\xi&=K_t^\xi\qquad (i<t),\\
K^\xi_{d_\eta}(d_\xi)&=d_\eta\qquad (\xi<\eta).
\end{aligned}
$$

各 $d_\xi$ 严格递增，$B_{<\xi}$ 是按第一坐标截断的单一关系。对每个 $\xi$ 定义

$$
S_\xi=\{t:K_t^\xi(d_\xi)=t\},\qquad
A_B=\{\lambda>0:\forall \xi<\lambda\quad \lambda\in S_\xi\}.
$$

最后一条要求为

$$
\boxed{A_B\text{ 与每个闭无界序数类相交。}}
$$

这里 $J$ 先固定，$B$ 可随 $P$ 改变。不同回应之间没有指定共同终点。特别地，没有要求 $A_B$ 包含 $A_J$ 与某个闭无界类的交。

## 2　终点的包含与反射

若 $\xi<\eta$，则 $d_\eta\in S_\xi$。第 $\eta$ 层的图固定层号 $\xi$ 并保持全部较早层，故 $K_i^\eta(d_\eta)\in S_\xi$。于是

$$
A_B\subseteq S_0\subseteq A_J,\qquad
S_\eta\subseteq S_\xi\quad(\xi<\eta).
$$

第二个包含关系说明了各层临界点也都属于 $A_J$，因为 $d_\eta\in S_0$ 对 $\eta>0$ 成立。$S_0\subseteq A_J$ 来自 $d_0\in A_J$ 及第零层保持 $J$。此外每个 $S_\xi$ 都包含 $A_B$ 在 $\xi$ 以上的尾部。

**反射引理。** 对任意 $\xi<\eta$，$S_\xi\cap d_\eta$ 平稳，且对每个 $\lambda\in S_\eta$，$S_\xi\cap\lambda$ 平稳。

任取闭无界集 $C\subseteq d_\eta$，令 $k=K^\eta_0$。$k(C)$ 包含 $C$，故由闭性包含 $d_\eta$。同时

$$
k(S_\xi\cap d_\eta)=S_\xi\cap k(d_\eta)\ni d_\eta .
$$

沿 $k$ 拉回非空交即得 $C\cap S_\xi\ne\varnothing$。再沿 $K^\eta_\lambda$ 搬运 $S_\xi\cap d_\eta$ 平稳的判断即可。这对外部给定的所有闭无界子集都成立。

特别地，若 $\lambda\in A_B$，则每个 $\xi<\lambda$ 都有 $S_\xi\cap\lambda$ 平稳。取 $\eta=\xi+1<\lambda$ 即可，因为 $\lambda$ 是不可数正则基数。还可在 $S_0$ 上递归令 $D_0=S_0$，后继步保留使 $D_\alpha\cap\lambda$ 平稳的 $\lambda\in D_\alpha$，极限步取交。归纳得 $S_\eta\subseteq D_\eta$。因此 $A_B$ 的每个 $\lambda$ 都通过全部 $\eta<\lambda$ 的反射检验。

## 3　跨越多个模型层级

以下各原则都使用同一形式的底塔 $J$，并对每个附加谓词另找回应。表中对回应塔的各项要求均包括第 1 节的嵌入等式。

| 记号 | 每次回应的要求 |
|---|---|
| $\mathsf{PS}$ | 一行，终点平稳 |
| $T_1$ | 全序数长度，每行终点平稳 |
| $T_2$ | 全序数长度，共同终点类 $A_B$ 无界 |
| $T_3$ | 全序数长度，共同终点类 $A_B$ 平稳 |

这里 $T_i$ 仅为本稿表格的局部编号。每一行都直接蕴含上一行。更强的是

$$
\boxed{T_3\ \Longrightarrow\ \text{存在 }T_2\text{ 的满类秩模型},\quad
T_2\ \Longrightarrow\ \text{存在 }T_1\text{ 的满类秩模型},\quad
T_1\ \Longrightarrow\ \text{存在 }\mathsf{PS}\text{ 的满类秩模型}.}
$$

### 共同的搬运步骤

先取一次回应塔 $B$。记 $d=d_0$。任给 $X\subseteq V_d$，在合适的 $\lambda\in S_0$ 处取

$$
Y=K^0_\lambda(X)\subseteq V_\lambda.
$$

若 $\lambda\in A_B$，所有 $\xi,i<\lambda$ 的 $K_i^\xi$ 都固定 $\lambda$，由吸收等式直接得到。它们也都固定 $Y$。

- 第零层由 $K_i^0\circ K_\lambda^0=K_\lambda^0$ 得到。
- 对 $0<\xi<\lambda$，令 $k=K_i^\xi$。由于 $d_\xi>d$，有 $k(X)=X$。又因它保持第零层且固定 $\lambda$，

$$
k(Y)=K^0_{k(\lambda)}(k(X))=K^0_\lambda(X)=Y .
$$

因此 $B$ 截到 $V_\lambda$ 后，对附加谓词 $Y$ 仍是一座完整回应塔。这里可以丢弃原先的参数 $P$。$J$ 也能截断，因为 $\lambda\in A_J$。局部每行的终点类是 $S_\xi\cap\lambda$，局部共同终点类是 $A_B\cap\lambda$。

最后沿 $K^0_\lambda$ 拉回“存在满足指定条件的回应塔”这个集合结构判断。该图把 $d,X,J\restriction V_d$ 分别送到 $\lambda,Y,J\restriction V_\lambda$。无须把整个 $B$ 假定在它的像中。由 $X$ 任意，得到所需的全参数结论。$d$ 是临界点，满足保证带全部类参数替代的[秩界性质](absorption-tower.zh-CN.md)，故模型的两部分为 $V_d$ 与 $\mathcal P(V_d)$。

### 三次下降

**从 $T_3$ 到 $T_2$。** 取 $\lambda\in A_B$ 同时是 $A_B$ 的极限点。此类点存在，因为无界类的极限点构成闭无界类。截断后 $A_B\cap\lambda$ 无界。应用共同搬运步骤。

**从 $T_2$ 到 $T_1$。** 取任意 $\lambda\in A_B$。由反射引理，局部每行的终点类都真平稳。应用共同搬运步骤。这一步事实上只需要一个共同终点。

**从 $T_1$ 到 $\mathsf{PS}$。** 取 $\lambda=d_1\in S_0$，只截断第零层。反射引理给出 $S_0\cap d_1$ 真平稳。第零层的吸收保证截断行保持 $Y$，故仍可拉回。实际上这里只用了两行，连第二行的终点平稳性都不需要。

以上每步均可让 $d$ 落在事先指定的任意闭无界类 $C$ 中，只须最初取 $P=C$。若 $C\cap d$ 有界，$C$ 中首个不小于 $d$ 的成员可由 $C$ 及小于 $d$ 的参数定义，故被第零层所有图固定，这与第一像无界矛盾。故 $C\cap d$ 无界，由闭性 $d\in C$。

## 4　新的矛盾检验

若 $A_B$ 在自身某个成员 $\lambda$ 处平稳反射，即

$$
\lambda\in A_B,\qquad A_B\cap\lambda\text{ 在 }\lambda\text{ 中平稳},
$$

则同一搬运步骤给出 $T_3$ 自己的满类秩模型。因此在没有更小满类秩模型的情形下，任何回应塔都不允许出现这样的点。仅由每个 $S_\xi\cap\lambda$ 平稳，不能直接推出它们的对角交平稳。

再取第二座回应塔 $B'$，参数包含第一座 $B$。应用[跨行反射引理](parameter-symmetry-obstruction.zh-CN.md)到 $B'$ 的第零层及其保持的 $A_B$，得到 $A_B$ 在 $A_{B'}$ 的每个成员处平稳反射。因此在上述最小情形下

$$
A_B\cap A_{B'}=\varnothing.
$$

这里有两个不同层次。同一座回应塔内部的终点类逐层包含，后来的一座塔却可能必须避开先前那座塔的共同终点。旧版 $\mathsf{PS}$ 的最小模型不允许两行共享终点，这不排除更强宇宙里的两行共享终点，因为更强宇宙已经有更小的 $\mathsf{PS}$ 模型。

对于通常可递归公理化、足以形式化语法的相应理论，以上满类模型构造给出逐级的一致性下界。未证明 $T_3$ 自身一致，亦未证明由 $T_3$ 必然产生使其自身下降的平稳反射点。
