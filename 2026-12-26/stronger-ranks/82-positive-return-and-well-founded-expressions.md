# 82　让一次局部测度检验保持全部大集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本篇是一条高于 [10](10-outer-measure.md) 的候选原则。它改变共同支撑与每一张图送出的低处测度之间的联系。证明有传递模型下界，并指出双向保持的直接反证。尚无相容性上界。

## 一　规则

在 ZF 中，按 10 先取封闭高度 $d$ 和

$$
       p:V_{d+\omega\cdot2}\prec V_{L+\omega\cdot2},\qquad
       \operatorname{crit}(p)=d,\qquad
       D=\{Y\subseteq d:d\in p(Y)\}.
$$

对每个 $A\subseteq V_d$，要求有 $V_d$ 上保持 $A$ 的一族 $K$，共同临界点 $\lambda$，跳点集 $S$ 无界，满足 [07](07-stationary-equations.md) 的两式。设 $U$ 是在 $\lambda$ 导出的共同测度。对 $Y\subseteq d$ 定义

$$
                  \Phi_K(Y)=
             \{i(\lambda):i\in K,\quad Y\cap i(\lambda)\in i(U)\}.
$$

记新规则为 $\mathsf{Trace}(d)$。在上述量词次序下，对选好的同一个 $K$ 要求

$$
        \boxed{\qquad \forall Y\in D\qquad \Phi_K(Y)\in D .\qquad}
                                                               \tag{1}
$$

取 $Y=d$ 给出 $S\in D$，所以这已包括 10 的支撑要求。一次检验可以用同一跳点处的任意成员。没有从每个跳点选一个代表。不同 $Y$ 可以在同一跳点由不同的成员认可。

有等价的高处解释。考虑 $p(K)$ 中跳到 $d$ 的成员 $u$，则

$$
       \Phi_K(Y)\in D
       \quad\Longleftrightarrow\quad
            \exists u\in p(K)\quad
                     u(\lambda)=d,\quad Y\in u(U).
                                                               \tag{2}
$$

这是把定义沿 $p$ 搬运，在 $d$ 处读出，使用 $p(Y)\cap d=Y$ 和 $p(U)=U$。故 (1) 等价于 $D$ 在这些 $u(U)$ 的超滤空间闭包中。这里只对基本开集要求命中，有限多个测试可以先取交。

## 二　条件不能改为等价

甚至对单个 $K$，都不能对所有 $Y\subseteq d$ 要求

$$
                       Y\in D\iff\Phi_K(Y)\in D .
$$

递归取 $Z\subseteq d$ 满足

$$
                      Z=\Phi_K(d\setminus Z).
$$

这是合法逐点递归，因为在 $\beta=i(\lambda)$ 的检验只用 $Z\cap\beta$。若有等价便得 $Z\in D\iff Z\notin D$。

只在 (1) 下，则有 $Z\in D$，否则从 $d\setminus Z\in D$ 推得矛盾。再用一次 (1) 得 $\Phi_K(Z)\in D$。所以对 $D$ 几乎所有跳点 $b$ 都有 $i,l\in K$ 跳到同一个 $b$，使

$$
             Z\cap b\in i(U),\qquad Z\cap b\notin l(U).
$$

同一族中连各跳点所用测度的单值性都不可能。

## 三　无界多个低处的 10

取 $Y=S$ 得 $\Phi_K(S)\in D$，故有 $j\in K$，$b=j(\lambda)$，满足

$$
                              S\cap b\in j(U).
$$

这是 [12](12-return-of-the-jump-set.md) 的检验。由该篇单次回返的证明，在 $V_d$ 中，$\lambda$ 和 $U$ 已满足 10。保留输入中的闭无界集标记即可使 $\lambda$ 落入任意预定闭无界集，故 $V_d$ 满足 ZF 和无界多个 10 高度的存在。

事实上低处继承的仍有整个运算产生的长检验。以下给出同时处理所有良基表达式的版本。

## 四　任意良基表达式

固定高度 $a$，外测度 $B$ 如 10。用 $V_a^{<\omega}$ 的子树编码一个带标签的良基表达式 $T$。根为空列，子节点用 $V_a$ 的成员标号。三种标签为

* 叶子，指定任意 $Y\in B$。
* $\Phi$，唯一后继用 $0$ 标号。
* 对角交，每个 $x\in V_a$ 有一个后继。

良基指严格延伸的逆序良基，不把它等同于没有可数分枝。树、标签和全部叶值可用 $V_a$ 的一个子集编码，在叶值处存各 $(\text{节点},\xi)$ 的真值。对 $b<a$ 的截断只保留 $V_b$ 里的节点和叶值低于 $b$ 的部分，记为 $T|b$。所用切点均为封闭高度。

给定 $a$ 上的族 $K$，从叶往根递归求 $E_T(K)\subseteq a$。$\Phi$ 类节点将其下一项 $Y$ 变成 $\Phi_K(Y)$，对角交节点对各个子值 $Y_x$ 给出

