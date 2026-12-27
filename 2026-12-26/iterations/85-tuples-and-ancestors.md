# 有序根列等价于单张祖先图

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

设 $Y=V_\mu$ 满足 ZFC，$X=V_{\mu+1}$，采用 [57](57-i1-bounded-ultrapower.md) 的其余假设。所有低图均为临界列共尾的 I1 低图，低图在 $X$ 上的作用写成正延拓或按上下文省略正号。记 $h_0=h$，$h_{j+1}=h_j\cdot h_j$，$h^m$ 为普通复合幂。

**定理。** 固定 $k$ 和 $n\ge1$。下列两族之间有双射。

* 低图 $h$ 满足 $h_n=k$。
* 有序元组 $s=(x_0,\ldots,x_{n-1})$，其中 $x_i\cdot x_i=k$，且 $i<j$ 时 $\operatorname{crit}x_i<\operatorname{crit}x_j$、$x_i\in\operatorname{ran}x_j^+$。

对应关系满足

$$
 \begin{gathered}
      p_s=x_0\circ\cdots\circ x_{n-1}=h^n,\qquad
              p_s^+(h)=k,\qquad
       x_i=h_{i+1}^{\,n-i-1}(h_i),\\
       \operatorname{crit} x_i=h^i(\operatorname{crit}h),\qquad
      B(p_s)=\bigcap_{i<n}B(x_i)=\bigcap_{i<n}B(h_i).
 \end{gathered}                                                     \tag{1}
$$

## 1. 从元组取单张图

若 $a\in\operatorname{ran}b^+$，则该值域对 $a^+$ 的求值和存在时的唯一原像封闭，因它在 $X$ 中初等。于是

$$
                   \operatorname{ran}(a\circ b)^+
                     =\operatorname{ran}a^+\cap\operatorname{ran}b^+ .
$$

在元组上归纳，较早的图属于每个较晚的值域，故

$$
                        \operatorname{ran}p_s^+
                           =\bigcap_{i<n}\operatorname{ran}x_i^+ .
$$

每个值域都包含 $k$，故存在唯一 $h\in X$ 使 $p_s^+(h)=k$。低图及临界列共尾的条件可直接反映，正延拓在 $X$ 上初等的条件对每个公式分别反映，故 $h$ 也是所要求的低图。

由 [83 式 (4)](83-product-domination.md)，$p_s^+(p_s)=k^n$。但 $p_s^+(h^n)=k^n$，由单射性 $p_s=h^n$。所以 $k=p_s^+(h)=h_n$。另有 $p_s^+(x_i)=k_{i+1}^{n-i-1}(k_i)$，同样取唯一原像得 (1) 的元组公式。

## 2. 从单张图得到元组

设 $h_n=k$，按 (1) 令 $x_i=h_{i+1}^{n-i-1}(h_i)$。因为 $\operatorname{crit} h_{i+1}>\operatorname{crit} h_i$，每个 $x_i$ 的临界点就是 $h^i(\operatorname{crit}h)$。应用平方等于 $h_{i+1}^{n-i-1}(h_{i+1})=k$。

也可按长度归纳。已有长度 $m$ 的 $h_m$ 根组时，将其中每项 $x$ 换为 $h_m\cdot x$，再在右端加 $h_m$，得到长度 $m+1$ 的 $h_{m+1}$ 根组。此规则与 (1) 一致，因为对 $i<m$，

$$
            h_m\circ h_{i+1}^{m-i-1}
                       =h_{i+1}^{m-i}.
$$

原有值域所属沿 $h_m^+$ 保持，每张新旧项都落在末项 $h_m$ 的值域内。普通复合从 $h^m$ 变成 $h_m\circ h^m=h^{m+1}$。这也验证了反向构造。底集的两个交公式分别由 83 和 57 得到。

## 3. 长度和序数

对同一个 $k$ 的两个有序元组 $s,t$，若

$$
                         B(p_s)\subseteq B(p_t),
$$

则 $|s|\ge |t|$，且等号只在 $s=t$ 时成立。因为 [84 式 (2)](84-two-base-recovery.md) 给 $p_s\ge p_t$ 在 $\mu$ 以下序数上逐点成立。取 $\lambda=\operatorname{crit}k$，两个像分别是 $k^{|s|}(\lambda)$、$k^{|t|}(\lambda)$，故有长度结论。等长时用 [82](82-square-root-rigidity.md) 比较它们的共同应用平方 $k^{|s|}$，再用 (1) 恢复整个元组。

顺序上，删去元组最小项对应于将 $h$ 换为 $h_1$。在原元组之前还能插入一个新根，恰当 $h$ 自己有一张 I1 平方根。若存在这样的 $z$，由 $z_1=h$ 对长度 $n+1$ 用 (1) 即可；反向用刚才的删除。特别一个元组若能反复向左添加，每次临界点都严格下降。
