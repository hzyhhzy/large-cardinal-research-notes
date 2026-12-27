# 09　同一坐标的相容提升与任意高的因子

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇给出 [08](08-directed-factors.zh-CN.md) 的另一种加强。这里得到的是一个正规测度上的共同提升。不同坐标值之间还有能保持任意指定谓词的高处初等图。证明不需要选择代表，也不使用外部关于滤完备性的定理。

工作于 ZF。本文的候选条件 $Q_{\rm fac}$ 满足

$$
           R\ \Longrightarrow\ Q_{\rm fac}\ \Longrightarrow\ Q,
        \qquad D_{01}\ \Longrightarrow\
          \text{平稳多较低的 }Q_{\rm fac}.
$$

这里的 R、$D_{01}$ 见 [07](07-regressive-cover.zh-CN.md)。未建立相容性或严格强弱关系。

## 1　条件

用 $\theta,\gamma,A,H,E(A,H)$ 表示 [07 第 1 节](07-regressive-cover.zh-CN.md) 的数据。称闭高度 $\Theta$ 满足总 Reinhardt 条件，若对每个 $B\subseteq V_\Theta$ 都有一个 $\kappa<\Theta$，使得在保持 B 作谓词的 $V_\Theta$ 初等自图中，临界点为 $\kappa$ 的图可把 $\kappa$ 送到 $\Theta$ 中任意高处。

给定 $\theta<\Theta<\gamma$ 和 $B\subseteq V_\Theta$，记

$$
             (\alpha,r)\longrightarrow_B(\nu,s)
$$

表示 $\theta<\alpha<\nu<\Theta$ 且 $r,s\in V_\Theta$，并对每个足够高的极限 $\Delta<\Theta$ 存在 $\Delta'<\Theta$ 和初等图

$$
 h:(V_\Delta,\in,B\cap V_\Delta)
          \longrightarrow (V_{\Delta'},\in,B\cap V_{\Delta'}),
 \quad \operatorname{crit}(h)=\alpha,\quad h(\alpha)=\nu,\quad h(r)=s.
 \tag{1}
$$

为简化量词，这里把“足够高”固定为 $\Delta$ 严格超过两处高度和两项参数的秩的最大值再加 $\omega$。要求 $\Delta'$ 为极限。所有这些条件均可在带 B 的 $V_\Theta$ 中一阶表述。下文将用到的 r 都是源秩低于 $\theta$ 的图，因此 $h(r)=s$ 等价于 $h\circ r=s$。

定义 $Q_{\rm fac}(\theta,\gamma)$。要求 Q，并且对每个 $A,H$，每个 $1\le\delta<\theta$，每个在 $(\theta,\gamma)$ 中满足总 Reinhardt 条件的 $\Theta$ 和每个 $B\subseteq V_\Theta$，有以下数据。

* $\beta,\rho,\sigma,x$ 固定，$\delta<\beta<\rho<\rho+\delta<x< x+\delta<\sigma<\theta$。$\Omega\in(\theta+\delta,\Theta)$ 是闭高度，U 是 $\Omega$ 上的正规非主 $\Omega$ 完备超滤。
* 有一张初等图 $q:V_{x+\delta}\to V_{\Omega+\delta}$，$q(x)=\Omega$。有一个 U 大集 $S\subseteq(\theta+\delta,\Omega)$，其成员均是闭高度。
* 对每个 $\alpha\in S$ 有一族非空的图 $K_\alpha\subseteq E(A,H)$。每个 $e\in K_\alpha$ 的临界点为 $\beta$，源为 $V_\sigma$，$e(\rho)=\theta$，$e(x)=\alpha$。记 $r_e=e|V_{x+\delta}$。要求

$$
    (\alpha,r_e)\longrightarrow_B(\Omega,q).
 \tag{2}
$$

* 若 $\alpha<\nu$ 都在 S 中，$e\in K_\alpha$、$f\in K_\nu$，则

$$
                       (\alpha,r_e)\longrightarrow_B(\nu,r_f).
 \tag{3}
$$

这里同一 $K_\nu$ 要同时承接全部更早的族。未要求选择任何 $e_\alpha$ 或提升图 h，也未要求不同三元组间的见证自动交换。

