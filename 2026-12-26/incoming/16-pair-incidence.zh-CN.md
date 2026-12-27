# 16　只匹配两点的三张入射图，恰好恢复首个幂集上的方程

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

背景为 ZF。以下等价刻画不预设测度、图的选择函数或上端的初等作用。上端高度甚至可以是可数共尾的。[首跳族第 13 稿](../stronger-ranks/13-unbounded-jumps-to-samples.md) 第三节的种子证明给出一个方向，但只看切点的有限分布还没有足够信息作逆推。这里把有限分布换成任意两点的共同原像要求。

## 1　两种条件

令 $\theta<\Theta$ 为大于 $\omega$ 的极限序数，$S\subseteq(\theta,\Theta)$ 是由极限序数组成的共尾集。称 $A\subseteq V_\theta$ 为着色。下面的两种条件等价。

**首跳族。** 有一族 $K$ 的成员都是 $V_\Theta$ 的初等自图，临界点均为 $\theta$，$\{i(\theta):i\in K\}=S$，且

$$
 i(\theta)<k(\theta)\quad\Longrightarrow\quad
       \forall A\subseteq V_\theta\quad i(k(A))=k(A).
 \tag{1}
$$

**两点入射匹配。** 对每个 $s\in S$ 给一批非空的总关系 $T\subseteq V_\Theta\times V_\Theta$。每个这样的 T 都含 $(\theta,s)$、全部 $(\xi,\xi)$ 对 $\xi<\theta$，以及 $(d,d)$ 对 $d\in S$ 且 $s<d$。不要求 T 是函数。另在指标 $\theta$ 只用恒等关系。

取 $\theta\le s<t$ 两个指标，在 t 处和 s 处各取一个允许的关系。对任意两条经过它们的路

$$
       x\longmapsto x'\longmapsto x'',\qquad
       y\longmapsto y'\longmapsto y''
$$

和任意着色 A，要求存在 $d\in S$ 大于 t，及三张入射图 $e,f,g$。每张图 $p$ 都是从某个 $V_{\sigma_p}$ 到 $V_d$ 的初等映射，$\sigma_p<\theta$ 是极限序数，且对某个 $\rho_p<\sigma_p$ 有

$$
                  p(\rho_p)=\theta,\qquad
                  p(A\cap V_{\rho_p})=A.
 \tag{2}
$$

原像匹配要求为

$$
 \begin{split}
  f(u)=x,\quad f(v)=y,&\qquad e(u)=x',\quad e(v)=y',\\
  g(w)=x,\quad g(z)=y,&\qquad e(w)=x'',\quad e(z)=y''.
 \end{split}
 \tag{3}
$$

各行的原像都存在于该行两张图的源中。两行共用同一张 e。不要求两行原像相同，亦不要求三张图同源。量词中的各批关系可等价地写成一个带指标的集合，不作逐指标的代表选择。

## 2　从匹配恢复自图

首先取 $s=\theta$。若 $x=y$，由 f 的单射性得 $u=v$，故 $x'=y'$。于是每个 T 是函数，记作 h。同理可见 h 单射。对每个固定的二元有界公式 $\psi$，

$$
        \psi(x,y)\quad\Longleftrightarrow\quad\psi(h(x),h(y)).
 \tag{4}
$$

确实，先在 $V_d$ 用 f 拉回至源，借两个传递源之间有界公式的绝对性，沿 e 送回。有限元组也适用。先把元组作为单个点，对它和每个坐标用 (4)，利用固定长度的有序元组编码及坐标关系均可用有界公式检验，便知 h 保持这种编码，再对编码检验公式。

还有一个不容略去的秩计算。对 $x=\xi$ 为序数、$y=V_\xi$ 使用第一行。此时 $u$ 是序数且 $v=V_u$，因 f 的源是完整的秩段，目标是极限秩段。同样沿 e 得

$$
                       h(V_\xi)=V_{h(\xi)}.
 \tag{5}
$$

将任意公式的量词相对化到给定的 $V_\xi$ 就成为有界公式。由 (4)、(5) 得

$$
                  h|V_\xi:V_\xi\prec V_{h(\xi)}
                   \qquad(\xi<\Theta).
 \tag{6}
$$

特别地，h 逐点固定 $V_\theta$，这也可由固定 $\theta$ 以下序数和 (5) 按秩归纳直接看出。对任意 $t\in S$ 用 t 处的图，(6) 给出 $V_\theta\prec V_t$。若 $a<b$ 属于 S，则 a 处的图限制到 $V_b$ 是初等自图，送 $V_\theta$ 到 $V_a$。在 $V_b$ 内将 $V_\theta\prec V_b$ 的每一条相对化公式逐条搬运，得到 $V_a\prec V_b$。所以这些秩段构成初等链，并为 $V_\Theta$。每个 h 在足够靠后的链成员上都是初等自图，由初等链定理得 h 在 $V_\Theta$ 上初等。

这里没有从任意奇异高度上的有界公式保持直接断言全初等性。完整的源和稍后固定的秩段分别用于 (5) 和初等链论证。

