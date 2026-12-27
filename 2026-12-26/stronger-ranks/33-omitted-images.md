# 33　两图的分歧会迫使哪些像离开种子生成集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [31](31-two-external-actions.md) 的 $u,v$，在同一传递结构 $H$ 上作用，并按 [32](32-uniform-coding.md) 令它们都固定类 $\Pi=(\pi_\alpha:\alpha<K)$。这只需将给定的类标记再加一项。写

$$
                      k=u(k)<v(k)=\ell,\qquad
                  t=u\restriction V_d=v\restriction V_d .
$$

两图在 $k$ 以下的序数上相同。下文的幂集在 $W'$ 中取，$\mathcal P(\alpha)$ 对于 $\alpha<K$ 都是 $H$ 的成员。

## 一　导出测度属于 $H$

令

$$
                   D_*=\{A\subseteq k:k\in v(A)\}.
$$

由于 $v\restriction\mathcal P(k)\in H$，故 $D_*\in H$。这里 $v$ 的临界点小于 $d$，没有称 $D_*$ 是 $k$ 完备的。它在 $H$ 的序数函数上具有弱正规性。若 $f$ 在 $D_*$ 下退缩，则 $v(f)(k)<k$，由 $v[k]=u[k]$ 在 $k$ 共尾，$f$ 在 $D_*$ 下有某个小于 $k$ 的常数上界。

对 $A\subseteq k$，有

$$
                            v(A)\cap k=u(A).
$$

事实上对每个 $\alpha<k$，[32 第三节](32-uniform-coding.md) 给出 $u(A\cap\alpha)=v(A\cap\alpha)$。用 $u[\alpha<k]$ 在 $k$ 共尾取并即可。又因为两图保持 $\Pi$，

$$
               D_*=\{\pi_k(x):x\in X,\ k\in\pi_\ell(t^+(x))\}.
                       \tag{1}
$$

## 二　不允许出现的像

定义

$$
                       T=\{v(f)(k): f\in H,\
                               \operatorname{dom}(f)=k\}.
$$

在 $(H,\in,\Pi)$ 中用有限个 $T$ 参数作唯一定义，所得结果仍在 $T$。这是逐点取唯一值再沿 $v$ 代入 $k$ 的计算。逐点定义时无唯一值的地方可填空集。所需的替代和分离由 [30 第二节](30-hereditary-small-model.md) 对类参数的结论保证。特别地 $k\in T$，每个 $v(x)$ 也属于 $T$。

**定理。** 有

$$
              u(D_*)\notin T,\qquad
              \forall\beta\in[\ell,K)\quad u(\beta)\notin T .
$$

若 $u(D_*)=v(w)(k)$，则对每个 $A\subseteq k$ 都有

$$
 \begin{aligned}
      A\in D_* &\iff u(A)\in u(D_*)\\
               &\iff v(A)\cap k\in v(w)(k)\\
               &\iff \{\alpha<k:A\cap\alpha\in w(\alpha)\}\in D_* .
 \end{aligned}
$$

在 $H$ 内按 $\alpha\in A\iff A\cap\alpha\notin w(\alpha)$ 递归，立即矛盾。

沿 $u$ 搬运 (1)，即可由 $k,u(\ell),u(t)$ 和类 $\Pi$ 定义 $u(D_*)$。而 $u(t)=v(t)\in T$。故 $u(\ell)\notin T$。若 $\ell<\beta<K$ 且 $u(\beta)\in T$，取 $x\in X$ 使 $\pi_\beta(x)=\ell$，则

$$
                     u(\ell)=\pi_{u(\beta)}(v(x))\in T ,
$$

仍矛盾。

## 三　一些直接限制

因为 $\ell=v(k)\in T$，有 $u(\ell)>\ell$。特别地，若尝试先要求两图有上述分歧，再要求较低图固定较高图在分歧点的像，就会直接冲突。更一般地，

$$
                   u[[\ell,K)]\ \cap\ v[K]=\varnothing .
$$

此式排除了不同下标得到相同值，强于只在同一下标比较两张图。

有时仅需一个局部版本。若 $\mathcal P(k)$ 可统一枚举，且 $u,v$ 保持该表在有关位置上的计算，第一项结论只需两图在 $X$ 上相同和 $v(A)\cap k=u(A)$。对角证明不使用 $[k,K)$ 后面每点已有分歧的前提。反过来，仅知道 $u,v$ 在所有 $\mathcal P(\alpha),\alpha<k$ 上作用一致，不能就把 $u(D_*)$ 当作一项已知的种子参数。它正好是被上述对角线排除的对象。
