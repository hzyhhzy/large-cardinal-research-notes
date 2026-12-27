# 非降无界高度列的初等比较和计数界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

接 [103](103-coherent-projections.md)。写 $W=V_{\lambda_*}^P$。本稿用的是从 $P=L(X_*)$ 开始的第二轮稀疏迭代，见 [71](71-shifted-measures.md) 和 [迭代 05](../iterations/05-sparse-iteration.md)。为免歧义，第二轮的子列模型在此写成

$$
      P[A]=G_\omega[(t_j^\omega:j\in A)]\subseteq P
                   \quad (A\subseteq\omega\text{ 无限}),
$$

按自然顺序取子列。写 $\Pi_A:P\to P[A]$ 为相应的稀疏初等映射。若 $a$ 是 $A$ 的递增枚举，

$$
 \Pi_A(\lambda_*)=\lambda_*,\quad
 \Pi_A(W)=W,\quad
 \Pi_A(\lambda_n)=\lambda_{a(n)},\quad
 \Pi_A(\vec t^\omega)=\vec t^\omega_A .
$$

这里 $P[A]$ 与 $P$ 在 $V_{\lambda_*}$ 一致，可直接用 [102 §3](102-height-normal-form.md) 在第二轮的常值零应用。所有图只需在外层定义，对其有界部分可用 $G$ 中的迭代和种子图。

对非降无界列 $\vec h$，令

$$
 c_i=i+h_i,\quad C(\vec h)=\{c_i:i<\omega\},\quad
 A(\vec h)=\omega\setminus C(\vec h),\qquad
 H(n)=|\{i:h_i\le n\}|.
$$

则 $A(\vec h)$ 的递增枚举是 $a(n)=n+H(n)$。这是把 $h_i$ 看成在 $c_i$ 以前的保留位置个数。用 $\vec h^{\,r}$ 表示从 $r$ 起重新编号的高度列，所以其计数函数为 $(H(n)-r)^+$，其中 $u^+=\max(u,0)$。

## 1　稀疏极限的种子表示

固定 $\vec h$。写 $a_j^0=k_j|W$ 为低图，即 71 的 $a_j$。对 $m<\omega$ 写

$$
 \begin{split}
 D_m&=k_{c_{m-1}}\circ\cdots\circ k_{c_0}:P\to P,\\
 b_i^m&=k_{c_{m-1}}\circ\cdots\circ k_{c_{i+1}}(a_{c_i}^0)
                            \qquad(i<m).
 \end{split}
$$

空积是恒等。每个 $P$ 中的对象都可写成 $D_m(f)(\vec b^{\,m})$，其中 $f\in P$ 是 $m$ 元函数，定义域取 $X_*^m$。这是因每个 $k_j$ 的纯映射都是由 $a_j^0$ 生成的适当超幂，迭代时把下一步用的函数本身先写成前面各步的求值，函数形状不合时补默认值即可。由 [75 §1 式 (3)](75-shared-coordinates.md) 的种子判据，对 $B\subseteq X_*^m$ 属于 $G$ 即属于 $P$，有

$$
             \vec b^{\,m}\in D_m(B)
                    \iff B\in U_{\vec h}[0,m).                    \tag{1}
$$

这里把末位截到 $c_{m-1}$，其余位置补成 75 的因子位置。高度恰为 $c_i-i=h_i$。

令

$$
 B_m=\omega\setminus\{c_i:i\ge m\},\qquad
 L_m=\Pi_{B_m}:P\longrightarrow P[A(\vec h)].
$$

由 iterate 05 §4，$L_{m+1}k_{c_m}=L_m$，且全部 $L_m$ 的值域之并是 $P[A(\vec h)]$。所以

$$
      b_i=L_m(b_i^m)\quad(m>i)
$$

与所用 $m$ 无关，$\operatorname{crit}(b_i)=\lambda_{c_i}$，后式因为较晚各步固定这个点。写 $T_{\vec h}=\Pi_{A(\vec h)}$，从 $L_mD_m=T_{\vec h}$ 得

$$
 \begin{split}
      P[A(\vec h)]
         &=\{T_{\vec h}(f)(b_0,\ldots,b_{m-1}):m<\omega,\ f\in P\},\\
      (b_0,\ldots,b_{m-1})\in T_{\vec h}(B)
         &\iff B\in U_{\vec h}[0,m).                               \tag{2}
 \end{split}
$$

