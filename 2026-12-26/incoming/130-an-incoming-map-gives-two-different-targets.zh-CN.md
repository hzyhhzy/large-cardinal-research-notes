# 130　Q 的同一张入射图有两个不同的自然目标

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用[交叉核查中的 Q](../cross-checks/incoming/02-club-cuts.zh-CN.md)，闭高度为 $\theta$，固定目标为 $\gamma$。给定任意低谓词 $D\subseteq V_\theta$，把

$$
                 E=\{\alpha<\theta:(V_\alpha,\in,D\cap V_\alpha)
                                     \prec(V_\theta,\in,D)\}
$$

的一个 club 子集和 D 一并作为输入。所需 club 用交叉核查  02 第二节的最小见证秩封闭构造即可。于是仍对平稳多 $\beta$ 有

$$
   e:V_\sigma\prec V_\gamma,\qquad
   \operatorname{crit}(e)=\beta<\rho<\sigma<\theta,\qquad
   e(\rho)=\theta,\quad e[\rho]\subseteq\rho,\quad
                       e(D\cap V_\rho)=D.
$$

这里 $\rho,\sigma\in E$，且 $e[\sigma]$ 在 $\gamma$ 共尾。各符号上的方括号表示逐点像。

$\rho,\theta$ 都满足[115](115-the-exact-height-for-every-length-and-a-weaker-hypothesis.zh-CN.md) 的条件。对 $\theta$，可直接用[交叉核查  01 第四节](../cross-checks/incoming/01-incoming.zh-CN.md) 的自图反射。只求临界点无界时，取上面的 $s=e\restriction V_\rho$，由 $\rho\in E$ 它是 $V_\rho$ 的自图。于是 $e(s)$ 为 $V_\theta$ 的自图，临界点 $e(\beta)>\beta$。对 $\rho$，把 $\theta$ 的封闭性和自图临界点无界沿 e 拉回即可。所有图及相关真值检验仅用端点加有限秩，$\sigma>\rho+\omega$ 及 $\gamma>\theta+\omega$ 保证绝对性。

## 一　高处实际结构的核对

按[119](119-finite-terms-over-the-common-cardinals.zh-CN.md) 的记法，对任意序数 $\xi$ 有

$$
           |C_\xi^d|\le\max(d,|\xi|)
\tag{1}
$$

其中 d 可为 $\rho$ 或 $\theta$。因为所有更低序数可由 $V_d$ 的低参数及 $\xi$ 中的有限位置列给出。对固定位置列、固定低秩段，其所能给出的序数的序型低于 d，由封闭性得出。按低秩段下标、位置列和结果在其中的序号即可完成编号。特别地每个严格大于 d 的实际无限基数 t 都有 $C_t^d=t$，由连续性及 (1) 即知。

$V_\sigma,V_\gamma$ 都满足 ZF。前者由反射而来，后者由 e 的初等性而来。因此每个低于相应高度的序数，其真实后继基数也低于该高度。实际良序码都在该秩段内，秩段中的坍缩同时给出真实序型。故 $\sigma,\gamma$ 都是实际极限基数，即使外部共尾度未必大。由 (1)，

$$
                    C_\sigma^\rho=\sigma,\qquad
                  C_\gamma^\rho=C_\gamma^\theta=\gamma .
$$

并且在这些高度以下，$V_\sigma$ 和 $V_\gamma$ 能正确识别相应的低模型并及共同基数。因为这些高度在所涉及的低模型中封闭，由[117](117-common-cardinals-are-simultaneous-indiscernibles.zh-CN.md) 及 104 的凝聚论证，每个秩低于高度的低模型对象都已在该高度以前构造出来。

## 二　整个入射限制的两个目标

写

$$
   M=A_\sigma^\rho=V_\sigma\cap\mathfrak L_\rho,\qquad
   N=A_\gamma^\theta=V_\gamma\cap\mathfrak L_\theta,\qquad
   N_0=A_\gamma^\rho=V_\gamma\cap\mathfrak L_\rho.