**两个自动结论。** 这些 e 全部在 $V_x$ 上相同，且对每个 $X\subseteq V_x$ 有

$$
                        e(X)=q(X)\cap V_\alpha .
 \tag{4}
$$

事实上在 (2) 中 $h$ 逐点固定 $V_\alpha$，且 $h(e(X))=q(X)$。因此对 $z\in V_\alpha$ 可直接检验成员关系。对 $X\in V_x$ 则 $h(e(X))=e(X)$。在此以上的 $\delta$ 层，(1) 仍是完整的初等因子，不把 (4) 错用到任意高次幂集上。所有 e 的 $D_e$ 也一样，因为 $\rho<x$ 且源高度相同。

## 2　R 推出这整套条件

由 Q 已知 $V_\theta\prec V_\gamma$，见 [共同目标](../cross-checks/incoming/02-club-cuts.zh-CN.md)。Q 限制到首个幂集给出 [交叉核查  01 第 4 节](../cross-checks/incoming/01-incoming.zh-CN.md) 的 $I_1$。故 $V_\theta$ 内有无界多总 Reinhardt 高度。由初等性，$V_\gamma$ 内也有无界多这种高度。对 $\Theta<\gamma$，固定高度的全体谓词和自图都能在 $V_\gamma$ 内检验，这一断言绝对。因此上述对 $\Theta$ 的要求并非空的。

固定全部输入。取任一比 $\theta+\delta$ 大且低于 $\Theta$ 的预定界，加入 B 作单点标记。由总 Reinhardt 条件，有保持 B 的初等自图

$$
                      j:V_\Theta\to V_\Theta
$$

其临界点 $\Omega$ 超过该界。若给定标记不低于共同临界点，就不能在固定它时把临界点送过它，故标记确实给出下界。临界点 $\Omega$ 是闭高度。若有低秩域共尾映射，沿 j 搬运后定义域和每一函数值都固定，矛盾。取 $U=\{X\subseteq\Omega:\Omega\in j(X)\}$。这是正规非主 $\Omega$ 完备超滤，且含所有 club。

对每个 $\alpha\in(\theta+\delta,\Omega)$ 令 $Z_\alpha$ 为下列所有记录

$$
       (\beta,\rho,\sigma,x,r),\qquad
       e\in E(A,H),\quad \operatorname{crit}(e)=\beta>\delta,\quad
       e:V_\sigma\to V_\gamma,\quad e(\rho)=\theta,\quad
       e(x)=\alpha,\quad r=e|V_{x+\delta}.
$$

之所以 $Z_\alpha$ 非空，是因为 R 可同时令 $\alpha$ 属于 e 的像，并提高临界点的下界。由 $\beta>\delta$，$e(\rho+\delta)=\theta+\delta<\alpha$，所以 $x>\rho+\delta$。又 $V_\gamma\models\mathrm{ZF}$，故 $x+\delta<\sigma$，$e(x+\delta)=\alpha+\delta$。于是 $r:V_{x+\delta}\to V_{\alpha+\delta}$ 初等。整张 Z 表在 $V_\Theta$ 内，每个 $Z_\alpha$ 甚至在 $V_\Omega$ 内，因为 $\alpha+\delta<\Omega$。原高处图 e 并不要求是 $V_\Theta$ 的元素。

在 $j(Z)_\Omega$ 中取一项 $(\beta,\rho,\sigma,x,q)$。前四项低于 $\theta$，q 是所需的初等图。对每个 $\alpha<\Omega$，用第一节的箭头定义

$$
 \mathcal H_\alpha=\{r:
       (\beta,\rho,\sigma,x,r)\in Z_\alpha,\
                     (\alpha,r)\longrightarrow_B(\Omega,q)\}.
$$

没有记录的高度取空集。由于在带 B 的 $V_\Theta$ 中定义，j 把整张表送到使用 $j(Z),j(\Omega),j(q)$ 的相应表。每个 $\mathcal H_\alpha$ 的秩小于 $\Omega$，故

$$
                 j(\mathcal H)_\alpha=\mathcal H_\alpha
                 \quad(\alpha<\Omega).
 \tag{5}
$$

