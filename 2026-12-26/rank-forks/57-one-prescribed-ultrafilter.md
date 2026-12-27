# 57　把第二张图的全部末端放在一个事先给定的高测度上

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

续 [54](54-direct-image-with-bounded-domain.md) 与 [56](56-unbounded-second-targets.md)。以下改作有界递归。测度无须是 OD，对它的可定义性只在选取固定参数的图时用一次。此处不要求正规性。

## 1　背景与结论

仍设 $\delta$ 是最小 rank Berkeley 基数。固定足够大的外界正则极限基数 $\Omega$ 及 $\Omega$ 上一个包含 club 滤子的 $\delta^+$ 完备超滤 $U$。要求 $\delta$、[35 §3](35-simultaneous-promotion.md) 的低标记及选定的序数常元都低于 $H<\Omega$。另可预先指定一个 $\mathrm{OD}_U$ 的谓词 $A\subseteq V_\Omega$，记 $A_\beta=A\cap V_\beta$。

这样的 $\Omega,U$ 可以在任意高处取得。[02](02-separated-pair.md) 给出任意高的正则首分歧点 $\Omega$，它是极限基数，因为若是后继基数，两图在它的前一基数上一致，因而在它本身也一致。这里要求两图的域高充分。由 [Goldberg，定理 3.3、4.11](https://arxiv.org/pdf/2106.05916#page=20)，对足够大的这样的 $\Omega$，其 club 滤子 $\delta^+$ 完备，且限制到一块平稳原子上得到超滤。例如可在共尾数为 $\omega$ 的部分取原子。若只使用下文的抽象结论，直接假设有 $\Omega,U$ 和能固定 $U$ 的图即可。

固定 $U$ 的办法如下。任意有限多个 $\mathrm{OD}_U$ 的集合参数都能被任意高的真秩自图同时固定，其临界点在 $\delta$ 以下并可预定一个小于 $\delta$ 的任意下界。事实上，先取 $\Omega$ 及 $U$ 的 Ketonen 秩作序数标记，再点名相应的定义结构高度和有限序数参数。所取自图的域可预先选在充分高的 $\Sigma_1$ 正确秩，所需标记也可先在更高处固定再限制。由 [Goldberg，引理 4.6 及命题 4.8 的证明](https://arxiv.org/pdf/2106.05916#page=19)，该图固定 $U$。故固定所有指定的 $\mathrm{OD}_U$ 对象。此说法没有要求 $U$ 的任一成员被固定。

**结论。** 存在 $c<\delta$ 和两张 $\mathrm{OD}_U$ 表 $t,f$，域均为 $c$，有 $U$ 大的一个由无限初始序数组成的集合 $B$，使每个 $\alpha\in B$ 都有

$$
       \alpha<\tau<\Omega,\qquad c<k=\operatorname{cf}\tau<\delta
$$

满足以下性质。对每一个 $Z<\Omega$，在 $U$ 几乎所有的 $M<\Omega$ 上，有

$$
 \alpha<u<J<\tau<M,\qquad
 e: V_{\alpha+1}\to V_{J+1},\qquad
 r:(V_J,\in,A_J)\to(V_M,\in,A_M)
$$

两张初等图，$e(A_\alpha)=A_J$，并且

$$
\begin{aligned}
  &\operatorname{crit}e=c,\qquad e(t)(c)=\alpha,\qquad
              e(f)(c)=(u,D),\\
  &\operatorname{crit}r=\kappa=\operatorname{cf}u\in(c,k),
       \quad r(\kappa)=k,\quad r[u]\subseteq u,\quad
       r(u)=\tau,\quad r(D)=Z .
\end{aligned}                                                     \tag{1}
$$

这里 $D<J$ 为序数，$J,M$ 为无限初始序数。两图固定 $H$ 与低标记，$e$ 逐项固定 $t,f$ 的早期值，$r$ 固定 $\alpha,c,t,f$。所有 $Z$ 用的是同一个 $U$，但见证及在哪些 $M$ 上成功可随 $Z$ 改变。

## 2　在 $\Omega$ 以下测试

同时递归两张表 $T,F$，域为 $\delta$。在 $a$ 处，只使用 $t=T|a,f=F|a$。允许测试的输入为足够高的无限初始序数 $\beta<\Omega$ 及序数对 $Y=(y,Z)$，其中 $\beta<y<\Omega$、$Z<\Omega$。足够高的条件如 54，须在 $V_\beta$ 中容下 $H,t,f$ 和余量。因为 $\Omega$ 正则且表值只使用它以下的序数，每一步都可如此取。

直接图为 $e:V_{\beta+1}\to V_{J+1}$，$\beta<J<\Omega$，要求其固定条件如 (1)，以 $a,\beta$ 换 $c,\alpha$。还要求 $e(A_\beta)=A_J$。其输出 $X=e(f)(a)$ 是某一对 $(u,D)$，其中 $\beta<u<J$、$D<J$。称 $Y$ 有直接见证，若有直接图输出 $Y$。

令 $P_{a,\beta,Y}$ 为全部二图末端 $M<\Omega$ 的集合。具体是有这样的直接图及第二图 $r$，使 (1) 和相应的全部附加条件成立，以 $a,\beta,y,\operatorname{cf}y$ 换掉 $c,\alpha,\tau,k$。若无图则取空集。$P$ 依赖早期表及谓词，下标中略去。定义通过条件为

$$
       \text{$Y$ 有直接见证}\quad\text{或}\quad P_{a,\beta,Y}\in U .
                                                                    \tag{2}
$$

若有失败则按序数元组的固定良序取一对失败的 $\beta,Y$ 作为 $T(a),F(a)$，否则取默认值，令 $F(a)=\varnothing$。整个递归是 $\mathrm{OD}_U$ 的。

取真秩自图 $p$，固定这两张表、$A,\Omega,U$ 及前述低标记，临界点 $c<\delta$。如果在 $c$ 处选出了失败的 $\beta,Y$，限制 $p$ 到 $V_{\beta+1}$ 即为直接图。确实 $p(\beta)<\Omega$ 且 $p(A_\beta)=A_{p(\beta)}$。由 $T|c\in V_\beta$ 和 $p(T|c)(c)=\beta$ 得 $p(\beta)>\beta$。故在 $c$ 处所有允许输入通过。此后固定 $t=T|c,f=F|c$。

## 3　用一个单点转移低处失败

对每个 $v<c$ 满足 $F(v)\ne\varnothing$，有

$$
        \Omega\setminus P_{v,T(v),F(v)}\in U .
$$

取它们的交，限制到无限初始序数上，并截去使 $H$、整张表和必要计算都有余量的一个初段，即得 $U$ 大集 $B$。这里用到 $\Omega$ 为极限基数，及 $U$ 对 $c$ 长交的完备性。

取 $\alpha\in B$。在 $V_{\alpha+1}$ 中，用 $A_\alpha,t,f,c,H$ 和低标记可表达下述真断言。

> 每一项非默认的旧标签，都没有一对见证的末端恰等于最大序数 $\alpha$。

这只检查一个指定的末端。较低的 $A_\beta$ 全由 $A_\alpha$ 截出。第二张图及其目标结构带谓词的满足关系均可写成 $V_\alpha$ 的子集，按 54 §2 分开量化，逐项检查。该检查不用 $\Omega$ 和 $U$，也不要求内部判断 (2)。

若直接图 $e$ 输出 $X=(u,D)$，并有一张足够高的真图 $q$ 满足

$$
 \operatorname{crit}q=\operatorname{cf}u\in(c,\delta),\quad
 q[u]\subseteq u,\quad q(u)>J
$$

且固定 $\alpha,c,t,f,H$、低标记、$\Omega,A$，则复合 $q\circ e$ 得矛盾。沿复合图把引文转移到 $V_{q(J)+1}$，在下标 $c$ 读到的旧标签是 $\alpha,q(X)$，更早的表仍是 $t,f$，谓词是 $A_{q(J)}$。但目标里恰有原来的 $e$ 配 $q|V_J$，末端恰为最大序数 $q(J)$，满足全部二图要求。这里 $\operatorname{cf}q(u)=q(\operatorname{cf}u)$ 可在足够高的秩段核实。

## 4　有界的共同跳点

此处另作一次 [51](51-pointwise-fixed-laver-values.md) 的递归。候选真图都固定第 3 节对 $q$ 要求的参数，可以另要求固定 $U$。递归出 $L:\delta\to\Omega$。在 $a$ 处要求预测图临界点为 $a$，且逐项固定 $L|a$ 的值。对每个 $\zeta<\Omega$，要有任意高的这样的图 $d$ 使

$$
                           d(L|a)(a)=\zeta .
$$

如有漏掉的序数，以最小者为 $L(a)$，否则填 $0$。

取任意高的真图同时固定 $L$ 和全部指定参数，临界点高于 $c$。可固定同一临界点 $k\in(c,\delta)$ 仍有任意高的图。故 $k$ 处每个 $\zeta<\Omega$ 均可预测。令

$$
                     S=\operatorname{ran}(L|k),\qquad \tau=\sup S .
$$

因 $\Omega$ 正则，$\tau<\Omega$。每个候选图都固定的 $\Omega$ 以下序数都在 $S$ 中，因为取预测该序数的图再拉回即可。因此 $\alpha\in S$ 且 $S$ 对后继封闭，故 $\alpha<\tau$。每张候选图 $q$ 都有 $q[\tau]\subseteq\tau$，而 $q(\tau)$ 共尾于 $\Omega$，后者用预测任意 $\zeta<\Omega$ 即得。若 $\operatorname{cf}\tau<k$，从 $S$ 中取长度小于 $k$ 的共尾列，所有候选图都会固定 $\tau$，不可能。因此 $\operatorname{cf}\tau=k$。

对任一 $Z<\Omega$，若 $(\tau,Z)$ 有直接见证，则取 $q(\tau)>J$ 在第 3 节矛盾。由 (2) 得

$$
                         P_{c,\alpha,(\tau,Z)}\in U .
$$

这就证明了 (1)。

## 5　能同时固定多少数据

对任一长度小于 $U$ 完备度的序数列 $(Z_i:i<\eta)$，有 $U$ 几乎所有 $M$ 同时允许每一项各自的二图见证。不能据此要求一张图同时给出不同的 $Z_i$，也不能据此对 $M$ 统一选择一列图。

若另有 $U$ 对 $\tau$ 长交封闭，则对每个 $Z$，可在 $U$ 几乎所有 $M$ 上统一固定 $u,D,J,\kappa$。可能的序数四元组都可由 $\tau$ 枚举，取首个使相应的末端集合在 $U$ 中的四元组即可。此时可固定第一张图 $e$，因为第二张图的要求只用它的输出、目标高度及其他公共参数。这里未证明 $\tau$ 必定小于 $U$ 的完备度。

额外谓词 $A$ 可以是集合结构 $V_\Omega$ 的全部真值表。此时 $r$ 在 $x\in V_J$ 上保持外层 $V_\Omega$ 对参数 $x$ 的全部一阶真值。它仍需在 $V_J,V_M$ 之间满足初等性。若 $N<J$，$r'$ 的目标是 $V_N$，仅凭 $V_N\subseteq V_J$ 不能推出复合 $r\circ r'$ 初等到 $V_M$。普通限制给出的目标是 $V_{r(N)}$。