$$

令 $p=e\restriction M$。有

$$
     \boxed{\qquad
             p:M\prec N,\qquad
               \bigcup_{X\in M}p(X)=N_0,\qquad
                            p:M\not\prec N_0 .
            \qquad}
\tag{2}
$$

第一式因为两边在真秩段里分别以 $\rho,\theta$ 为参数统一定义。更具体地，p 在[121](121-exact-product-of-elementary-embedding-spaces.zh-CN.md) 中的两个分量恰是 $e\restriction V_\rho$ 作为到 $V_\theta$ 的图，以及 $e\restriction\sigma$ 作为到 $\gamma$ 的序映射。每个 $\xi<\sigma$ 还满足

$$
       e(A_\xi^\rho)=A_{e(\xi)}^\theta,\qquad
                      e(C_\xi^\rho)=C_{e(\xi)}^\theta .
$$

若 $X\in M$，可取 $\nu<\rho$ 使 $X\in L(V_\nu)$。于是 $p(X)\in L(V_{e(\nu)})$，其中 $e(\nu)<\rho$，故 $p(X)\in N_0$。反向，给定 $y\in N_0$，由 $e[\rho]$ 在 $\rho$ 共尾可取 $\nu<\rho$ 使 $y\in L(V_{e(\nu)})$。再由 $e[\sigma]$ 的共尾性取 $\alpha<\sigma$ 使 $e(\alpha)>\operatorname{rank}(y)$。于是

$$
                   y\in p\bigl(V_\alpha^{L(V_\nu)}\bigr).
$$

输入属于 M，得第二式。最后，M 和 $N_0$ 都有首个缺失集合秩段 $\rho$，而 $p(\rho)=\theta\ne\rho$，得第三式。作为到 $N_0$ 的图，p 仍然共尾且有界初等，亦保持反映单层存在前缀接有界公式，理由同[123 第三节](123-canonical-maps-on-adjacent-intervals-and-their-local-graphs.zh-CN.md)。

这给出原 Q 图上的一个确切区分。若把目标只缩到所有像集中的成员之并，原先的全初等性确实会消失。弱集合论里同类现象的文献背景可见 [Gitman、Hamkins、Johnstone](https://arxiv.org/abs/1110.2430)。

## 三　共同基数位置上的同时检验

对任何 $m\ge1$ 和 $Y\subseteq[\rho]^m$，若 $Y\in\mathfrak L_\rho$，则

$$
         \{C_\xi^\rho:\xi<\theta\}
                    \quad\text{对 }e(Y)\text{ 齐性。}
\tag{3}
$$

确实 Y 属于 $A_1^\rho$，可用一张低表在长度 $\rho$ 处计算，指定有限下标也属于 $V_\rho$。e 把这些低参数仍送入 $V_\rho$，只把长度改为 $\theta$。于是对 $e(Y)$ 的检验可在某个 $L(V_\nu)$，$\nu<\rho$ 内用低参数及 $\theta$ 表述。$\theta=C_\theta^\rho$，故 (3) 由 117 的同时不可分性得到。

若 $Y\subseteq\rho$ 还是 club，$e[Y]$ 在 $\rho$ 共尾，故 $\rho\in e(Y)$。由 (3)，上述整批共同基数都在 $e(Y)$。原来 $D_e$ 的每个切点 $\tau$ 本身就是实际基数，因为可用 $\rho$ 以下全体基数组成的 club 检验，所以 $C_\tau^\rho=\tau$。对于属于低模型并的检验，(3) 把这些切点扩展到了给出的全体共同基数。

不能将 (3) 的 Y 任意化。取实际可数共尾点的集合，沿 e 变成 $\theta$ 下实际可数共尾点的集合。在 $C_0^\rho=\rho$ 和 $C_\omega^\rho$ 上的结果已经不同，后一序数因共同基数枚举的连续性而可数共尾。
