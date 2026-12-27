# ω 交叉 Berkeley 基数的反证尝试

> [早期草稿](README.md) · 关于 ZF 中普通 Berkeley 的结论，以[后来的反证](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md)为准。

背景取 $\mathsf{ZF}$，不假设选择或依赖选择。本文研究的是自拟原则。下文证明了有限层的等价、无限复合的一个必要充分条件和最小见证的限制。原原则是否矛盾尚未解决。

## 1　原定义

对不可数正则基数 $\kappa$，一次挑战由极限序数 $\lambda>\kappa$、参数 $a\in V_\lambda$ 和闭无界集 $C\subseteq\kappa$ 组成。$X_\omega(\kappa)$ 要求每次挑战都有一列初等嵌入

$$
i_n:V_\lambda\longrightarrow V_{\lambda_n}\qquad(n<\omega)
$$

满足 $\lambda_0=\lambda$，$j=i_0$ 固定 $a,\kappa$，所有嵌入有相同的临界点 $\mu\in C$。令 $\nu=j(\mu)$，要求

$$
i_{n+1}(\mu)=i_n(\kappa),\qquad i_{n+1}(\nu)>\lambda_n .
$$

目标高度取极限序数。所有见证都是集合。把列长改为 $m$ 得到 $X_m$，其中 $X_2$ 正是[原来的双嵌入定义](crossing.zh-CN.md)。这里没有要求相邻嵌入在一整段上相容。

## 2　所有有限层都等价

**定理 1。** 在同一个 $\kappa$ 上，$X_2$ 推出每个有限 $m\ge 2$ 的 $X_m$。还可以对同一挑战固定 $j,\mu,\nu$，再对各个有限长度分别造见证。

固定挑战。对每个极限高度 $H>\lambda$，在高度 $H$ 做一次双嵌入挑战，要求第一张图固定有序对 $(a,\lambda)$，沿用 $C$。把第一张图限制到 $V_\lambda$ 得到 $j$。第二张图 $f$ 满足

$$
\operatorname{crit}(f)=\mu,\quad f(\mu)=\kappa,\quad f(\nu)>H .
$$

可能的 $j$ 组成一个集合，所以有同一个 $j$ 适用于无界多个 $H$。否则把每个 $j$ 的高度界用替代公理统一界住，即得矛盾。

从只有 $j$ 的列开始。若已有 $j,i_1,\ldots,i_r$，选择上述 $H$ 高于所有已有目标高度。写 $f i_s$ 表示普通函数复合。新列取

$$
j,\quad f\restriction V_\lambda,\quad f i_1,\ldots,f i_r .
$$

新目标依次为 $\lambda,f(\lambda), f(\lambda_1),\ldots,f(\lambda_r)$。各复合都是初等嵌入，因为 $f$ 限制到旧目标上仍初等。第一处交叉由 $f(\mu)=\kappa$ 和 $f(\nu)>\lambda$ 给出。其余各处由对旧等式和不等式施行 $f$ 得到。各图固定 $\mu$ 以下的序数并移动 $\mu$。有限归纳完成证明。

注意每次加长时会改掉第二张图。这个论证没有给出按前缀递增的见证。

## 3　无限复合为什么更难

固定挑战和 $j$。考虑一列秩段初等嵌入 $f_r$，$r\ge1$，其临界点均为 $\mu$，且

$$
f_r(\mu)=\kappa,\qquad f_r(\nu)>\lambda .
$$

要求对每个 $1\le r\le n$，复合 $f_r\circ\cdots\circ f_n$ 能作用于序数 $\lambda$，即各步输入都属于相应定义域。则令 $i_n=(f_1\circ\cdots\circ f_n)\restriction V_\lambda$ 即可满足原交叉条件。这里放宽了第 2 节中的 $f_r(\nu)>\operatorname{ht}(\operatorname{dom} f_r)$，只要求越过最初的 $\lambda$。

