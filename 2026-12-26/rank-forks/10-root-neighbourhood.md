# 10　同一尾部中的候选根必须在一个共同坐标上无界

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [06](06-cofinal-indiscernibles.md) 至 [09](09-same-height.md)。本篇先取

$$
 \Theta(B)<\lambda<\theta,\qquad \lambda\text{ 在外界正则},
$$

并选 $m$ 使 $q_m(\lambda)=\lambda$。例如可取 $\lambda=\kappa_0,m\ge1$。在下文，$F_\lambda(t)$ 表示由低标签 $t\in X$ 尝试恢复的序数图，即 $\pi_\lambda[t^+[X]]$ 的递增枚举，若序型不为 $\lambda$ 或编码失败则填 $\lambda$ 上的恒等。真实标签 $a_m$ 满足

$$
 F_\lambda(a_m)=q_m\restriction\lambda.
$$

记 $t^{[0]}=t$，$t^{[i+1]}=(t^{[i]})^+(t^{[i]})$，有意义时这样计算。对实际标签有 $a_m^{[i]}=a_{m+i}$。

## 1　共同的无界坐标

给定任意 $\mathrm{OD}_x$ 的集合关系 $\mathcal D\subseteq\lambda\times B\times X$。记 $\mathcal D_{\xi,z}=\{t:(\xi,z,t)\in\mathcal D\}$。则无界多的 $\xi<\lambda$ 满足

$$
 \forall z\in B\quad a_m\in\mathcal D_{\xi,z}
 \ \Longrightarrow\
 \sup_{t\in\mathcal D_{\xi,z}}F_\lambda(t)(\xi)=\lambda .
 \tag{1}
$$

对每个 $\xi$，考虑所有 $z\in B$ 中使相关上确界小于 $\lambda$ 的情形，取这些上确界加一的上确界 $g(\xi)$，空集时为零。$\Theta(B)<\lambda$ 且 $\lambda$ 外界正则，故 $g(\xi)<\lambda$。又 $g\in S=\mathrm{HOD}_x$。若充分大的每个 $\xi$ 都有某个含 $a_m$ 的切片在该坐标上有界，则 $g$ 最终严格超过 $q_m\restriction\lambda$，违反 [09 §3](09-same-height.md)。实际上满足 (1) 的点集与每个 $S$ 中的 club 相交，理由是若在某个这样的 club 上全有界，可用其首个更高点取值在全域给出一个 $S$ 中的上界。

因此可以把同一个 $\xi$ 放进切片定义中的检验，不必事先限制为一列与 $\xi$ 无关的切片。这里每次固定一整份 $\mathcal D$，没有断言所有可能的 $\mathcal D$ 共用 $\xi$。

## 2　根的高处实现和确切重合

若需要同一批候选高度，可在 [06](06-cofinal-indiscernibles.md) 最初的固定标记中放一个极限高度 $Z_0$，满足 $\theta+\omega<Z_0<Z$，并放入 $\pi$ 等所用表。要求标签 $t$ 是某张

$$
 p:V_{Z_0}\to V_{Z_0}
$$

的限制 $p\restriction B$，其中 $p$ 初等，固定 $b,\delta,\lambda,\theta,\pi$ 及预先要求的其他固定标记。$q_m\restriction V_{Z_0}$ 是一张见证。若另要求 $p$ 固定有限多个 OD 集合，可在取 $m$ 时确保这些条件或预先把它们列入标记。每张候选 $p$ 的序数限制 $p\restriction\lambda$ 都由该标签的 $F_\lambda(t)$ 给出。

取下列条件作为 (1) 的一次联合检验。

* 具有上述实现，且 $\langle t^{[i]}:i<\omega\rangle\in x$。
* 与 $a_m$ 有同一条临界序列。
* 在任意给定的 $V_\eta$，$\eta<b$，与 $a_m$ 相同。

第二项的临界序列指低图的普通迭代 $\langle t^i(\operatorname{crit}t):i<\omega\rangle$，其秩低于 $b$，因为 $\delta+\omega\le b$ 且序偶的额外有限秩不影响这一点。第三项以 $\eta$ 和 $a_m\restriction V_\eta$ 为低输入。两项的输入合并为 $B$ 的一个成员。若 $b$ 允许用一个严格较低的序数作 OD 单射编码，还可要求 $t$ 和 $a_m$ 在 $b$ 以下的序数上全部相同。取一张规范的序数编码，把 $b$ 上二元关系编码成秩低于 $b$ 的集合即可。例如 $b=\delta+\omega$ 时用 $b$ 到 $\delta$ 的显式编码。

