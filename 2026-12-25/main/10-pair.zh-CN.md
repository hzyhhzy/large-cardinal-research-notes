# 10　两张图和一个读出等式

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

本篇先给出一个独立于博弈和重排的短原则，再说明它怎样接上[第 9 篇](09-two-directions.zh-CN.md)。所有结论均在 ZF 中作条件推导。

## 两张图

设 $u,v:V_\Delta\to V_\Delta$ 是初等自嵌入，有

$$
\kappa=\mathrm{crit}(u),\qquad
\lambda=u(\kappa)=\mathrm{crit}(v),\qquad
v\circ u=u\circ u .
$$

记 $\mu=u(\lambda)=v(\lambda)$，$\nu=u(\mu)=v(\mu)$，取 $\Delta>\nu+\omega$。要求存在 $F:\lambda\to V_\lambda$，满足一条读出等式

$$
\boxed{\qquad v(F)(\lambda)=u\restriction V_\lambda .\qquad}
$$

等式右侧是集合函数图，源为 $V_\lambda$。左侧是先搬运一列小对象，再在旧临界点处求值。

## 一张图读出整批参数

给任意 $x\in V_\lambda$，用 $f_x(\alpha)=F(\alpha)(x)$，在函数无定义处填 $\varnothing$，得到 $f_x:\lambda\to V_\lambda$。因 $v(x)=x$，

$$
v(f_x)(\lambda)=u(x).
$$

定义 $D_0(r)$ 表示第 9 篇 $B(r)$ 中只保留第一条的原则。即对每个 $\theta>r+\omega$、每个 $a\in V_\theta$，有初等图 $j:V_\theta\to V_\eta$，临界点为 $r$，$j(r)>\theta$，并且有 $f:r\to V_r$，$j(f)(r)=a$。另要求 $r$ 为封闭高度。

**定理。** 两张图的原则推出 $V_\lambda\models\mathrm{ZF}+D_0(\kappa)$。

**证明。** 临界点 $\kappa,\lambda$ 都是封闭高度，因为所有违反封闭性的函数都会出现在给定的高秩段内。对 $v$ 作限制得 $V_\lambda\prec V_\mu$，因为 $v$ 在 $V_\lambda$ 逐点恒等。这个集合满足关系可在 $V_\Delta$ 内正确计算。沿 $u$ 搬运得到 $V_\mu\prec V_\nu$。

取任意 $\kappa+\omega<\theta<\lambda$ 和 $x\in V_\theta$。在 $V_\nu$ 中，对参数 $u(\theta),u(x)$ 可用

$$
v\restriction V_{u(\theta)}:
V_{u(\theta)}\longrightarrow V_{v(u(\theta))}
$$

作见证。临界点为 $\lambda$，$v(\lambda)=\mu>u(\theta)$。目标高度 $v(u(\theta))<v(\mu)=\nu$。读出函数就是上面的 $f_x$。所用见证在 $V_\nu$ 中，因 $\nu$ 是极限高度，有限编码不会越界。存在判断由 $V_\mu\prec V_\nu$ 拉回 $V_\mu$，再沿初等图 $u:V_\lambda\to V_\mu$ 拉回 $V_\lambda$，正得到 $\theta,x$ 要求的见证。证毕。

## 与前一条路线相接

若再要求对每个 $Z\subseteq V_\lambda$ 有一套 $K_Z(h,\lambda)$，其每条轨道 $R$ 都满足 $\lambda\in v(R)$，则同一个证明给出

$$
\boxed{V_\lambda\models\mathrm{ZF}+B(\kappa).}
$$

理由是 $\lambda+\omega<u(\theta)$，每个 $R$ 都在相应限制图的定义域内。所有关于 $K$ 的见证和检验在 $\lambda+\omega$ 内可以编码。因此上述 $V_\nu$ 中的同一张见证还满足第 9 篇的第二条。没有附加轨道条件，现有证明仅给 $D_0$。

## 一条精确的否定结论

记 $U=\{X\subseteq\kappa:\kappa\in u(X)\}$，$W=\{X\subseteq\lambda:\lambda\in v(X)\}$。由于 $U\in V_\lambda$，读出等式给一个 $g:\lambda\to V_\lambda$ 使 $v(g)(\lambda)=u(U)$。任意 $X\subseteq\lambda$ 都满足

$$
X\in u(U)\iff
\{\alpha<\lambda:X\cap\alpha\in g(\alpha)\}\in W .
$$

这里只用 $v(X)\cap\lambda=X$。递归定义 $\alpha\in D\iff D\cap\alpha\notin g(\alpha)$，立即得到

$$
\boxed{W\ne u(U).}
$$

所以不能简单令 $v$ 等于 $u$ 对自身的通常应用。更具体地，若在足够大的限制上 $v\restriction V_{u(\gamma)}=u(u\restriction V_\gamma)$，其中 $\gamma>\kappa+\omega$，沿 $u$ 搬运 $U$ 的定义就得 $W=u(U)$，已经矛盾。排除的是这种构造，单凭 $vu=u^2$ 的直接计算只保证两种判断在 $u[\mathcal P(\kappa)]$ 上一致，不能据此认定全等。

## 尚待解决

能否有另外的因子 $v$，在 $u$ 的像上与通常应用相同，却允许读出？本篇没有得到相对一致性证明。这个短原则能独立导出跨任意目标的读出能力，但它本身是否能导出轨道条件仍然未知。
