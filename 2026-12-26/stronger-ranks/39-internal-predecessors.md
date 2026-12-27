# 39　同一种支撑规则可以降到种子生成集内

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [37](37-all-bounded-predicates.md) 选取的 $u,v,k,\ell,D_*$，在 [36](36-the-seed-cut.md) 的结构中写

$$
     \mu=\min\{\beta:u(\beta)\notin T\},\qquad
     \gamma=\min\{\beta:u(\beta)\ge\ell\},\qquad
     b=\min\{\mu,\gamma\}.
$$

由 [33](33-omitted-images.md) 的 $u(\ell)>\ell$，有 $k<b\le\ell$。仍用 $H_\alpha=E[\alpha\times X]$。

## 一　第二个截断

除了 36 的两式，还有

$$
      H_\gamma=\{x\in H:u(x)\in H_\ell\},\qquad
      H_b=\{x\in H:u(x)\in H_\ell\cap T\}.
          \tag{1}
$$

取 $x$ 在 $E$ 中的最小序数下标 $\rho(x)$。由 $H_\ell$ 的初等性和传递性，$u(x)\in H_\ell$ 当且仅当 $u(\rho(x))<\ell$。这给出第一式，第二式再用 36。右侧两个集合均包含 $X$ 的每个成员，且对给定类参数的唯一定义封闭。仍按 36 的最小下标取见证法，它们都是传递初等子结构，序数分别恰为 $\gamma,b$。没有用到两者正则。

## 二　同类超滤与低处系数表

称 $B$ 通过检验，若它是 $k$ 上的弱正规超滤，包含全部闭无界集，并满足 [37](37-all-bounded-predicates.md) 的 (1)。还可加上 37 所得的那段完备性。这个检验以 $k$ 和 $\mathfrak H$ 的给定类为参数在 $H$ 中表述。对任意 $Y\subseteq H_k$ 的量词及所需的图量词在 $H$ 中正确，因为每个这样的 $Y$ 和每张 $H_k$ 的自图都属于 $H$。

由 37 有一张通过的 $D_*$。由 (1) 和初等性，在 $H_b$ 内也有一张 $B$ 在 $H$ 中通过。更一般地，给定任何 $H_b$ 参数的同类存在要求，只要它在 $H$ 中对 $D_*$ 成立，就可另找 $H_b$ 内的见证。

按 (1) 有

$$
                 u(B)=v(w)(k)\in H_\ell=v(H_k)
$$

其中 $w\in H$，定义域为 $k$。于是 $\{\alpha<k:w(\alpha)\in H_k\}\in D_*$。在例外处改为空集，不改变在种子 $k$ 处的值，故可要求 $w:k\to H_k$。由 [38 第三节](38-ordinal-closure.md)，

$$
           u(w)=v(w)\restriction k,\qquad u(B)=v(w)(k).
               \tag{2}
$$

对每个 $A\subseteq k$ 有

$$
                 A\in B\quad\Longleftrightarrow\quad
        \{\alpha<k:A\cap\alpha\in w(\alpha)\}\in D_*,
$$

见 [36 第三节](36-the-seed-cut.md)。沿 $v$ 搬运以种子为高度的检验，还得 $D_*$ 几乎处处 $w(\alpha)$ 通过同一检验的 $\alpha$ 版本。这里 $\mathfrak H_\alpha$ 用给定类的限制，$d$ 固定。

## 三　搬运一个保持系数表的低图

设 $j$ 为 $(\mathfrak H_k,w)$ 的初等自图，其中 $w$ 作图谓词，且

$$
                          F_j=\{\alpha<k:j(\alpha)=\alpha\}\in D_* .
$$

有这样的 $j$，因为 $w$ 的图用序偶编码为 $H_k$ 的子集，可以应用 37。

令 $r=v(j)$。这是 $(\mathfrak H_\ell,v(w))$ 的初等自图。由 $F_j\in D_*$，有 $r(k)=k$。因此 $r$ 固定 $H_k$，保持 $v(w)\restriction k=u(w)$，还固定 $v(w)(k)=u(B)$。关于谓词保持的最后一步可直接从对 $v(w)$ 的图中序偶 $(k,v(w)(k))$ 的保持以及值的唯一性得到。

若取满足这些低处条件的最小临界点，沿 $u$ 搬运会把条件 $F_j\in D_*$ 换成 $F_j\in u(D_*)$。上面只得到 $r$ 固定 $u(B)$。这一区别不能由 (2) 消去，因为 $D_*\notin H_\mu$。
