# 单个公共因子检验与交换投影完全等价

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

用 [59](59-commuting-quotients.md)、[92](92-finite-common-outputs.md)、[93](93-block-subsequence-intersection.md)。令 $\mathsf C$ 表示在 $G$ 中不存在 $Q^m$ 的非主推前与 $Q$ 交换，其中 $1\le m<\omega$，推前的目标集合任意。

对每个 $m\ge1$，取长度为 $m+1$ 的连续组。每组首位为公共因子，其余全部为输出。令

$$
  a_n=(m+1)n,\quad A_m=\omega\setminus\{a_n:n<\omega\},
  \qquad
     p_{n,j}=x_{a_n}^+(x_{a_n+1+j})\quad (j<m).
$$

全部输出按顺序列为 $\vec p^{\,m}$。则

$$
 \boxed{\quad
     \mathsf C\quad\Longleftrightarrow\quad
     (\forall m\ge1)\quad G[\vec p^{\,m}]\cap M_{A_m}=G.
        \quad}                                                    \tag{1}
$$

等价地，93 式 (2) 对所有分组和所有原坐标子列成立。按 93 式 (1)，不论 $\mathsf C$ 成立与否，(1) 右边各交都与 $G$ 具有完全相同的序数集。

## 1　从交换推前制造两个读法

反设 $\mathsf C$ 失败。由 59 §3，以等价类代替函数值，取

$$
          f:X_*^m\longrightarrow T,\qquad f,T\in P,\quad
               T=\operatorname{ran} f,\qquad U=f_*Q^m
$$

使 $U$ 非主且与 $Q$ 交换。即便原函数只在 $Z^m$ 上给出，也可先补为全函数。所用等价关系是 $X_*$ 的有限幂的子集，故在 $P$ 中。写 $q=q_0$，其在 $P$ 上为 $k$，种子 $a=k|W$。

因 $q[T]=q(f)[q[X_*^m]]$，它作为集合属于 $G_1$。右侧所需逐点像用 $a^+=q|X_*$ 取得。由 [14 §2](14-prikry-commutation.md) 得 $q[T]\in q(U)$。在 $G$ 中取

$$
                        F=q(f),\qquad g=(k|T)\circ f .
$$

两者定义域均是 $X_*^m$。则

$$
             (Qz)(Q^mu)\quad F(z^+\circ u)=g(u).                  \tag{2}
$$

用第一变量的种子直接验证。在 $G_1$ 中，对 $q(Q)^m$ 几乎所有 $u$，有 $F(u)\in q[T]$，写成 $F(u)=q(t)$，其中 $t\in T$。于是

$$
 \begin{split}
      q(F)(a^+\circ u)
        &=q(F)(q(u))=q(F(u))=q(q(t))\\
        &=q(k(t))=q(k|T)(q(t))=q(g)(u).
 \end{split}
$$

这里 $u\in X_*^m$ 同时也是 $G$ 中的元组，且 $t\in P$。因 $g_*Q^m$ 非主，(2) 已经说明不能无条件地把 92 中的线性可排要求删掉，除非另行证明 $\mathsf C$。

## 2　共同的新对象

写 $u_n=(x_{a_n+1+j}:j<m)$，令 $y_n=f(u_n)$。显然 $\vec y\in M_{A_m}$。由 71 式 (1) 对 (2) 的准确尾判据，充分晚的 $n$ 均有

$$
                         k(y_n)=F((p_{n,j})_{j<m}).
$$

所以沿 $k|T\in G$ 唯一反读，补回有限多个地面项，得 $\vec y\in G[\vec p^{\,m}]$。而 $\vec y\notin G$，因为任何给定的 $\vec b\in G$，在第 $n$ 组要求 $f(u_n)\ne b_n$ 是积大条件。包含全部这些要求的序列从某个阶段起在相应初等子类中，故实际列最终与它逐项不同。

因此 $\mathsf C$ 的失败排除 (1) 右侧。正向由 93 式 (2) 直接给出，因为每个 $S_i$ 都含一个未保留的首位。一般分组的等价也随之成立。

## 3　可数选择的一个等价检验

(1) 也等价于每个所列的交都对本身含有的可数列非空 $X_*$ 子集提供一个共同选择函数。若 $\mathsf C$ 成立，用 $G$ 的可数选择即可。若失败，上一节给的 $\vec y$ 在两个模型内都给出

$$
                      \langle f^{-1}[\{y_n\}]:n<\omega\rangle .
$$

每项非空且为 $X_*^m$ 的子集，有限元组可打包成单个 $X_*$ 成员。若存在同时属于两模型的选择列，则用 $P$ 内对 $W$ 的良序给它编码成序数集，按 (1) 后的无条件结论，这个码在 $G$，故 $\vec y\in G$，矛盾。这个表述不需要预设两个模型的交本身满足全部 ZF 公理。

目前没有证明 $\mathsf C$ 成立或失败。上述等价把问题限定在仅有一个公共因子、其余位置全部保留的特定两类扩张的交。