**定理 2。** 存在这样的无限复合列，当且仅当存在某个 $\delta>\lambda$ 和初等自嵌入

$$
F:V_\delta\longrightarrow V_\delta,\qquad
\operatorname{crit}(F)=\mu,\quad F(\mu)=\kappa,\quad F(\nu)>\lambda .
$$

从右到左取所有 $f_r=F$。从左到右设

$$
d_{r,n}=(f_r\circ\cdots\circ f_n)(\mu),\qquad
D_r=\sup_{n\ge r}d_{r,n}.
$$

每行从 $\kappa$ 开始严格增加。由于 $d_{r,r+1}=f_r(\kappa)>f_r(\nu)>\lambda$，每个 $D_r>\lambda$。又

$$
d_{r,n}=f_r(d_{r+1,n})\ge d_{r+1,n}\quad(n>r),
$$

所以 $D_1\ge D_2\ge\cdots$，必有某个 $r$ 满足 $D_r=D_{r+1}=\delta$。

还需验证限制后的初等性。$f_1$ 限制到 $V_\mu$ 是恒等映射，目标为 $V_\kappa$，故 $V_\mu\prec V_\kappa$。对这对集合结构施行有限复合 $f_s\circ\cdots\circ f_n$ 得

$$
V_{d_{s,n}}\prec V_{d_{s,n+1}} .
$$

这里可逐个固定公式做相对化，避免在边界处预设有完整真值谓词。取 $s=r+1,r$，两行的并都是 $V_\delta$。对每个 $n>r$，$f_r$ 把第一行的 $V_{d_{r+1,n}}$ 初等嵌入第二行的 $V_{d_{r,n}}$。任意有限组参数都在某一段内，由初等链定理得到 $F=f_r\restriction V_\delta$ 正是所求。

**限制。** 若坚持第 2 节的强条件，每个 $f_r$ 都把 $\nu$ 送过自己的整个定义域，就不可能组成这样的无限复合列。因为上面的 $F$ 使 $f_r(\nu)<\delta$，而 $f_r$ 的定义域高度至少为 $\delta$。也可直接注意到相邻定义域高度会严格下降。原定义没有要求存在这些因子。

## 4　最小见证和一个共同的失败挑战

以下假设 $\kappa$ 是最小的 $X_\omega$ 见证。用到[双嵌入文稿第 4、5 节](crossing.zh-CN.md)的两个事实。

1. $V_\kappa\models\mathsf{ZF}$。
2. 对任意高度界 $B$，存在集合秩上的初等自嵌入 $e$，临界点为 $\kappa$ 且 $e(\kappa)>B$。具体取 $B<\tau<H$ 为极限高度，使第一张图 $j$ 固定 $\tau$，则 $e=i_1(j\restriction V_\tau)$。所以 $V_\kappa\prec V_{e(\kappa)}$。

给定 $\rho<\kappa$ 和 $V_\kappa$ 中的一个挑战，其成功性在 $V_\kappa$ 与外部之间绝对。外部若有完整见证，令 $e(\kappa)$ 高到容纳整列嵌入和验证所需的秩段，便可由初等性拉回。反向只需检查一列给定的集合映射，这对实际的极限秩段绝对。这里必须一次容纳整列。

每个不可数正则 $\rho<\kappa$ 都有外部失败挑战。令 $e(\kappa)$ 高到容纳它，$V_{e(\kappa)}$ 也看到失败。拉回“存在某个失败挑战”并利用上段的绝对性，得到真正失败的小挑战。于是

$$
V_\kappa\models\neg\exists\rho\,X_\omega(\rho).
$$

令 $b(\rho)<\kappa$ 是第一个失败的定义域高度，非不可数正则点取零。此函数在内外计算相同。