$$
                     \{\xi<a:\forall x\in V_\xi\ \xi\in Y_x\}.
$$

若 $K$ 满足 (1)，则 $E_T(K)\in B$。对角交这一步用导出 $B$ 的真外图，在 $a$ 处检验，因 $V_a$ 的全部成员都固定。这里允许 $V_a$ 本身不可良序。

记 $\mathsf{Test}(a)$ 为下列原则。先取同一张 10 的外图和 $B$。对每个输入 $A\subseteq V_a$ 和每个这样的 $T$，有一族 $K$ 保持 $A$，满足 07 两式，且

$$
                       S_K\in B,\qquad E_T(K)\in B .
$$

此处允许 $K$ 随 $T$ 改变。若预先给了用 $V_a$ 编号的整表表达式，则先将它们接在一个对角交根下。根值属于 $B$ 时，每个原表达式的值也属于 $B$，因为某个给定 $x$ 只遗漏有界多的 $\xi$。所以这张表仍可共用一族。

## 五　单个上层输入给出所有低处表达式

**定理。** 若 $\mathsf{Trace}(d)$，则每个响应 $K$ 的 $\lambda$ 都在 $V_d$ 中满足 $\mathsf{Test}(\lambda)$，外测度同为 $U$。故

$$
             V_d\models\mathrm{ZF}+
                     \text{“无界多个高度满足 }\mathsf{Test}\text{”}.
$$

固定 $\lambda$ 上的一个表达式 $T$，叶值取自 $U$。将 $j(T)$ 对 $j\in K$ 按编码取并，得 $d$ 上的候选表达式 $T^+$。若 $j(\lambda)=b$，则

$$
                         T^+|b=j(T).
                                                               \tag{3}
$$

这是第一式的截断公式，同一跳点的两张图可经任一更高跳点比较。语法条件都由 (3) 成立。

树确实良基。否则有非空的节点集 $P$，每点都有严格延伸还在 $P$。取 $\xi_0<d$ 使 $P\cap V_{\xi_0}\ne\varnothing$。对每个 $t\in P\cap V_{\xi_n}$ 取可用严格延伸的最小秩。所有这些秩有共同上界 $<d$，由 $d$ 的封闭性，故可单值地取 $\xi_{n+1}>\xi_n$ 使每个这样的 $t$ 在 $P\cap V_{\xi_{n+1}}$ 中有严格延伸。令 $\xi=\sup_n\xi_n<d$。此时 $P\cap V_\xi$ 已经见证任一 $b>\xi$ 的截断树不良基，与 (3) 矛盾。全程不选择节点的后继。

每个叶值在 $D$ 中。取 $T^+$ 中一个叶子 $t$，给定足够大的 $b=j(\lambda)$ 使 $t\in V_b$。它在 $j(T)$ 中的值 $Y_t^j$ 属于 $j(U)$。取任意 $k>j$。$E=j\cdot k$ 固定 $t$，且把 $j(T)$ 送到 $k(T)$，因为 $T$ 的整个码都在第一幂集内。又 $E$ 在 $b$ 处导出的测度正是 $j(U)$，故

$$
                           b\in E(Y_t^j)=Y_t^k.
$$

于是 $T^+$ 在此叶的值含 $S$ 的一个尾段，故属于 $D$。这一步也处理了编码取并后出现的高秩叶子，不需要它来自某个固定低节点的逐点像。

由第四节 $Y=E_{T^+}(K)\in D$。用 (1) 于 $Y\cap S$，取 $j\in K$ 使 $b=j(\lambda)$ 且

$$
                         (Y\cap S)\cap b\in j(U).
$$

令 $H=\{i\restriction V_b:i<j\}$。由截断读得

$$
                  E_{j(T)}(H)=E_{T^+}(K)\cap b.
                                                               \tag{4}
$$

沿树作良基归纳即可。叶子用 (3)；$\Phi$ 在 $\xi<b$ 只看跳到 $\xi$ 的图及 $\xi$ 以下的集合，所有这些图的 $i(U)$ 均完整保留；对角交在 $\xi$ 只看 $V_\xi$ 里的后继。故 $H$ 满足两项支撑要求，且对任意 $A\subseteq V_\lambda$ 保持 $j(A)$。

在 $V_d$ 中对任一 $A$ 沿 $j$ 拉回这个存在断言，就得到 $T,A$ 的低处响应。外图只需固定一张原族成员在 $V_{\lambda+\omega\cdot2}$ 上的限制，因共同测度总是 $U$。这证明定理。

## 六　再向下的一层

若 $\mathsf{Test}(a)$，取两次 $\Phi$ 作用在叶子 $a$ 上。由

$$
                         E_T(K)=\Phi_K(S_K)
$$

得到 12 所需的一次返回，故

$$
               V_a\models\mathrm{ZF}+
                          \text{“无界多个高度满足 10”}.
$$

这样，同一个一阶正集保持要求给出两层传递模型推导。没有把所有输入和所有表达式的低处见证同时选出，也没有主张单向条件 (1) 与已有公理相容。
