# 30　只报上界也不行

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

在 ZF 中工作。$h$ 是封闭高度。下面的结论不需要统一回应的整张表，甚至不需要共用的端点测度。记 $X_h=\mathcal P(V_h)$，对一个输入 $p\in X_h$ 考虑保持 $p$ 的全部吸收行 $k=(k_i)_{i<h}$，记 $d=\operatorname{crit}(k_i)$、$b_i=k_i(d)$。暂不要求 $S=\{i:b_i=i\}$ 平稳或非空。

## 局部捕获与支配

沿用[吸收行反证](../obstructions/06-absorption-no.zh-CN.md)的局部捕获定义。假设 $\mathrm{LCP}(h)$，即对每个 $Z\subseteq X_h$，都有可数完备超滤 $W$ 和局部数据 $w_\alpha\subseteq\mathcal P(V_\alpha)$ 使

$$
X\in Z\quad\Longleftrightarrow\quad
\{\alpha<h:X\cap V_\alpha\in w_\alpha\}\in W .
$$

**定理。** 对任意函数 $F:X_h\times V_h\to h$，存在一个输入 $p$，使得对于保持 $p$ 的**每一行**，都有 $a<h$，对所有 $a\le s<h$ 成立

$$
F[\{p\}\times V_{b_s}]\subseteq b_s .
$$

可以让 $p$ 顺便编码预先指定的任意谓词。若每个输入都有行，这里总存在非空的一族见证。

**证明。** 用有限标签把 $F$ 的图编成 $Z\subseteq X_h$。具体可将 $x\in V_h,\beta<h$ 分别编码成单点集，连同 $p$ 和各自的标签取并。选一个捕获 $(W,w)$，以 $w$ 的函数图和附加谓词打包成输入 $p$。固定任一行。

对 $s<t$ 置 $H_{s,t}=k_s^+(k_t)$，其中加号表示对秩有界截段搬运后取并。这里只需要在 $V_h$ 上的初等性。对 $u>t$，$k_s,k_t$ 都固定 $b_u$，故 $k_s(k_t\restriction V_{b_u})$ 是 $V_{b_u}$ 的初等自嵌入，相容地拼成 $H_{s,t}$。这些 $V_{b_u}$ 是初等链，见[起点](00-baseline.zh-CN.md)。求值和三角等式给

$$
\operatorname{crit}(H_{s,t})=b_s,\quad H_{s,t}(b_s)=b_t,\quad
H_{s,t}^+(p)=p,\quad H_{s,u}=H_{t,u}\circ H_{s,t}.
$$

由[上述反证第二节](../obstructions/06-absorption-no.zh-CN.md)，从某个 $a$ 起，每个 $s<t$ 都有 $H_{s,t}$ 在 $W$ 几乎所有 $\alpha$ 处固定 $\alpha$。在这些 $\alpha$ 处也固定 $w_\alpha$，于是 $H_{s,t}^+$ 保持 $Z$ 的成员关系。这个推导没有用到 $k_i^+$ 对整个 $V_{h+1}$ 初等。

取 $s\ge a$，$x\in V_{b_s}$。对任意 $t>s$，$H_{s,t}$ 固定 $x$，故固定 $F(p,x)$。但 $H_{s,t}(b_s)=b_t$ 在 $h$ 内无界，任何 $\ge b_s$ 的序数都不可能被这些图共同固定。这就证明了结论。$\square$

## 与旧反证的区别

若要求给每个输入 $p$ 报一个函数 $f_p:h\to h$，只保证某一行的

$$
k_{i+1}(d)\le f_p(i)
$$

对无界多个 $i$ 成立，就已经与 $\mathrm{LCP}(h)$ 冲突。用以上定理，取 $F(p,i)=f_p(i)$，其余参数填零。因为 $i<b_{i+1}$，所有充分晚的 $i$ 都给出反向严格不等式。并不需要函数选出行、选出临界点或在所有位置正确。

还可让 $F$ 返回一个有界的可能值集合，使用其上确界即可。若对每个输入给出若干可供选择的估计函数，只要每个位置的估计整体有界，同样失败。这包括每个输入给一个非空候选族、其规模分别受某个 $V_\rho$（$\rho<h$）控制的情形，不要求所有输入共用一个 $\rho$。

在原先的 $\mathrm{UR}(H)$ 下，因端点测度几乎处处有 $\mathrm{LCP}(h)$，上述弱得多的统一上界在这些较小高度也不可能存在。**不能从此推出每个输入各有一行就矛盾。** 取每个位置的最小跳跃值只给共同下界。要用最小值作反证，还要找到一行能在无界多位置同时达到这些最小值。
