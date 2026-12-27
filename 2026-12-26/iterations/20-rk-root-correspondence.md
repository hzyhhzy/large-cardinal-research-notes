# 有限支撑的平方根与 Fubini 幂的自投影

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [17](17-ordinal-root-test.md)、[19](19-coding-and-comparable-roots.md)、[25](../main/25-mixed-ultrapowers.md) 和 [28](../main/28-finite-support.md)。设 $r>0$ 有限，$F=[0,r)$，$O=O_F$，$Y=V_{\lambda_*}^P$，$H_*=L_\Theta(X_*)^P$。平方根指 $H_*$ 上低图在 $X_*$ 的真提升 $w$ 满足 $w\cdot w=k$。点号为应用。

**结论。** 在 $N=M[J]$ 考虑由原见证 $J$ 导出的种子测度 $\mu_J$。每个满足

$$
                 f_*(\mu_J^{\otimes r})=\mu_J
                 \tag{1}
$$

的 $f:X^r\to X$ 的模 $\mu_J^{\otimes r}$ 等价类都给出 $O$ 内一张平方根。不同的类给出不同的根，坐标投影给出 $v_i$，$i<r$。这里的对应是通过 $H_r$ 的初等性对**存在性和有限重数**作转移，精确双射见下文，须把 (1) 的空间和测度也搬到 $O$ 去。

若 $V_\lambda\models V=\mathrm{HOD}$，$O$ 中的每一张根都这样来自搬运后的投影。因此在此附加条件下，$O$ 中恰有这 $r$ 张根，当且仅当 (1) 的解全都模测度等于某个坐标。对任何大小为 $r$ 的其他有限支撑也有这等价。

## 1. 有限积的种子

在 $O$ 中写 $b_i=b_{r,i}=H_r(J_i)$，$0\le i\le r$，其中 $b=b_0$，$b_r=k$，$a_i=b_i|Y$，$a=a_0$。同样用字母表示 $H_*$ 上的图和在 $P$ 上的适当延拓。令 $\mu=\mu_b=H_r(\mu_J)$。由 28，

$$
 O=P[b],\qquad b_i\cdot b_i=b_{i+1},\qquad
               b_{r,r-1}\cdot b_{r,i}=b_{r-1,i}\quad(i<r).
$$

依次用 $b_0,b_1,\ldots,b_{r-1}$ 作扩展超幂，得

$$
      Q:O\to G,\qquad Q(b)=k,\qquad
      g=Q|P=b_{r-1}\circ\cdots\circ b_0 .
$$

在 $H_*$ 上有 $g=g_F=v_0\circ\cdots\circ v_{r-1}$。事实上把最左边的 $b_{r,r-1}=v_{r-1}$ 用上式的应用关系移到最右端，其余各项变成前行 $b_{r-1,i}$，归纳即可。也有 $g=b^{\circ r}$，由 $b_{i+1}\circ b_i=b_i\circ b_i$ 归纳。

第 $i$ 步的种子 $a_i$ 在终点的像为

$$
        b_{r-1}\circ\cdots\circ b_{i+1}(a_i)=x_i.
$$

这是因为 $a_i=I_r(i_i)$，其中 $i_i=J_i|V_\lambda$，且 $b_{r,j}\circ I_r=I_r\circ J_j$ 在有关层上成立。逐项即得 $I_{i+1}(i_i)$。

因此 $\bar x=(x_0,\ldots,x_{r-1})$ 在 $Q$ 下导出的测度正是 $\mu^{\otimes r}$，最左边为最外层量词。确实，第 $i$ 步使用的测度是最初 $\mu$ 在此前各步下的像。在判断 $\bar x\in Q(A)$ 时，先对最后的种子应用一次 Łoś，就在前一步得到对最后变量的测度量词，再逆序继续。这一计算在 $O$ 中进行，不需要 $\mu\in P$。

$G$ 中任一元素由 $Q$ 的值域和 $\bar x$ 生成。把最后一步的代表函数再表示为前面各步的函数值，逐步合并求值即可。因此每个 $y\in X_*$ 都有

$$
               y=g(f)(\bar x),\qquad f:X_*^r\to X_* .
               \tag{2}
$$

代表函数先在 $O$ 中取，对坏输入改为常值，再利用 $O$ 与 $P$ 对 $X_*$ 子集的一致性，知 $f\in P$。两代表给出同一 $y$ 等价于模 $\mu^{\otimes r}$ 相等。

## 2. 从投影到根

由 (2)，搬运后的 (1) 等价于

