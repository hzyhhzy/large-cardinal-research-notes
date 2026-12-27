# 五股特殊辫的高度可以到六

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)
>
> 这是关于有限应用项高度的反例草稿。有限计数见 [32](32-bounded-counts.md)。

[Dehornoy, *Strange questions about braids*, §1.3](https://dehornoy.lmno.cnrs.fr/Papers/Dgb.pdf#page=7) 的问题 1.12 问每个属于 $B_n$ 的特殊辫是否必有高度至多 $n$。下例给出否定答案。本文不判断是否已有其它解答。这里只需左分配和一个模 $5$ 的矩阵，不依赖大基数。

沿用 [29](29-braid-criterion.md) 的特殊辫记号，写 $x=1$ 为单位辫，$a\cdot b=a\,s(b)\sigma_1s(a)^{-1}$ 是应用，普通辫积以并列表示。树的高度从 $x$ 高度一开始，每次应用取两子树较大高度再加一。特殊辫的高度为所有表达式高度的最小值，与原文 §1.3 定义一致。记

$$
           u=x\cdot x,\quad v=x\cdot u,\quad w=x\cdot v,\quad
           c=u\cdot x,\quad d=c\cdot u .
$$

于是 $u,v,w$ 分别为 $\tau_1,\tau_2,\tau_3$，其中 $\tau_i=\sigma_i\cdots\sigma_1$。

**反例。** 取

$$
               T=(w\cdot u)\cdot(d\cdot u).
               \tag{1}
$$

则 $T\in B_5$ 且 $\operatorname{ht}(T)=6$。

## 1. 只需五股

左分配给出

$$
       u\cdot u=v,\qquad u\cdot v=v\cdot v=w,\qquad
       c\cdot c=v,\qquad c\cdot v=w,\qquad u\cdot c=v\cdot c.
$$

例如 $c\cdot v=(u\cdot x)\cdot(u\cdot u)=u\cdot(x\cdot u)$，末式用 $c=u\cdot x$。从而

$$
 \begin{aligned}
     d\cdot v
       &=(c\cdot u)\cdot(c\cdot c)
        =c\cdot(u\cdot c)=c\cdot(v\cdot c)
        =(c\cdot v)\cdot(c\cdot c)=w\cdot v ,\\
     T\cdot T
       &=(w\cdot u)\cdot\big((d\cdot u)\cdot(d\cdot u)\big)
        =(w\cdot u)\cdot(d\cdot v)\\
       &=(w\cdot u)\cdot(w\cdot v)
        =w\cdot(u\cdot v)=w\cdot w=\tau_4 .
 \end{aligned}
$$

再由左分配，$T\cdot\tau_4=T\cdot(T\cdot T)=\tau_4\cdot\tau_4=\tau_5$。由上述原文命题 1.10，$T\in B_5$。

## 2. 高度五仍不能表示

式 (1) 有高度六。辫的指数和 $\epsilon$ 满足 $\epsilon(x)=0$ 和 $\epsilon(a\cdot b)=\epsilon(b)+1$。因此 $\epsilon(T)=3$。若 $T$ 有高度至多五的式子，则 $T=a\cdot b$，其中 $a,b$ 的高度至多四，且 $\epsilon(b)=2$。

记

$$
              e=x\cdot c,\qquad f=u\cdot c,\qquad
              g=v\cdot x,\qquad h=c\cdot x .
$$

高度至多三的项只有 $x,u,v,c$ 这些可能值。它们的应用由第 1 节的等式及 $v\cdot u=(x\cdot u)\cdot(x\cdot x)=e$ 给出。

$$
\begin{array}{c|cccc}
 \cdot &x&u&v&c\\\hline
 x &u&v&w&e\\
 u &c&v&w&f\\
 v &g&e&w&f\\
 c &h&d&w&v
\end{array}
$$

故 $a$ 只有下表给出的十种可能，$b$ 只有 $v,e,f,d$ 四种可能。

取 $\mathbb F_5$ 上的矩阵表示 $M$，将 $\sigma_i$ 送到在第 $i,i+1$ 个坐标上作用为

$$
                 \begin{pmatrix}4&2\\1&0\end{pmatrix}
             \qquad\text{且逆矩阵块为}\qquad
                 \begin{pmatrix}0&1\\3&3\end{pmatrix}
$$

的矩阵，其余为恒等。这是未约化 Burau 表示的 $t=2$ 取值，也可以直接在三个相邻坐标上检验辫关系。令 $S(A)=1\oplus A$，各矩阵右下都可以补恒等块。直接用

$$
             M_{a\cdot b}=M_a\,S(M_b)\,M_{\sigma_1}\,S(M_a^{-1})
$$

取第二行第二列（从一开始编号），得到下表。

$$
\begin{array}{c|cccc}
 (M_{a\cdot b})_{22}&v&e&f&d\\\hline
 x&0&0&0&0\\
 u&0&0&0&0\\
 v&0&0&0&4\\
 w&0&0&0&4\\
 e&0&0&0&4\\
 c&0&4&0&4\\
 f&0&4&0&0\\
 g&3&0&0&0\\
 h&4&0&4&0\\
 d&0&3&4&0
\end{array}
\qquad
 M_T=
 \begin{pmatrix}
 1&3&2&0&0\\
 1&1&4&0&0\\
 3&2&4&2&0\\
 2&4&3&0&2\\
 0&2&4&0&0
 \end{pmatrix}.
$$

右边 $M_T$ 的同一项为一，左表从未出现一。故高度五不够。这里只用相等辫必给相等矩阵，无须表示忠实。右矩阵还表明 $T\notin B_4$。

## 3. 对原始嵌入的意义

把 $x$ 解释为 $j$，则 (1) 给出 $J_4$ 的应用平方根。由 Laver 自由性及 [Dehornoy 命题 1.1](https://dehornoy.lmno.cnrs.fr/Papers/Dgb.pdf#page=3)，它不同于一切高度至多五的项。故不能靠枚举高度不超过 $r+1$ 的项穷尽 $J_r$ 的纯项根。由 29 §3，此例还给出一个不同的四元测度投影。

这个结论本身不回答固定股数时特殊辫是否只有有限个，也不涉及 I0 或 I1 的不一致性。