选任意高的极限 $\lambda$，使 $V_\lambda$ 已经包含 $\kappa$ 处每个高度 $<\lambda$ 的挑战的某个完整见证。这样的 $\lambda$ 无界。给定高度界，对界内所有挑战的最小见证秩取共同严格上界，迭代并严格增加，取 $\omega$ 步上确界即可。取 $C$ 为 $b$ 的闭合点组成的闭无界集，令 $j$ 固定 $C$。则 $\mu,\nu\in C$，故 $b(\mu)<\nu$。临界点 $\mu$ 正则不可数，因若有更短共尾序列则 $j$ 会逐项固定它却移动其上确界。

对这次挑战的任一完整见证写

$$
\kappa_n=i_n(\mu),\quad \nu_n=i_n(\nu),\quad
b_n=i_n(b(\mu)),\quad L=\sup_n\kappa_n .
$$

有 $\kappa_0=\mu,\ \kappa_1=\kappa$，且

$$
\kappa_n<\nu_n<\kappa_{n+1}<\lambda_n<\nu_{n+1}.
$$

**定理 3。** $L=\sup_n\lambda_n$，$\operatorname{cf}(L)=\omega$，并且

$$
V_{\kappa_n}\prec V_{\nu_n}\prec V_{\kappa_{n+1}}\prec V_L .
$$

$V_L$ 满足 ZF，认为不存在 $X_\omega$ 见证。对每个 $n\ge1$，它认为 $\kappa_n$ 的首次失败高度为 $b_n$，并且

$$
\lambda_{n-1}\le b_n<\nu_n .
$$

证明如下。$i_1$ 限制到 $V_\mu$ 给出 $V_\mu\prec V_\kappa$。用 $j$ 得到 $V_\nu\prec V_\kappa$，所以 $V_\mu\prec V_\nu$。施行 $i_n$ 并取初等链的并即得结论中的初等关系。$i_n\restriction V_\kappa$ 初等嵌入 $V_{\kappa_{n+1}}$，把 $\mu$ 的首次失败判断传给 $\kappa_n$，再传到 $V_L$。另一方面 $V_\lambda\models X_\omega(\kappa)$，故 $V_{\lambda_{n-1}}\models X_\omega(\kappa_n)$。每个高度严格低于 $\lambda_{n-1}$ 的挑战已在那里有完整见证，在 $V_L$ 中仍有效。最后由 $b(\mu)<\nu$ 得上界。

特别地，取 $V_\kappa$ 中 $\mu$ 处高度 $b(\mu)$ 的一个具体失败挑战，把它用 $i_1$ 搬到 $\kappa$。它在 $V_{\kappa_2}$ 失败，之后在每个更高的链段和 $V_L$ 都失败。外部则有解。

## 5　缺失的高度不能由后续交叉补齐

令 $G$ 为大于 $b_1+\omega$ 的最小极限高度，使 $V_G$ 已包含 $\kappa$ 处高度 $b_1$ 的每个挑战的某个完整见证。由替代公理存在。对任意固定的开头 $j,i_1$，所有合法无限续接都满足

$$
\lambda\le b_1<\nu_1<\kappa_2<\lambda_1< L<G .
$$

否则 $V_L$ 已包含所缺的见证。更一般地，若 $u:V_\theta\to V_\xi$ 初等，$\theta>L$，且 $u$ 固定 $\kappa,b_1$，则 $u(L)<G$。因为 $V_{u(L)}$ 仍认为这对参数有失败挑战。