而 $q\in j(\mathcal H)_\Omega$。确实，对任何所需的 $\Delta<\Theta$，取 $h=j|V_\Delta$ 作见证。它把 $\Omega$ 送到 $j(\Omega)$，把 q 送到 $j(q)$，且保持 B 的有界截段。这只用 j 在展开结构中的初等性及对有界秩满足关系的搬运。

把 $\mathcal H_\nu$ 再缩为

$$
 \mathcal J_\nu=\{s\in\mathcal H_\nu:
    (\forall\alpha<\nu)(\forall r\in\mathcal H_\alpha)\
                      (\alpha,r)\longrightarrow_B(\nu,s)\}.
$$

由 (5) 与 $\mathcal H_\alpha$ 的定义，有 $q\in j(\mathcal J)_\Omega$。故取
$S=\{\nu\in(\theta+\delta,\Omega):\nu\text{ 闭且 }\mathcal J_\nu\ne\varnothing\}$，
得到 $S\in U$。最后令 $K_\nu$ 为实现 $\mathcal J_\nu$ 任一记录的全部原图 e。非空性来自 $Z_\nu$ 的定义，(2)、(3) 分别由两次缩减给出。

这一证明在任意预定界之上均可选择 $\Omega$。多个可复合的 (1) 见证可按给定的有限顺序组合，且复合仍满足相应的首尾条件。若中间图需要更大的起始高度，就从一开始增大最初的 $\Delta$。

## 3　由 $D_{01}$ 在较低目标上实现同一条件

设 $D_{01}(\theta,\gamma)$。取任一外部 club $C\subseteq\theta$。存在一张 $g:V_\tau\to V_\gamma$，$g(\lambda)=\theta$，使 $\lambda\in C$ 且

$$
                           Q_{\rm fac}(\lambda,\tau).
 \tag{6}
$$

细节在这里很重要。族 $K_\alpha$ 本身由共尾图组成，未必能存成 $V_\gamma$ 的一个元素。要把整套条件往下搬，只需把它拆成以下两个左全关系，合并时加有限标签。

1. 对每个有效输入 $(A,H,\delta,\Theta,B)$，把第 2 节产生的低处数据作为可用输出。包括 $\beta,\rho,\sigma,x,\Omega,U,S,q$ 和全部 $\mathcal J_\alpha$，也可包括 (2)、(3) 在 $V_\Theta$ 内成立的检验。这些数据全是 $V_\gamma$ 的元素。
2. 对任一组这样的数据、$\alpha\in S$ 和 $r\in\mathcal J_\alpha$，把实现这条记录的任一完整原图 $e\in E(A,H)$ 作为可用输出。其图编码为 $V_\gamma$ 的子集。无效输入一律填默认值。

按 [07 第 4 节](07-regressive-cover.zh-CN.md) 同时加入 Q 的关系，并把 C 作为选 g 时的着色之一。$D_{01}$ 给出 g，从而有 $\lambda\in C$ 和 $Q(\lambda,\tau)$。对每个低处待测输入，沿 g 送到高处，第一条关系提供 $M_g^0$ 内的低秩数据。沿 g 拉回这些参数，所有关于高于 $\lambda$ 的有界秩 $\bar\Theta<\tau$ 及谓词 $\bar B$ 的初等性、正规测度及箭头条件都成立。它们只涉及有界的秩和集合量词。

对每个拉回的 $\bar r$，再用第二条关系得到 $e\in M_g^1$，即 $e=g^+(\bar e)$。由低于临界点的共同共尾度和 [02 第 1 节](02-countable-normality.zh-CN.md) 的谓词初等性，$\bar e$ 是低处对应的 Q 见证，具有正确的源高度、首跳资料及指定限制 $\bar r$。不必要求 g 固定所有这些源高度。一般得到 $g\circ\bar e=e\circ g$ 在适用域上成立，只有当 g 逐点固定该源时才简化成 [08](08-directed-factors.zh-CN.md) 中的完整因子等式。取所有低处实现图即得所需族，无须选择函数。这样证明 (6) 对所有低处输入同时成立。

特别地 $V_\theta$ 是 ZF 加无界多个 $Q_{\rm fac}$ 底高度的传递集合模型。由 [旧 08](../principles/08-indiscernible-cuts.md) 推出 $D_{01}$ 的结果，这同时是旧 08 的下界。不能据此把高处图族的任意选择或公理的相容性视为已经得到。