由首两项，对每个合格标签 $t$ 有某个 $k<\omega$ 使

$$
 t^{[k]}=a_{m+k}.
$$

事实上，尾等价本来只给分别删去 $k$ 和 $\ell$ 项，比较第一张剩余图的临界点得 $k=\ell$。这里 $\operatorname{crit}(p\cdot p)=p(\operatorname{crit}p)$，重复应用的临界点等于普通临界序列相应项，均可在给定高图及其有界限制上计算。

取满足 (1) 的 $\xi$。对每个 $\eta<b$，同时满足上述诸条件的标签在 $\xi$ 的值无界于 $\lambda$。因为 $\lambda$ 不可数正则，还可对该 $\eta$ 固定一个 $k\ge1$，使加上 $t^{[k]}=a_{m+k}$ 后仍无界。若 $\operatorname{cf}(b)>\omega$，可取**同一 $k$ 适用于全部 $\eta<b$**。否则每个 $k$ 首次失败的 $\eta_k$ 可数取界，就得到一处对所有 $k$ 失败的 $\eta$。

本结论可同时加入其他预先给定的 $\mathrm{OD}_x$ 检验，只要 $a_m$ 通过，且检验的可变输入仍以一个 $B$ 成员打包。这里所说的同一第 $k$ 次平方限于 $B$ 上，未要求在 $V_{Z_0}$ 上成立。

## 3　一个能截断无界性的条件

固定 $\mathcal A\subseteq X$，满足对每个 $t\in\mathcal A$，都有某张第 2 节的实现 $p$ 额外固定 $\mathcal A$。对固定的 $k\ge1$ 及 $R\in X$，有

$$
 \forall \xi<\lambda\quad
 \sup\{F_\lambda(t)(\xi):t\in\mathcal A,\ t^{[k]}=R\}<\lambda .
 \tag{2}
$$

反设不然。对每个 $R$ 定义 $h(R)$ 为首个无界坐标，不存在时填零。该表由 $\mathcal A,\pi,\lambda,b,k$ 经集合运算唯一确定，在域内可直接计算，故每张上述实现都固定它。若 $t^{[k]}=R$，则

$$
 p(R)=R^+(R),\qquad
 F_\lambda(t)(h(R))=p(h(R))=h(R^+(R)).
$$

第一式由 $p(t^{[i]})=t^{[i+1]}$ 得到，这可沿 $p$ 对第零项的等式反复取像。右端与 $t$ 无关，违反首个无界坐标的定义。

所以若 $\mathcal A\in\mathrm{OD}_x$ 含 $a_m$，在应用 (1) 时可以把 $t\in\mathcal A$ 加入检验。第 2 节和 (2) 合起来说明，**不可能 $\mathcal A$ 的每个成员都有保持 $\mathcal A$ 的高处实现**。这也是把低标签收成一个封闭名单时的障碍。

还可检验任意被候选 $p$ 固定的表 $h:X\to\lambda$。若 $t^{[k]}=a_{m+k}$ 且 $\xi\le h(t)$，则

$$
 F_\lambda(t)(\xi)\le p^k(h(t))=h(a_{m+k}).
$$

即使允许任意 $k$，右端也只有可数多个值。故在第 2 节检验里若要求 $p(h)=h$，无界性必须来自 $h(t)<\xi$ 的候选。这里要预先保证真实图 $q_m$ 也有保持 $h$ 的实现，不能把由真实图本身定义的一张任意外表直接加入。

## 4　为何朴素名单不满足第 3 节

候选的低标签范围 $\mathcal A$ 即使属于 $V_{Z_0}$，若它的定义用到 $V_{Z_0}$ 上的全部自图，仍不能仅凭序数常元固定就让每张候选固定 $\mathcal A$。要求候选另能延拓到更高处并固定旧名单，会产生一个新的、可能更小的名单。原计算不能直接说明候选也固定新名单。这与[域高端点](../rank-berkeley/06-fork-endpoint.md)是同一类量化困难。
