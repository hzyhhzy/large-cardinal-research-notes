# 把最前面的连续满行挪到最后

> [分组索引与勘误](README.md) · [研究总览](../README.zh-CN.md)

> 后续核查已排除本版的无界输入证书，见[统一列举障碍及各版边界](listed-boundary.zh-CN.md)。以下保留原有的规则和条件推导，不再把相关背景理论视为相容性未定。

[程序](rim.py) · [五点核验](example_rim.py) · [前版 Prism](prism.zh-CN.md)

[Prism](prism.zh-CN.md) 中每一点只需保持它连到的各行箭头。现在把连续满行的初段整体放到最后，让每个这样的点还保持其余部分的所有箭头。这里挪动的只是看得见哪些行，画图与着色时的编号不变。这个改动可以在理论内一次给出前版的传递集合模型。

## 1. 有限条件

沿用 Prism 的 $b,Y,Z,E,d,f$。对 $a\in Y$，记第 $a$ 行首个不原地踏步的点为 $u_a$。改两处。

* 第 $a$ 点能看见的行是

  $$
  S_a=
  \begin{cases}
  E[a]\cup[b,m),&a<b,\\
  E[a]\setminus[0,b),&a\ge b.
  \end{cases}
  $$

  故局部表的起始额外位为 $x\in S_a$ 且 $f[x,y]=z$。
* $c=u_a$ 仍须存在，$a<c$ 且 $d[c]\le d[a]+1$。对每个 $x\in E[c]$，要求 $E[x]=E[c]\cap[0,x)$。这比满行要求弱。仅在 $h\in S_a\cap Y$ 且 $h<c$ 时，要求 $u_h<c$ 和 $f[h,x]<c$ 对所有 $x\in Y\cap[0,c)$ 成立。

其余完全沿用。第一项恰为 5。取 $A_0=\{0,2\}$，$A_1=A_2=[0,5)$，

$$
E=(\varnothing,\{0\},\{0,1\},\{0\},\{0,1,2\}),
$$

$f[a,x]=x$，但 $f[0,1]=f[2,3]=5$。见核验脚本。反向 $b\ge2$，在至多四点时只能有 $b=2$，但第 0 轮全选行必为包含 $0,1,2$ 的满行 3，矛盾。

## 2. 一次跨越整段

将 [Prism 第 1 节](prism.zh-CN.md) 的理论 $T_{\mathrm{Ord}}$ 添入整个按自然数索引的族 $K=(k_i:i\in\omega)$，分离和替代都允许 $J,K$。每个 $k_i$ 初等地保持全体 $J$ 和 $K_{<i}$ 的语言。记 $\nu_i=\operatorname{crit}(k_i)$，要求

$$
\begin{aligned}
h<i&\ \Longrightarrow\ \nu_h<\nu_i,\quad k_h[\nu_i]\subseteq\nu_i,\\
\alpha<\nu_i&\ \Longrightarrow\ \kappa_\alpha<\nu_i,\quad j_\alpha[\nu_i]\subseteq\nu_i.
\end{aligned}
$$

用 $T_{\mathrm{Ord}+\omega}$ 记此处定义的理论。它要求真正的两个类谓词，整个 $i\in\omega$ 在其内部量化。类的全称初等性仍用一阶模式。$T_{\mathrm{Ord}+i}$ 相应只保留 $i$ 以前的第二族。特别地，$T_{\mathrm{Ord}+0}=T_{\mathrm{Ord}}$。

这套理论证明

$$
(V_{\nu_i},\in,J\restriction V_{\nu_i},K_{<i}\restriction V_{\nu_i})
\models T_{\mathrm{Ord}+i}\qquad (i\in\omega).
$$

