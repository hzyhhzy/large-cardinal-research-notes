# 从单独临界列到完整根列的中间模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

使用 [18](18-projected-generics.md)，先专取原始 $X=V_{\lambda+1}$。在 $G=P[J_\omega]$ 中令

$$
       \lambda_0=\lambda,\qquad
       \lambda_{m+1}=q(\lambda_m),\qquad
       \lambda_*=\sup_{m<\omega}\lambda_m,\qquad
       W=V_{\lambda_*}^G .
$$

即 $I_0(\kappa_m)=\lambda_m$，$I_0(\lambda)=\lambda_*$。$W=V_{\lambda_*}^P$ 满足 ZFC，$\lambda_m$ 均为其中的不可达基数。这些事实也可直接从 $I_0$ 的初等性及扩张不改低秩得到。令 $W_\rho=V_\rho^G$（$\rho<\lambda_*$）。

**结论。** 存在一个序型为 $\lambda_*+1$ 的指标集 $L\subseteq[\lambda,\lambda_*]$，有最小元 $\lambda$ 及最大元 $\lambda_*$，和模型 $R_{\delta,A}$（$\delta\in L,\ A\subseteq\omega$）。它们满足

* $R_{\lambda,A}=G[\langle\kappa_i:i\in A\rangle]$，$R_{\lambda_*,A}=M_A=G[\vec x_A]$。$A$ 有限时全为 $G$。
* $A$ 无限且 $\delta<\lambda_*$ 时，$R_{\delta,A}$ 把 $\delta$ 的大小变为 $\lambda$，保留 $G$ 的所有大于 $\delta$ 的基数和共尾度。它在 $\lambda$ 以下与 $G$ 有相同的秩段，而 $\lambda$ 本身仍为基数，共尾度变为 $\omega$。
* 对 $A,B$ 无限，$R_{\delta,A}\subseteq R_{\eta,B}$ 当且仅当 $\delta\le\eta$ 且 $A\subseteq^* B$。对所有 $A,B$，

$$
                 R_{\delta,A}\cap R_{\eta,B}
                     = R_{\min(\delta,\eta),\,A\cap B}.             \tag{1}
$$

这里 $\lambda_*$ 的序数和下标集均是实际的集合。关于基数变化的原始参照模型为 $G$，不把它在 $(\lambda,\lambda_*]$ 中的基数当成外部基数。

## 1　投影

在 $G$ 中取 $p:\lambda_*\to W$ 的双射，要求 $p[\lambda_m]=W_{\lambda_m}$。各段可在 $W$ 中用不可达性和选择公理构造，由 $G$ 中的可数选择取整列。记 $B_\delta=p[\delta]$。指标取 $\lambda,\lambda_*$ 及所有满足

$$
     \lambda_m<\delta\le\lambda_{m+1},\qquad
     \delta\text{ 为基数},\qquad \delta^{\lambda_m}=\delta          \tag{2}
$$

的 $\delta$。这些算术在 $W$ 与 $G$ 中一致。每段包括上端点，并含所有形如 $2^\chi$ 的基数，其中 $\lambda_m\le\chi<\lambda_{m+1}$。这些点在正则的 $\lambda_{m+1}$ 内共尾，故 $L$ 的序型如述。

对 $x\in Z$，它是 $W\to W$ 的初等自映射，满足

$$
                 x(\operatorname{crit}x)=\lambda,\qquad
                 x(\lambda_j)=\lambda_{j+1}\quad(j<\omega).
$$

后一式由 $x^+(x)=J_\omega|W$ 以及 $x\circ x=(J_\omega|W)\circ x$ 依次得到。对 $\delta<\lambda_*$ 设

$$
       f_\delta(x)=\operatorname{ran}x\cap B_\delta,\qquad
       Y_\delta=f_\delta[Z],\qquad u_\delta=(f_\delta)_*Q .
$$

在 $\lambda$ 处，$f_\lambda(x)=W_{\operatorname{crit}x}$。在 (2) 的开闭区间上，$B_\delta\subseteq W_{\lambda_{m+1}}$，故

$$
          f_\delta(x)\subseteq x[W_{\lambda_m}],\qquad
          |Y_\delta|\le\delta^{\lambda_m}=\delta.                  \tag{3}
$$

第一个包含利用 $x(W_{\lambda_m})=W_{\lambda_{m+1}}$，第二个估计把 $f_\delta(x)$ 当作 $B_\delta$ 中大小至多 $\lambda_m$ 的集合。上述小秩集合的良序可在 $W$ 中取到。对 $\delta=\lambda$ 也直接有 $|Y_\delta|\le\delta$。

由种子计算，

$$
                      q(f_\delta)(a)=q[B_\delta].                 \tag{4}
$$

因为 $a=J_\omega|W$ 的值域恰为 $q[W]$，与 $q(B_\delta)$ 相交即得右边。于是 $u_\delta$ 细，任一 $b\in B_\delta$ 属于几乎所有的 $t\in Y_\delta$。特别地，实际列

$$
                 y_i^\delta=f_\delta(x_i)
$$