$$
        \forall A\in\mathcal P^P(X_*)\quad
                   y\in g(A)\ \longleftrightarrow\ a\in b(A).
                   \tag{3}
$$

故有标准的超幂因子映射

$$
       h:P\longrightarrow P,\qquad h(b(t)(a))=g(t)(y).
$$

这里 $b$ 是适当超幂，所有元素都有所示代表。由 (3) 对等式、隶属和各个公式的真值集合应用 Łoś，得到良定义及初等性。它在 $O$ 内可定义，满足

$$
         h\circ b=g,\qquad h(a)=y,\qquad h(\Theta)=\Theta,\qquad
         h(X_*)=X_*.
$$

取

$$
         w=h\cdot b=\bigcup_{\gamma<\Theta}h(b|L_\gamma(X_*)^P).
$$

这是 $H_*$ 的初等自映射。逐公式把 $H_*$ 满足关系对有界图中各元组的保持性沿 $h$ 搬运，且 $h[\Theta]$ 共尾即可。其低图为 $h(a)=y$，临界点为 $h(\operatorname{crit}(b))$，后者被 $w$ 送到 $g(\operatorname{crit}(b))=\lambda$。后续临界列共尾于 $\lambda_*$，因为原临界列共尾且 $h$ 保持其可数上确界。每一有界限制在 $P$ 中。

又 $w\circ h=h\circ b=g$ 在 $H_*$ 上成立，故

$$
                 w(y)=g(a)=i_* .
$$

右端使用 $Q(b)=k$。由 [26 §1](../main/26-independent-roots.md) 的低图唯一性，$w\cdot w=k$。这样每一个投影等价类都产生不同的真根，坐标对应 $x_i$ 的提升 $v_i$。这一方向没有使用额外的低秩 HOD 假设。

## 3. 逆方向

现设 $V_\lambda\models V=\mathrm{HOD}$，故 $Y$ 也满足同样的句子。若 $w\in O$ 是根，低图为 $y$，则由 17、19 得

$$
             g[\Theta]\subseteq w[\Theta],\qquad
             g[Y]\subseteq w[Y].
$$

第二式给出 $d=(w|Y)^{-1}\circ(g|Y)$，其图在 $P$ 中。对 $z\in X_*$ 取 $d^+(z)=\bigcup_{\alpha<\lambda_*}d(z\cap V_\alpha^P)$。每个嵌入都在 $\lambda_*$ 上共尾，所以 $w(d^+(z))=g(z)$。于是 $g[X_*]\subseteq w[X_*]$。由 $H_*$ 的有限序数及 $X_*$ 参数编码，$g[H_*]\subseteq w[H_*]$。这里不要求 $H_*$ 自身满足 $V=\mathrm{HOD}$。

定义 $h=w^{-1}\circ g:H_*\to H_*$。它是初等的。由 $w(y)=i_*=g(a)$ 有 $h(a)=y$。又 $g\circ b=k\circ g$，因为 $Q(b)=k$，而 $k$ 与 $w$ 在 $w[H_*]$ 上相等。因此

$$
              w\circ h\circ b=g\circ b=k\circ g=w\circ g ,
              \qquad h\circ b=g .
$$

对 $a\in b(A)$ 应用 $h$，得到 (3)。由 (2) 便得到产生此根的唯一投影等价类。

## 4. 搬运与范围

在 $O$ 中 (3) 的所有种子与 $f_*(\mu^{\otimes r})=\mu$ 的所有等价类一一对应。前两节给出这些等价类到真根的单射，加上第 3 节假设就得双射。将“存在一个不等于任何坐标的等价类”沿 $H_r:N\to O$ 双向搬运，就得到文首关于 $\mu_J$ 的陈述。对 $N$ 中实际给出的代表 $f$，可用 $I_r(f)$ 作为 $O$ 中的代表，因 $N$ 中的 $X^r\to X$ 函数都属于 $M$。并未主张 $I_r$ 逐项满射到全部代表。

固定任意 $E\subset\omega$，$|E|=r$。取有限次 [26 §3](../main/26-independent-roots.md) 的删项映射的复合把 $F$ 送到 $E$，其作用保持 $X_*,k$，把 $O_F$ 送到 $O_E$ 的定义。故 $O_F$ 中存在这 $r$ 张之外的根，当且仅当 $O_E$ 中也存在。

问题由此集中到 (1)。不宜直接断言任意可数完备超滤子的 Fubini 幂都只有坐标解。例如若测度本身是两个非主测度的 Fubini 积，则两个独立有序样点的第一和末一坐标可以拼成同分布的新点。还需要使用这里种子测度的特殊性质。