**定理 4。** 区间 $(b_1,L]$ 不含外部真正的 almost supercompact 基数，因而也不含 almost extendible 基数。此处使用 [Goldberg 的定义及引理 2.6](https://arxiv.org/pdf/2106.05916#page=6)。

直接证明第一句。把 $(\kappa,b_1)$ 按先比较最大坐标、再按字典序的序数配对法编码为 $\gamma$。若 $\delta>b_1$ 是基数，$\gamma<\delta$，因为无限良序基数的平方与自身等势，在 ZF 中就成立。取足够高的极限 $\theta>G+\delta$，$V_\theta$ 看得到这对参数处所有挑战的成功。若 $\delta$ 是 almost supercompact，存在 $\bar\theta<\delta$ 和初等嵌入

$$
\pi:V_{\bar\theta}\longrightarrow V_\theta,\qquad \pi(\gamma)=\gamma .
$$

序数配对的解码绝对，故 $\pi$ 固定 $\kappa,b_1$。$V_{\bar\theta}$ 是极限秩，已包含这个高度的所有挑战。拉回上述成功判断便得到 $V_L$ 中缺失的见证，矛盾。

由此也可见内外差别有多大。双嵌入文稿第 5 节和 $V_\kappa\prec V_L$ 给出 $V_L$ 认为可扩展基数无界。它在 $b_1$ 以上认定的这些基数，在外部全都不可扩展。

## 6　反向构造的一个充分条件

**定理 5。** 设 $\Delta$ 是余终性大于 $\omega$ 的极限序数，$V_\Delta\models\mathsf{ZF}$。固定不可数正则 $\kappa<\Delta$。假设对任意 $\beta<\Delta$，都有两个初等自嵌入 $f,g:V_\Delta\to V_\Delta$，满足

$$
\operatorname{crit}(f)=\operatorname{crit}(g)=\kappa,\qquad
g(\kappa)>\beta,\qquad g\circ f=f .
$$

则 $V_\Delta\models X_\omega(\kappa)$。这里的 $f,g$ 在外部给出，无需属于 $V_\Delta$。

取 $V_\Delta$ 内的挑战 $(\lambda,a,C)$，令 $\beta=\lambda$。先解决它的 $f$ 像，即在 $f(\kappa)$ 处解决 $(f(\lambda),f(a),f(C))$。因为 $f$ 固定 $\kappa$ 以下的所有序数，$C\subseteq f(C)$，由闭性 $\kappa\in f(C)$。而 $g$ 固定 $f(\lambda),f(a),f(\kappa)$。所以可取

$$
i_0=g\restriction V_{f(\lambda)},\qquad
i_n=f^n\restriction V_{f(\lambda)}\quad (1\le n<\omega).
$$

临界点均为 $\kappa$，第一张图把它送到 $\nu=g(\kappa)>\lambda$。第 $n$ 张图的目标高度为 $f^{n+1}(\lambda)$，且对每个 $n\ge0$ 有

$$
i_{n+1}(\kappa)=i_n(f(\kappa)),\qquad
i_{n+1}(\nu)=f^{n+1}(\nu)>f^{n+1}(\lambda).
$$

第一式在 $n=0$ 时使用 $g(f(\kappa))=f(\kappa)$。因 $\operatorname{cf}(\Delta)>\omega$，这整列限制映射属于 $V_\Delta$。于是 $V_\Delta$ 看到像挑战有解，沿 $f$ 的初等性拉回即得原挑战有解。

实际上对每次挑战只需 $g$ 固定 $f(\lambda),f(a),f(\kappa)$ 三个对象。统一的等式 $g\circ f=f$ 使条件写起来更短。这是一个条件蕴含，没有从已知大基数推出该假设。若原原则可反驳，则上述两张图的假设也必可反驳。

## 7　尚未闭合的反证

若能从原交叉条件推出 $(b_1,L]$ 内必有一个外部 almost supercompact 基数，即得矛盾。更弱地，只要能把第 5 节中一个足够高的 $V_\theta$ 沿固定 $\kappa,b_1$ 的初等嵌入拉回到 $V_L$ 内即可。现有嵌入给出的初等性只在指定集合结构之间成立，不能把 $V_L$ 内的可扩展性当作外部可扩展性。

还有一个真正矛盾的改动。若额外要求在第 $\omega$ 步有 $i_\omega:V_\lambda\to V_\eta$，且 $i_\omega(\mu)=L$，则初等性要求 $L$ 正则不可数，而原来的整列已经在外部给出 $L$ 的可数共尾序列。由于 $\eta$ 是超过 $L$ 的极限高度，这列也属于 $V_\eta$。原定义只要求每个自然数下标处有图，没有这个极限步。