对每个这样的 $b$ 最终将它包含。每个 $t\in Y_\delta$ 在 $W_\lambda$ 上的截面等于唯一的 $W_{\rho(t)}$，$\rho(t)<\lambda$。实际列满足 $\rho(y_i^\delta)=\kappa_i$，故 $u_\delta$ 非主。现在定义

$$
                 R_{\delta,A}=G[\langle y_i^\delta:i\in A\rangle].
$$

最大端点直接用 $M_A$ 表示。投影按交 $B_\delta$ 相容，因此对指标递增，子列包含模有限时模型也包含。

## 2　压塌和保持

由 [18 §3](18-projected-generics.md) 及 (3)，$R_{\delta,A}$ 保留 $G$ 的所有大于 $\delta$ 的基数和共尾度。它在 $G$ 与 $M$ 之间，故低于 $\lambda$ 的秩段不变。$\lambda$ 仍为基数，因为外部它是基数。若 $A$ 无限，$\rho$ 给出可数共尾列。

对 (2) 中的 $\delta$，模型 $R_{\delta,A}$ 内已有

$$
                   B_\delta=\bigcup_{i\in A}y_i^\delta .
$$

每一项在 $G$ 中可由 $\lambda_m$ 满射。在 $G$ 内可同时为所有 $Y_\delta$ 的非空成员选这些满射，因为整件事都在 $W$ 的一个有界秩段中。由此在 $R_{\delta,A}$ 中得到 $\lambda_m\times\omega\twoheadrightarrow\delta$。对于 $m>0$，已有 $R_{\lambda_m,A}\subseteq R_{\delta,A}$，故对 $m$ 归纳得 $|\delta|=\lambda$。

若 $\eta>\delta$ 且 $A$ 无限，$R_{\eta,A}$ 因而不包含于任何 $R_{\delta,B}$，即使 $\eta=\lambda_*$ 也可用二者之间的较大有限段端点。这证明包含关系在高度上的必要性。下标必要性用 [18 §2](18-projected-generics.md) 或 [iterations 04 §2](../iterations/04-intermediate-models.md) 的临界列检验。

特别地，对 $\delta=\lambda_{m+1}$ 有

$$
                    f_\delta(x)=x[W_{\lambda_m}].
$$

按成员关系坍缩这个集合并逆转坍缩，就得到 $x|W_{\lambda_m}$。因此这些端点正好对应只保留根列的指定有界限制。把各端点参数**作为一列**同时加入，就能逐个并回完整根列。此处不把中间模型的普通并等同于加入参数列的模型。

## 3　给每个投影配备单一尾集的强迫

为证交公式，只需固定一个 $\delta<\lambda_*$。暂写 $B=B_\delta$，$Y=Y_\delta$，$y_i=y_i^\delta$，$u=u_\delta$。由 (3) 取单射 $e:Y\to B$ 属于 $G$。令

$$
        y\prec_\delta t
         \quad\Longleftrightarrow\quad
           \rho(y)<\rho(t)\ \text{且}\ e(y)\in t.
$$

不要求传递性。以 $s=q[B]$ 为 (4) 的种子，得

$$
                q(\rho)(s)=\lambda,\qquad
                \{w\in q(Y):w\ q(\prec_\delta)\ s\}=q[Y].          \tag{5}
$$

第一式由 $s\cap W_{q(\lambda)}=W_\lambda$。第二式正向因为 $q(e)(w)=q(b)$ 对某个 $b\in B$ 成立，由初等性 $b=e(y)$ 且由单射性 $w=q(y)$。反向用 $\rho(y)<\lambda$ 即可。

据此，每个固定 $y$ 都早于 $u$ 几乎所有 $t$，且对任意 $F:Y^{<\omega}\to u$ 属 $G$，

$$
       \{t:\forall r\in Y^{<\omega}\
            [(\forall y\in\operatorname{ran}r\ y\prec_\delta t)
                                       \Rightarrow t\in F(r)]\}\in u .       \tag{6}
$$

在像中检验 $s$，按 (5) 需检验的有限列全为逐点像。

