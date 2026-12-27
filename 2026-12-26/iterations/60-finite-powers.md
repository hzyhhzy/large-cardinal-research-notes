# 全部有限次幂的可数完备种子及其模型

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [57](57-i1-bounded-ultrapower.md)、[59](59-bounded-tail-criterion.md)、[极限模型 54](../limit-models/54-small-complete-seeds.md)。取任意无限 $A=\{a_0<a_1<\cdots\}$，在 $M_A$ 内按稀疏系统取 $F=J_0^A$，$F_m=J_m^A$，$D_m=I_m^A|X_A$。以 $K_n=K_n^A$ 表示 [52](52-internal-seed-sets.md) 的内部定义。另取

$$
 T_n=\{F^{\circ n}(f)(c): f:V_\lambda\to X_A\text{ 属于 }M_A,\
                            c\in V_\lambda\}
                       \qquad(n<\omega).
$$

在 $M_A$ 中令 $b_n:M_A\to L(T_n)$ 是由 $F^{\circ n}|V_\lambda$ 给出的 57 有界种子超幂，$b_0$ 为恒等。

**定理。**

$$
 \begin{gathered}
       D_m^{-1}[K_n]=T_n\quad(m\ge n),\qquad
       K_n=\bigcup_{m\ge n}D_m[T_n]=b_n(X_*),\\
       X_*=K_0\supsetneq K_1\supsetneq K_2\supsetneq\cdots ,
         \qquad \bigcap_n K_n=R_A,\qquad K_n\prec X_* .
 \end{gathered}                                                       \tag{1}
$$

若 $A$ 余无限，$T=X_A$ 或 $T=X_*$，$t\in T$，则以 $t$ 为种子由 $F^{\circ n}$ 导出的超滤子

$$
       U_t=\{D\in\mathcal P^{M_A}(T):t\in F^{\circ n}(D)\}
$$

满足以下等价条件。

* 对 $M$ 仍可数完备，或对任意一个 $M_D$ 仍可数完备，其中 $D\supseteq A$ 且 $D\setminus A$ 无限。
* $t\in b_n(T)$，即分别属于 $T_n$ 或 $K_n$。
* 集中于 $M_A$ 中某个大小小于 $\lambda$ 的集合，等价地，集中于一个可良序集。
* 可延拓到 $M$ 中 $T$ 上的可数完备超滤子。

这些条件成立时，$U_t\in M_A$，并且直接由 $b_n$ 和种子 $t$ 导出。第一项的可数完备性是对外层模型中实际出现的该超滤子成员列检验非空交。

## 1. 各阶段的拉回

有 $I_0^A=I_n^A\circ F^{\circ n}$。故

$$
                    D_n(z)\in R_A\iff z\in T_n .
                                                                    \tag{2}
$$

具体地，$D_n(z)=I_0^A(f)(c)$ 允许 $c\in Y$，对固定 $f:V_\lambda\to X_A$ 问这样的 $c$ 是否存在。将 $I_0^A(f)$ 写为 $I_n^A(F^{\circ n}(f))$，由初等性反映即得。

给 $b\in X_*$，取 $m\ge n$ 足够大使 $b\in I_{a_m}[X]\cap D_m[X_A]$。若 $b=D_m(z)$，则 [52 式 (4)](52-internal-seed-sets.md) 和 59 式 (2) 给

$$
   b\in K_n \iff p^A_{n,m}(b)\in R_A
             \iff D_n(z)\in R_A
             \iff z\in T_n .
$$

这里 $p^A_{n,m}$ 是第 $n$ 项到第 $m-1$ 项保留根的升序复合。

现在降低 $m$。对 $j\ge n$，有

$$
                 F_j|V_\lambda=F^{\circ n}(F_{j-n}|V_\lambda)\in T_n .
$$

由 $T_n\prec X_A$ 及自然延拓作用和唯一原像，

$$
             z\in T_n\iff F_j(z)\in T_n .
$$

因此 $D_j=D_{j+1}\circ(F_j|X_A)$ 给出 (1) 的每个固定 $m$ 上的公式。得并集表示，且右边各项都是 $X_*$ 的初等子结构，随 $m$ 递增。由 57 的 $T_n\supsetneq T_{n+1}$，在同一 $D_m$ 下取像便得 $K_n\supsetneq K_{n+1}$。又 52 给出 $K_n$ 对每个输入逐点最终等于 $K_\infty^A$，故交即 $R_A$。

## 2. 有界种子超幂的像

$M_A$ 中 $Y$ 可用 $\lambda$ 枚举。故 $Y$ 和各张 $D_m|V_\lambda$ 的传递闭包大小至多为 $\lambda$，可由 $X_A$ 中良基外延关系的平坦码坍缩得到。$b_n$ 和 $F^{\circ n}$ 在这些码上一致，坍缩绝对，故

$$
          b_n(Y)=Y,\qquad b_n(D_m)|V_\lambda=D_{m+n}|V_\lambda .
$$

这里用 $F^{\circ n}$ 使稀疏系统各阶段映射后移 $n$ 步。在 $M_A$ 中 $D_m$ 作用于 $X_A$ 的规则是低图的自然延拓。于是

$$
             b_n(D_m)=D_{m+n}|T_n .
$$

对 $X_*=\bigcup_{m<\omega}D_m[X_A]$ 施 $b_n$，得 $b_n(X_*)=K_n$。特别 $K_n$ 正是 $L(T_n)$ 中的相应极限底集。

用 57 的超幂表示有因子

$$
      e_n:L(T_n)\longrightarrow M_A,\qquad e_n b_n=F^{\circ n},
         \quad e_n(b_n(f)(c))=F^{\circ n}(f)(c)
                                  \quad (c\in V_\lambda).
$$

它逐点固定 $T_n$ 和 $Y$，从而逐点固定 $K_n$ 的成员。对 $Y$ 的断言也可由 $M_A$ 中用 $\lambda$ 枚举 $Y$ 的函数 $f$ 得到，$b_n(f)=F^{\circ n}(f)$ 由同一码论证。

## 3. 种子

以下取 $A$ 余无限。由 50、51、52，$X_*$ 上的可数完备性等价于 $t\in K_n$，而 $X_A$ 上的可数完备性等价于 $D_n(t)\in K_n$，即 $t\in T_n$。这也适用于任一无限补位的检验。

$t\in b_n(T)$ 时，由 §2 中的因子，$U_t$ 与 $b_n$ 导出的超滤子相同，故属于 $M_A$。又有 $f:V_\lambda\to T$、$c\in V_\lambda$ 使 $t=F^{\circ n}(f)(c)$。取 $\alpha<\lambda$ 使 $c\in V_{F^{\circ n}(\alpha)}$。则 $f[V_\alpha]\in U_t$ 给出小集合。反向从小集合经枚举也给该表示。由于底集参数固定，且 $F^{\circ n}$ 在 $\lambda$ 以下共尾，该推理也包括 $n=0$。

集中于可良序集即有可数完备延拓，完全同 ad 54 §4。把该集用 $\delta<\Theta$ 枚举后，只需 $F^{\circ n}|\delta$ 在 $M_A$ 内，此点由 [极限模型 44 §2](../limit-models/44-sparse-seed-incompleteness.md) 对有限幂仍成立。用 [极限模型 15](../limit-models/15-sparse-ultrafilters.md) 延拓该序数投影，再推回即可。延拓显然保证第一项，所有等价得证。

对余有限 $A$，$M_A=M$，原始交非空检验失去区别作用。(1) 的结构性结论仍然成立。