函数的定义域照上取。此处只是每个有限前缀的判据，未把整列 $(b_i:i<\omega)$ 当作目标模型中的一个集合。

## 2　从有限投影取比较图

设 $\vec d,\vec e$ 均非降无界，且 $G[\vec u]$ 中有目标泛型 $\vec v$，分别对应这两列高度。取 103 的 $r,s,(F_j)$，令

$$
    \vec h=\vec d^{\,r},\qquad \vec g=\vec e^{\,s}.
$$

则有初等映射

$$
 \boxed{\quad R:P[A(\vec g)]\longrightarrow P[A(\vec h)],
           \qquad R T_{\vec g}=T_{\vec h}.\quad}                   \tag{3}
$$

具体地，将 (2) 中 $\vec g$ 所给的种子写作 $\beta_i$，$\vec h$ 所给的写作 $b_i$。令

$$
                y_i=T_{\vec h}(F_{s+i})(b_0,\ldots,b_{l_{s+i}-r-1}).
$$

依 103 式 (1) 和本稿 (2)，$\vec y$ 每个前缀的判据都与 $\vec\beta$ 对应前缀的一致。故规定

$$
        R\big(T_{\vec g}(f)(\vec\beta|m)\big)
                       =T_{\vec h}(f)(\vec y|m).
$$

给定任一公式及有限多个这样的参数，把它们先补长到同一个 $m$，再在 $P$ 中取该公式对各代表函数逐点成立的输入集合。对此集合应用上述判据，就得到公式等价。特别图良定义且初等，取零元函数即得 (3)。

比较图在 $W$ 上是初等自映射，记为 $w$。它的低图在 $P$ 中。具体可在 $G$ 内借 71 的有界图、第二轮稀疏极限和给定函数表求得这张图。只计算 $W$ 中的值时，(2) 所需的代表函数可统一取值在 $W$，因为 $T_{\vec g}(W)=W$。这些函数全体是一个集合。由 $G,P$ 对 $X_*$ 一致，所得低图属于 $P$。对 $z\in (V_{\lambda_*+1})^{P[A(\vec g)]}$，有

$$
                    R(z)=\bigcup_{\alpha<\lambda_*}w(z\cap V_\alpha)
$$

因为 $R(\lambda_*)=\lambda_*$ 且像共尾。暂不把此自然延拓当作在 **全** $X_*$ 上初等。

## 3　计数不等式

记两列原计数为 $D(n),E(n)$，截去开头后为 $D_r(n),E_s(n)$。由 (3)，

$$
               w(\lambda_{n+E_s(n)})=\lambda_{n+D_r(n)}.          \tag{4}
$$

故 $D_r(n)\ge E_s(n)$ 对所有 $n$ 成立。若某处严格不等，以后必处处严格不等。否则 $w$ 固定了一个在其临界点以上的 $\lambda_j$。这由 [迭代 19 §2](../iterations/19-coding-and-comparable-roots.md) 的局部 Kunen 检验排除。具体地，由 $w\in P$，它的临界列在 $P$ 中有上确界 $\gamma\le\lambda_j<\lambda_*$，且 $w(\gamma)=\gamma$。于是在 $W$ 中有非平凡的 $V_{\gamma+2}$ 初等自嵌入，矛盾。

若 (4) 中下标处处相等，则 $\vec h=\vec g$，$w$ 恒等。因 (2) 的所有种子在秩 $\lambda_*+1$ 以下，$R$ 逐一固定它们。再用 (3) 和 (2) 的生成式，$R$ 本身也恒等。此时投影表 $F_{s+i}$ 逐项在源前缀的有序积下几乎处处等于第 $i$ 个坐标，必要时在输入中补长到包含该坐标。这是把 $y_i=b_i$ 按 (2) 读回。这里只作有限积断言。

特别得到

$$
 \begin{split}
 G[\vec v]\subseteq G[\vec u]
    &\ \Longrightarrow\  \sup_n(E(n)-D(n))<\omega,\\
 G[\vec v]=G[\vec u]
    &\ \Longrightarrow\  \sup_n|E(n)-D(n)|<\omega .               \tag{5}
 \end{split}
$$

等模型时分别对两个方向用 (4)。反之若 $E(n)-D(n)$ 最终是常数，删去合适有限头后所得非降列相同，所以两列强迫给出相同类别的扩张，见 102 §2。这还没有断言两条任意指定的实际泛型产生相同模型，也没有判定有界但振荡的计数差。