## 3　为何第二行要共用 e

取 $i,k$ 分别为 s、t 处的图，$\theta<s<t$。对 $x=V_\theta$、$y=A$ 用 (3)。因 $i(t)=t$，

$$
                    x'=V_t=x''.
$$

故 $u=w$。另一方面，$u=V_{\rho_f}$、$w=V_{\rho_g}$，从而 $\rho_f=\rho_g$。由 (2) 和单射性，

$$
                    v=A\cap V_{\rho_f}=A\cap V_{\rho_g}=z .
$$

最后 $k(A)=e(v)=e(z)=i(k(A))$。这就恢复了 (1)。第二行只在这类输入上用到。单步匹配恢复初等作用，双步共用一张 e 才比较到同一个高处对象。

## 4　从首跳族得到所有匹配

先核对上端高度。给定 K，任一 $i\in K$ 逐点固定 $V_\theta$。它把 $V_\theta$ 送到 $V_{i(\theta)}$，所以 $V_\theta\prec V_{i(\theta)}$。由 (1) 对 $A=V_\theta$，每个 i 固定后续切点。第二节的初等链论证仍适用。临界点 $\theta$ 封闭，因若有低秩域上的共尾函数，其域和全部值逐点固定，搬运后不可能仍然共尾。同理各 $d\in S$ 封闭。于是 $V_\theta\models\mathrm{ZF}$，故 $V_\Theta\models\mathrm{ZF}$。不要求 $\Theta$ 外部封闭。下列计算只用有界图和足够靠后的切点。

在每个 t 处用 K 中所有首跳为 t 的图。固定 $s<t$、$k(\theta)=t$、$i(\theta)=s$，若 $s=\theta$ 用 $i=\mathrm{id}$。任取 $d\in S$ 大于 t 并使 $x,y\in V_d$，则两个变换 $k,i\circ k$ 都保持 $V_d$ 这一秩段。

取 [第 13 稿第一、三节](../stronger-ranks/13-unbounded-jumps-to-samples.md) 的低图 $q:V_\theta\prec V_\theta$，保持 A 作谓词。取 $l\in K$ 使 $b=l(\theta)>d+\omega$，令

$$
        J=l\circ l(q):V_b\prec V_{l(b)},\qquad
        W=\{D\subseteq\mathcal P(V_d):J[V_d]\in J(D)\}.
$$

所引计算在当前高度也适用。第一节界函数只需两个首跳与它们上方有限个 $\omega$ 区块。第三节的测度、标签及检验关系都在 $V_b$ 内，取 b 足够大即可。W 几乎每个样本 M 是一张满足 (2) 的图的像。也可直接在种子上看，$J[V_d]$ 的逆坍缩是 $J|V_d$，其源高 $d<J(\theta)$，且 $J(A)\cap V_\theta=A$，故搬运后的 (2) 成立。

对任意 $R\subseteq V_\theta^2$，用通常的有序对编码。记

$$
 \Lambda_W(R)=\{(a,c)\in V_d^2:
     \{M:a,c\in M,\ (c_M(a),c_M(c))\in R\}\in W\}.
$$

种子的坍缩把 $J(a),J(c)$ 送回 $a,c$，故

$$
 \Lambda_W(R)=J(R)\cap V_d^2
             =l(q^+(R))\cap V_d^2.
 \tag{7}
$$

第二式是所引第 13 稿的 (2)。因 $q^+(R)\subseteq V_\theta$，且 k 和 i 都固定 d，(1) 说明两图各自固定 $\Lambda_W(R)$。因此 $(x,y)$、$(x',y')$、$(x'',y'')$ 的双标签在同一 W 下分布相同。这是对任意两点的陈述，包括非序数点。

取 R 为 $(x,y)$ 在所有合格样本中的双标签值域，合格意为该样本是满足 (2) 的图的像且包含 $x,y$。原分布把 R 赋值一。故可取同一个合格样本 M，使后两对的双标签都落在 R 中。以 M 的逆坍缩作 e，从 R 的定义各找一次见证作 f、g，即得 (3)。取有限次交不涉及任何无限选择。

## 5　附加结论和范围

从首跳族出发，d 可任取足够靠后的切点，(2) 还可加入 [任意秩取样](../principles/04-arbitrary-ranks.md) 的任意固定有限组大事件。可将双点换成任意有限元组，并对任意给定的有限多个较早图的复合共用一张 e。证明只将 (7) 换成相应元数。甚至给定长度小于 $\operatorname{crit}(q)$ 的复合图列表，也可同时要求每项的原像元组另有见证，借 W 的完备性即可。这里不选取一列见证图。

故即使最初只要求三图两点，仍能恢复全部上述加强形式。这个等价不在原有的切点分布上作逆推，也没有证明新条件相容。特别要区分所有有界 d 的抽样和在 $\mathcal P(V_\Theta)$ 上的一张总测度。若 $\Theta$ 是可数共尾，当前论证只在每个有界目标处构造后者的局部替代。