的确，$\nu_i$ 是封闭高度，所有 $\alpha<\nu_i$ 的 $j_\alpha$ 和所有 $h<i$ 的 $k_h$ 都将 $V_{\nu_i}$ 送回其中。验证各图对内部每个公式码的初等性，逐字应用 [Prism 第 6 节](prism.zh-CN.md) 的反射证明，各图可使用自己保留的先前整组谓词。对于较早的 $k_h$，其中包括全体 $J$。取 $i=0$ 就得到整个前版理论的传递集合模型，故能在内部统一给出 Prism 的所有有限证书。

## 3. 对应证明

记 Rim 的最小图长为 $D(n)$。有

$$
D\text{ 处处有定义}\quad\Longleftrightarrow\quad
T_{\mathrm{Ord}+\omega}\text{ 对具体停机断言可靠}.
$$

只要有无界多个输入有解，就有全部输入有解，且 $D$ 最终严格超过 Prism 的最小图长。无条件停机和一致性均未证明。

正向取样时，按[前版第 3 节](prism.zh-CN.md)做以下修改。在全宇宙中令

$$
F(a,x)=
\begin{cases}
k_a(x),&a\in\omega,\\
j_{\operatorname{rank}(a)}(x),&a\notin\omega.
\end{cases}
$$

样本编号低于 $b$ 的点恰好是所选自然数。若 $a\in\omega$，其局部表使用的箭头由 $J,K_{<a}$ 定义。若 $a\notin\omega$，局部表只用非自然数 $h\in a$ 的箭头，故由 $J_{<\operatorname{rank}(a)}$ 和固定参数 $a$ 定义。每个给定的有限层都保持所需初等性。

每个新顶点的秩取足够大的后继序数。若同秩样本中有一个不可数极限序数本身，优先把该序数排在这一秩最前。其余秩仍优先规范点 $V_\xi$，故不影响作为顶点的 $V_{\theta_i}$。优先中点也用这一次序。形成 $A_{s+1}$ 时，对每个 $a\in A_s$ 添入相应的临界序数本身。临界序数大于 $a$ 的秩，且在自己的秩上排第一，故恰为首个移动点 $c$。它的成员在样本中都是序数，满足第 1 节的行等式。如果 $h<c$，则其秩严格小于临界点。对可见的 $h$ 用理论中的对应界，所需 $u_h<c$ 及像界即成立。其余取样、年龄界和各项核验不变。

反向用 [Prism 第 4 至 5 节](prism.zh-CN.md) 恢复 $W\models\mathsf{ZF}(F)$。每个 $c=u_a$ 都在 $W$ 内，行等式使之为传递且被成员关系线序的集合，故为序数。所有成员都排在它之前而不动，它本身移动，因此它恰是第 $a$ 行自图的临界序数。在 $W$ 中定义

$$
j_\alpha(x)=F(\omega+\alpha,x),\qquad k_i(x)=F(i,x).
$$

对任一序数 $\alpha$，$\omega+\alpha$ 的可见行恰是 $\omega+\beta$，其中 $\beta<\alpha$。对任一 $i\in\omega$，可见行是全部非自然数与 $i$ 以前的自然数。局部表上的三元关系便能定义所需全部较早图族，因而给出两种初等性。

对 $a=\omega+\alpha$，$c>a$ 的编号关系也是序数关系，因两个序数的成员关系已经决定其编号顺序。故 $\kappa_\alpha>\alpha$。若 $a=i\in\omega$，取任意 $\beta<\nu_i$，则 $\omega+\beta<\nu_i$，因为 $\nu_i$ 为不可数基数。故对应的行 $h=\omega+\beta$ 确实在 $c$ 之前。对所有 $\xi<c$ 的序数，都可使用 $f[h,\xi]<c$，由于像仍为序数，编号界给出真正的序数界。初始段内及其他情形的像界同理。这一步改用临界序数本身，可以直接覆盖其下每个序数，避免从一般传递集的秩误推它含有所有较小序数。

至此 $W$ 满足全部所需公理。按 [Vault 第 7 节](vault.zh-CN.md) 的有限停机记录回读得到可靠性等价和最终支配。