删去固定的有限前缀后，$\vec y$ 为合法序列，即所有较早项都 $\prec_\delta$ 所有较晚项。确实，对每个 $z\in Z$ 要求 $e(f_\delta(z))\in f_\delta(z')$ 成立，对 $z'$ 是 $Q$ 大条件。用原 $Q$ 的对角交得充分晚的每项满足来自一切更早项的要求。临界点条件由 $\kappa_i$ 严格递增给出。

在 $Y$ 上按 [iterations 03 §3](../iterations/03-prikry-presentation.md) 定义合法有限列加单个 $u$ 大尾集的强迫。它与 [18](18-projected-generics.md) 的树强迫在全体合法序列组成的树下等价。具体地，$(r,D)$ 对应从 $r$ 开始、只加 $D$ 中合法点的树。同 stem 条件可交，两个对应树相容时两个原条件也相容，因为较长的前缀沿另一树走下去即可。给任一合法树条件，以 $r$ 为根，对每个有限续段 $t$ 用树在 $r^\frown t$ 处的下一项集作 $F(t)$，无此结点时取 $Y$。由 (6) 选出的尾集就给出更强的单尾集条件。故这是稠密表示。实际尾列、无限子列及在任意合法有限开头后再接充分晚的无限子列都是这个强迫的泛型，由 [18 §1](18-projected-generics.md) 得到。

## 4　交公式

用 [iterations 04 §3–4](../iterations/04-intermediate-models.md) 的插入和桥接论证。说明为何其全部条件在此成立。对合法有限 $r$ 令 $L(r)$ 为所有同时早于 $r$ 全部项的点。由 (5)

$$
              L^{q}(q(r)^\frown s)=q[L(r)].
$$

所以对给定 $D\in u$，若 $L(r)$ 的每个有限子集在 $D\cap L(r)$ 有共同严格上界，则对 $u$ 几乎所有合法下一项 $t$，同一性质也适用于 $r^\frown t$。验证像中种子时，每个有限要求都是逐点像。由 (6) 可把 $D$ 缩小为 $D'$，使每个全在 $D'$ 内的合法有限 $r$ 都满足这个上界性质。此缩小由对角交的公式统一给出。反复缩小并取可数交 $D_\infty$，就有 04 §4 的桥接。即两个等长 stem 若在指定的保留位相同，来源于缩小后的条件，就能在原条件下逐点改成同一个 stem，不动保留位。每次可要求新点严格晚于被替换的点，将原点也列入有限上界要求即可。各中间 stem 可接共同的真实充分晚尾部，得到合法泛型。

现在对任意 $A,D\subseteq\omega$ 证

$$
                       R_{\delta,A}\cap M_D=R_{\delta,A\cap D}.   \tag{7}
$$

右到左已知。对反向作秩归纳，取 $z$ 在左边，故 $z\subseteq R_{\delta,A\cap D}$。由 $z\in M_A\cap M_D$ 及 [iterations 11](../iterations/11-equalizers.md)，对 $b\notin C=A\cap D$ 的充分大下标有

$$
                            J_b(z)=J_{b+1}(z).
$$

在 $R_{\delta,\omega}$ 中用一个 $G$ 名 $\tau$ 和上节合法尾列表示 $z$。充分晚的 $J_b$ 都固定 $\tau,f_\delta$ 及强迫参数，并且把原根列变为删去第 $b$ 项的列，见 [iterations 05 §1](../iterations/05-sparse-iteration.md)。因此上式等价于在实际投影尾列上

$$
                 \tau(\operatorname{del}_b\vec y)
                         =\tau(\operatorname{del}_{b+1}\vec y) ,
                 \qquad b\notin C\ \text{充分大}.                  \tag{8}
$$

若前面删过有限项，式中下标仍指原位置。这个断言只涉及序列和名字，可由某个经过实际列的单尾集条件强迫。

按前段缩小尾集，再加长真实前缀以通过缩小后的条件。对其下两个等长且在 $C$ 位相同的 stem，用桥接将各自改成同一 stem。每次把一个点改成严格更晚的点，把新旧两点依次放在该位置和下一位置，后续段右移一位，即得原条件下的加长合法 stem。接共同泛型尾部，在加长列上用 (8)，便知这次替换不改 $\tau$ 的值。这里 (8) 只看被替换的那个位置不在 $C$，并未要求右移保持全部下标的类型。

因而在 $R_{\delta,C}$ 内可按 [iterations 11 §3](../iterations/11-equalizers.md) 从保留位恢复 $z$。对任一 $w\in R_{\delta,C}$ 以名 $\sigma(\vec y_C)$ 表示，检查是否有符合真实保留位的加强强迫 $\sigma(\vec y_C)\in\tau(\vec y)$。若另有符合条件的加强强迫相反断言，将两者延长到同长、补足相同保留位后用桥接就矛盾。这里用下段的有限延长检验，确保可以补足共同的保留位。把 $w$ 限在足够高的秩截段，且 $z\subseteq R_{\delta,C}$，便得到 $z\in R_{\delta,C}$。这证明 (7)。

具体地，在 $R_{\delta,C}$ 中可对候选条件构造所有符合保留位、按条件取点的有限序列树。若实际外层有补全，这棵树不可能在内层良基。内层若不使用 DC，也只需该树有任意长的结点，使两个候选条件能够同时延长到指定相同的长度。因此检验可直接取「对每个长度都有符合保留位的有限延长」，并另外要求已给 stem 本身符合保留位。两端接入共同尾部时，所接的保留位虽然可以改变，在两端仍然彼此相等，已足够比较 $\sigma$ 的值。这个版本不要求选取一条真实的内部补全。

若 $\delta\le\eta$，用 $R_{\eta,B}\subseteq M_B$ 及 (7) 得 (1) 的正向包含，反向直接由投影给出。两指标均为 $\lambda_*$ 时用原交公式。证毕。

本稿没有证明任意两个不同高度和不同下标的模型之并仍可用一个统一高度表示。把各高度的激活位置分别保留即可给出共同扩张，最小性和进一步的格结构需另行分析。
