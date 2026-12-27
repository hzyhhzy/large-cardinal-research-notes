# 8　裸副本的两轮下界与统一回应的分离

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

本篇证明[裸副本](02b-bases.zh-CN.md)两轮游戏 $G_2(L)$ 的若干后果。它们同时说明为何不能直接往回加统一表。

固定能继续下一轮的第一张检查图 $F$，首个标号为 $b$，标号列为 $r$。令 $J$ 为其作用。下一轮对任意给定的检查图颜色，都可取得检查图 $K$ 和 $d\in D_F\cap D_K$。可以在这次颜色中加入 $F$ 的记录。于是 $D_F\cap d$ 平稳，在 $K$ 的单次删除图 $k$ 所导出的正规测度中。记住 $J_{t_d}(b)=d$。

## 8.1　处理任意单独高参数

任给 $Z\in V_L$，可令第二轮保存

$$
r_i\mapsto J_{t_i}(Z)\quad(i<L).
$$

这是一张 $V_L$ 上的谓词。第二轮只说明这条序列被 $K$ 保存，**不能**由此推断 $F$ 在 $d$ 以前的图都固定 $J_{t_d}(Z)$。但有一个更直接的做法。

对 $g\in\operatorname{Inc}(d)$，在 $d$ 及以后补成恒等，得到 $\bar g$。有 $\bar g\circ t_d=t_d$，故

$$
J_{\bar g}(J_{t_d}(Z))=J_{t_d}(Z).
$$

这用的是 $F$ 本身，因而第二轮只需保存 $F$ 的记录，并不需要知道 $Z$。整批这样的图都固定 $d$，其标号表为 $r|d$。其中 $g$ 可以在 $d$ 内无界移动。

令 $\theta>b+\omega$ 且 $\theta<L$。把 $\theta$ 与任意 $Z\subseteq V_\theta$ 一起编码为刚才的参数。把上述作用限制到 $V_{J_{t_d}(\theta)}$。这些图固定 $J_{t_d}(\theta)$ 和 $J_{t_d}(Z)$，所以限制后得到全部 $\operatorname{Inc}(d)$ 在带此谓词的秩段上的初等作用，且列不动点集属于某个正规测度。所有受限数据的秩低于 $L$。沿 $J_{t_d}$ 拉回，得到

$$
V_L\models\quad
\forall\theta>b+\omega\ \forall Z\subseteq V_\theta\
\exists I\ \exists W\quad
\begin{gathered}
I:\operatorname{Inc}(b)\longrightarrow
\operatorname{Elem}(V_\theta,\in,b,Z),\\
\{i:s^I_i=i\}\in W,\quad W\text{ 为 }b\text{ 上的正规测度}.
\end{gathered}
$$

作用保留恒等、复合、首动临界点和标号规则。这里只回应一个指定的 $Z$。没有给所有 $P\subseteq V_b$ 同时指定回答，也没有声明同一个 $W$ 能跨越所有挑战。

特别地 $V_L$ 认为 $b$ 为 club Berkeley。给定含 $b$ 为元素的传递集 $N$ 和 $b$ 上的闭无界集 $C$，把它们一起点名。标号表的值域与 $C$ 相交，平移把首个标号送到每个标号，因此首个标号本身在 $C$ 内。取一张移动它的平移图，限制到 $N$ 即可。所有步骤都在 $V_L$ 中可见。

第一轮可额外保持任意指定的类谓词 $A$ 和任意闭无界集。首个标号在该闭无界集内，且 $F$ 给出的平移把它送到任意高处，保持 $A$。因而在两类对象模型 $(V_L,\mathcal P(V_L))$ 内，存在平稳多个既满足上述单参数性质、又能由保持 $A$ 的全域初等自图搬到任意高处的高度。这加强了只证明一个 club Berkeley 高度的存在。

## 8.2　同一个高度有全部低处捕获

任给 $Z\subseteq V_{b+1}$。在第二轮点名

$$
Y(r_i)=J_{t_i}(Z),
$$

未定义处填空。这一轮必须真的依赖 $Z$。取共同位置 $d$，并取第二张图在 $d$ 的插入 $k$。$k$ 保持 $Y$ 这个谓词，因此

$$
k(Y|d)(d)=Y(d)=J_{t_d}(Z).
$$

对任一个 $X\subseteq V_d$，$k(X)\cap V_d=X$。用 $W=\{S\subseteq d:d\in k(S)\}$，得到

$$
X\in J_{t_d}(Z)
\quad\Longleftrightarrow\quad
\{\alpha<d:X\cap V_\alpha\in Y(\alpha)\}\in W .
$$

沿 $J_{t_d}$ 拉回即可得 $Z$ 有局部捕获。$Z$ 任意，所以 $V_L\models\mathrm{LCP}(b)$。又因这只是一个不带其他参数的一阶判断，再沿每个 $J_{t_i}$ 送回，所有 $r_i$ 都在 $V_L$ 内满足同一结论。

由[吸收行反证](../obstructions/06-absorption-no.zh-CN.md)，**任何能继续第二轮的首图都满足**

$$
V_L\models\neg\mathrm{UR}(r_i)\qquad(i<L).
$$

故第 2b 篇的低处全表即便不使用同一缺口，只要允许第二轮回到第一轮活点，就有矛盾。

## 8.3　为什么这个分离不自动给裸副本反证

这里的量词为 $\forall P\,\exists I,W$。即使第二轮只选一次，同时证明「每个 $P$ 都有解」，沿 $J_{t_d}$ 拉回的也是单个存在判断。把这些判断合成一个函数需要额外依据。而且 $J_{t_d}$ 的值域通常不包含每个 $V_{d+1}$ 的点，所以没有理由让同一个测度在拉回后也适用于全部低处输入。这正是已排除版本使用过的额外步骤。
