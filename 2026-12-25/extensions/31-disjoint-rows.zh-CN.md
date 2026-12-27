# 31　各行端点分离，改用端点以下的同时反射

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

从本篇起舍弃[已被反证的共同端点和原全塔](29-two-rows-no.zh-CN.md)。只要求后行识别前行的记录，不规定后一行的临界点必须等于前一行的某个跳跃。下文在 ZF 中对封闭高度 $L$ 进行。全部反射都用真实的闭无界子集来判断。

## 31.1　定义

任给 $P\subseteq V_L$，考虑一张表 $K$，行列号均小于 $L$。对 $\xi<L$，第 $\xi$ 行为

$$
k_i^\xi:(V_L,\in,P,K_{<\xi})\longrightarrow
(V_L,\in,P,K_{<\xi})\qquad(i<L)
$$

的初等自图，共同临界点 $d_\xi>\xi$，且 $k_i^\xi k_j^\xi=k_j^\xi$ 对 $i<j$。记

$$
b_i^\xi=k_i^\xi(d_\xi),\qquad S_\xi=\{i:b_i^\xi=i\}.
$$

各 $S_\xi$ 均要求平稳。除此以外没有跨行等式。称 $\mathsf R(L)$ 为对每个 $P$ 各自有一份这样的表，不预选所有表。

给定一份表，定义

$$
C(K)=\{\lambda<L:\lambda\text{ 封闭，且每个 }\xi<\lambda
\text{ 均有 }S_\xi\cap\lambda\text{ 在 }\lambda\text{ 内平稳}\}.
$$

记 $\mathsf R^+(L)$ 为对每个 $P$ 各自有一份表，满足

$$
S_0\cap C(K)\ne\varnothing .
$$

这一要求只让第一行在某个能同时反射前面各行的高度上有端点，**不要求任何第二行也在此处有端点**。试探性新原则的主要问题就是这个特殊交是否可能非空。

## 31.2　分离和单向反射都自动成立

若 $\xi<\eta$，后行每张图固定层号 $\xi$，并保持前行记录，所以固定 $d_\xi$ 和各自下标已固定时的前行值。后行的临界点 $d_\eta$ 必大于 $d_\xi$，否则固定 $d_\xi$ 与 $b_i^\eta$ 无界冲突。同理

$$
b^\xi[d_\eta]\subseteq d_\eta.
$$

[第 29 篇](29-two-rows-no.zh-CN.md)迫使 $d_\eta\notin S_\xi$，沿后行搬运即得 $b_i^\eta\notin S_\xi$。所以各行端点集两两不交。

同时有

$$
S_\xi\cap d_\eta\text{ 平稳},\qquad S_\xi\cap b_i^\eta\text{ 平稳}.
$$

证明与[早期跨行反射](../early/parameter-symmetry-obstruction.zh-CN.md)相同。若有 $D\subseteq d_\eta$ 闭无界而避开 $S_\xi$，则 $k_t^\eta(D)$ 避开 $S_\xi$，且包含 $d_\eta$ 和所有 $b_i^\eta$（$i<t$）。后一个包含关系使用同行吸收。于是 $b^\eta$ 的每个极限闭包点 $\lambda$ 都不在 $S_\xi$ 中，取 $t>\lambda$ 即可，因为 $k_t^\eta(D)$ 是 $b_t^\eta$ 内的闭集。这与 $S_\xi$ 平稳矛盾。再将 $d_\eta$ 处的判断沿 $k_i^\eta$ 搬运，得到第二个断言。

事实上若 $\mathsf R(L)$ 成立，对任何已给定的表 $K$，$C(K)$ 自动平稳。把 $K$ 作新输入，取新表的第一行。对每个 $\xi$ 小于新临界点都可用刚才的反射引理。所以此临界点属于 $C(K)$，由初等性，其全部跳跃也属于 $C(K)$。但这些点全都避开 $S_0$，故没有由此取得 $\mathsf R^+$。

## 31.3　一次共同反射给出整个表原则的模型

**定理。** 只需某个 $P$ 的某一份表满足 $\lambda\in S_0\cap C(K)$，就有

$$
\boxed{V_{d_0}\text{ 配以全部子集作谓词，满足 }\mathsf R.}
$$

右侧精确地说，是外部按上述定义有 $\mathsf R(d_0)$，而 $V_{d_0}$ 满足 ZF 且允许这些谓词作分离与替代参数。

任给 $X\subseteq V_{d_0}$。写 $a=k_\lambda^0$、$Y=a(X)$。第一行的早期图固定 $\lambda$ 和 $Y$。后面各行未必固定 $\lambda$，不能把它们直接当作保持 $Y$ 的图。为此定义谓词

$$
Y_\infty=\bigcup_{i<L} k_i^0(X).
$$

若 $i<t$，则

$$
k_t^0(X)\cap V_{b_i^0}=k_i^0(X).
$$

因为 $k_t^0(X)\cap V_{d_0}=X$，再应用 $k_i^0$ 即得。所以 $Y_\infty\cap V_\lambda=Y$。后面各行保第一行记录，且固定参数 $X$，故在全高度上保此谓词。

对 $\xi<\lambda$，因 $S_\xi\cap\lambda$ 平稳，$d_\xi<\lambda$ 且 $b^\xi[\lambda]\subseteq\lambda$。每个较小下标的图把 $V_\lambda$ 映入它自己，因为固定共尾多个本行跳跃。按[第 22 篇第 1 节](22-cut-and-transfer.zh-CN.md)的初等链，$V_\lambda$ 在带 $P,K_{<\xi}$ 的结构中初等嵌入 $V_L$。当 $\xi>0$ 时还可加 $Y_\infty$，它已由该语言和 $X\in V_\lambda$ 定义。故这些图限制到 $V_\lambda$ 后保持前面截段和 $Y$。当 $\xi=0$ 时直接用固定 $\lambda,Y$ 的相对化。各行的端点集为 $S_\xi\cap\lambda$，所以截段是一份对 $Y$ 的合格表。

现在只把“在高度 $\lambda$ 对 $Y$ 存在一张这样的表”这一有界秩判断沿 $a$ 拉回。得到高度 $d_0$ 对 $X$ 的表。$X$ 任意，证毕。

若 $\mathsf R^+(L)$ 成立，通过在 $P$ 里点名任意给定的闭无界集，可让这种 $d_0$ 在 $L$ 内平稳出现。第一行端点与此闭无界集相交，沿对应图拉回就有 $d_0$ 在其中。

## 31.4　原反证卡在何处

尽管每行的端点在 $\lambda$ 以下进入平稳反射，这里的后行临界点不是 $\lambda$。它们各自的跳跃也不会等于 $\lambda$。上述 $Y_\infty$ 办法处理的是 $X\subseteq V_{d_0}$，不能平移到任意 $Z\subseteq V_{d_0+1}$。在后一层，$k_t^0(Z)\cap V_{d_0+1}$ 一般不等于 $Z$，截段相容公式就没有依据。

同一张表若有两个 $S_0\cap C(K)$ 中的点，可截到较晚点保留较早点，得到 $\mathsf R^+$ 的较低模型。这不说明只有一次交点的版本自相矛盾。这里仅证明了模型下界，尚未证明相容性。
