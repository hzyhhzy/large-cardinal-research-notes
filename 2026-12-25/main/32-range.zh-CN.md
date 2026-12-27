# 32　固定整段像的原则

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

第一张图 $e$ 把高度 $h$ 向外送到 $H$。第二批图只在目标里活动，但必须把第一张图送到的每个对象留在原处。$h$ 并不属于 $e$ 的值域，第二批图可以把 $h$ 继续向上送。

## 一　定义

在 ZF 中，记 $D(h,\theta)$ 为以下条件。

* $h$ 是封闭高度，$\theta>h+\omega$。有初等嵌入 $e:V_{\theta+\omega}\to V_\eta$，$\operatorname{crit}(e)=h$，$H=e(h)>\theta+\omega$。
* 有一行 $k_i:V_{e(\theta)}\to V_{e(\theta)}$ 的初等自嵌入，$i<H$。各图临界点都是 $h$，且满足

  $$
  k_i\circ(e\restriction V_\theta)=e\restriction V_\theta,\qquad k_i\circ k_t=k_t\quad(i<t).
  $$

* 令 $b_i=k_i(h)$，$S=\{i<H:b_i=i\}$。要求 $S$ 在 $H$ 中平稳。

记 $Y(h)$ 为对每个 $\theta>h+\omega$ 都有 $D(h,\theta)$。所有对象均为集合。每个目标只给一张向外的图和一行自图，没有在 $H$ 上为所有高阶参数同时选择回应。

$H$ 是封闭高度，此事可在目标中绝对判断。$k_i$ 都固定 $H$。$b_i$ 在 $H$ 内严格递增且共尾，$b_i$ 也都是封闭高度。取 $U_e=\{X\subseteq h:h\in e(X)\}$，它是 $h$ 上的正规测度。对 $X\subseteq V_h$ 有

$$
k_i(X)=e(X)\cap V_{b_i}.
$$

因为 $e(X)\cap V_h=X$，而 $k_i$ 固定 $e(X)$。因而每个 $k_i$ 在 $h$ 处导出的测度都是 $U_e$，并且对 $X\subseteq h$ 有

$$
X\in U_e\quad\Longleftrightarrow\quad
\forall i<H\ b_i\in e(X).
$$

## 二　从一个给定目标读出的结论

给定 $\gamma>h+\omega$、$\gamma+\omega<\theta$ 和 $P\subseteq V_\gamma$。所有 $k_i$ 都固定 $e(\gamma)$ 和 $e(P)$。将它们限制到 $V_{e(\gamma)}$，就得到一行对带谓词 $e(P)$ 的初等自图，固定 $H$，公共临界点 $h$ 在 $H$ 以下，端点集平稳。限制行和判断其正确性所需的秩都低于 $\eta$。沿 $e$ 拉回存在判断，得到在原宇宙中存在

$$
\ell_i:(V_\gamma,\in,h,P)\longrightarrow(V_\gamma,\in,h,P)
\quad(i<h)
$$

初等，公共临界点 $d<h$，满足吸收、端点集在 $h$ 内平稳。$P$ 可包含任意一批给定的关系及其标签，但若要求逐项固定，标签也必须逐项固定。

所以 $Y(h)$ 蕴涵 $h$ 是 club Berkeley。对任一传递集 $M\ni h$ 和闭无界集 $C\subseteq h$，取足够高的 $\gamma,\theta$，把 $M,C$ 作为两个常元。若 $d\notin C$，则 $C\cap d$ 有界。用 $\sup(C\cap d)<d$ 并取严格高于它的首个 $C$ 成员，空集情形取 $C$ 的首项，就会得到被所有 $\ell_i$ 固定的 $[d,h)$ 中序数，矛盾。因此 $d\in C$。限制到 $M$，即得所需嵌入。

## 三　换一张图作向外的图

令 $D^-(h,\theta)$ 去掉 $D$ 的最后一条，保留其余要求。记 $Y^-$ 为相应的任意目标版。

给定 $h+\omega<\gamma<H$，在 $S$ 中取 $\lambda>\gamma+\omega$。作如下替换

$$
e'=k_\lambda\restriction V_{\gamma+\omega},\qquad
k'_i=k_i\restriction V_{k_\lambda(\gamma)}\quad(i<\lambda).
$$

$e'(h)=\lambda$，其目标为 $V_{k_\lambda(\gamma+\omega)}$。因为 $k_i k_\lambda=k_\lambda$，每个 $k_i$ 固定所需的目标层和 $k_\lambda(\gamma)$，并逐点固定 $e'[V_\gamma]$。$k_\lambda(H)=H$ 保证全部新数据和检验均在 $V_H$。它们满足 $D^-(h,\gamma)$，新端点集恰为 $S\cap\lambda$。

得到

$$
D(h,\theta)\quad\Longrightarrow\quad V_H\models\mathrm{ZF}+Y^-(h).
$$

因此 $V_H$ 认为存在某个 $x$ 满足 $Y^-(x)$。沿 $e$ 将关于 $V_H$ 的集合满足关系拉回，得到

$$
\boxed{\quad D(h,\theta)\quad\Longrightarrow\quad
V_h\models\mathrm{ZF}+\exists x\,Y^-(x).\quad}
$$

这一步既不需要对所有目标同时有图，也不需要 $S$ 平稳。只要 $S$ 无界即可。

若有无界多个 $\lambda\in S$ 满足 $S\cap\lambda$ 平稳，则同一证明给出

$$
\boxed{\quad V_h\models\mathrm{ZF}+\exists x\,Y(x).\quad}
$$

一个方便的充分条件是 $S$ 属于 $H$ 上某个正规测度 $W$，并且该测度由定义在足够高真实秩段的初等图 $f$ 导出。此时 $H\in f(S)$，$f(S)\cap H=S$ 在 $H$ 平稳，用 $f$ 拉回可知反射点集本身在 $W$ 中。只假设 $W$ 正规时须另作检查。若反射失败，在 ZF 中不能未经说明地为每个失败点选择一个避开反射的闭无界集。

## 四　界限

这一模型下降没有使 $Y$ 自己矛盾。最后一个方框用到了额外的反射，平稳性本身没有给出它。若 $\mathrm{ZF}+\exists x\,Y(x)$ 能证明总有一份满足最后一个方框前件的记录，则该理论会证明有自身的传递秩模型，因而矛盾。也可取满足该理论的最小秩模型，在其内部重复一遍，直接得到更小者。这里的 $Y$ 是单个公式，$V_\alpha$ 和封闭性在相关更高的封闭秩段内绝对。

这里没有把「对每个参数分别有一行」换成「所有参数的行组成一个函数」。[第 30 篇](30-bounds-no.zh-CN.md)说明后一个要求会在许多地方造成矛盾。
