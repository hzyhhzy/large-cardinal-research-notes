# 逐层保留一个元素的有界种子表示

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

本稿同时使用三套系统。用 $B_n$ 表示第 $n$ 层，$i_{n,m}$ 表示相应迭代映射，$B_\omega$ 表示直极限，$W=\bigcap_{n<\omega}B_n$。可取

* [67](67-i2-choice-degrees.md) 中 I2 所得的 $\mathcal V_n$ 和标准延伸子迭代；
* [62](62-i1-intersection.md) 中 I1 所得的 $M_n=L(T_n)$ 和有界种子超幂；
* [63](63-two-low-parts.md) 中 I0 的稀疏系统 $P_n=L(T_n)$，此时 $B_0=M_A$，$B_\omega=L_A$。

写 $u_n=i_{n,n+1}|V_\lambda$，$\kappa_n=\operatorname{crit}u_n$，按当前系统编号。第三种情形的 $\kappa_n$ 对应于原塔的 $\kappa_{a_n}$。令

$$
 \lambda'=i_{0,\omega}(\lambda),\qquad
       Y'=V_{\lambda'}^{B_\omega},\qquad
       \lambda_j=i_{0,\omega}(\kappa_j),\qquad
       x_m=\bigcup_{\eta<\lambda}i_{m+1,\omega}(u_m|V_\eta).
$$

这里仅对各段应用 $i_{m+1,\omega}$。整张 $u_m$ 不在 $B_{m+1}$，也不假设 $x_m\in B_\omega$。在第三种情形 $Y'=Y$、$x_m$ 是原列的 $x_{a_m}$。对任意 $d\in\omega^\omega$ 取

$$
              r_d(m)=x_m|V_{\lambda_{d(m)}}^{B_\omega}.
                                                                    \tag{1}
$$

各项属于 $Y'$。在三种情形下每个 $r_d$ 均属于 $W$，因为每层都能计算尾部，有限缺项属于 $B_\omega$。整族作为实际函数 $d\mapsto r_d$ 不作此断言。

**定理。** 对任意 $z\in W$，存在 $d\in\omega^\omega$ 和一张表 $\langle G_m:m<\omega\rangle\in B_\omega$，每个 $G_m$ 的域为 $(Y')^m$，使

$$
                 i_{m,\omega}(z)=G_m(r_d|m)
                                    \qquad(m<\omega).
                                                                    \tag{2}
$$

而且，若在 $B_0$ 中给定 $\theta<\kappa_0$ 和一列 $z_\xi\in W$，则可使对应的**整列表** $\langle\vec G^\xi:\xi<\theta\rangle$ 属于 $B_\omega$，同时 $\langle d_\xi:\xi<\theta\rangle\in V_\lambda$。所给定的 $\langle z_\xi:\xi<\theta\rangle$ 未必属于 $W$。

## 1. 随阶段增长的初等子结构

对有限前缀 $d|m$，置

$$
  e_j=u_j|V_{\kappa_{j+1+d(j)}}\quad(j<m),\qquad
       t_j^m=i_{j+1,m}(e_j).
$$

这些 $e_j,t_j^m$ 都在 $V_\lambda$。令

$$
   \mathscr H_m=
       \{i_{0,m}(f)(t_0^m,\ldots,t_{m-1}^m):
              f:V_\lambda^m\to B_0\text{ 是 } B_0\text{ 中的函数}\}.
$$

包括 $\mathscr H_0=B_0$。有 $\mathscr H_m\prec B_m$，因为在 $B_0$ 上对 $V_\lambda^m$ 中使存在前提成立的输入逐个选取见证，再取像求值即给 Tarski–Vaught 判据。只用 $B_0$ 的 $\lambda$ 选择。对于 $L(V_{\lambda+1})$ 的情形，这由与外部 ZFC 同底集、序数定义码和将 $\lambda$ 长底集参数列平坦编码得到。在稀疏情形沿稀疏映射搬运。

其中 $\mathscr H_m$ 含 $i_{0,m}[B_0]$，特别含 $u_m$ 和 $\lambda$，也含各个 $t_j^m$。不论怎样再选一个 $d(m)$，总有

$$
           i_{m,m+1}[\mathscr H_m]\subseteq\mathscr H_{m+1}.
$$

由表示直接把最后一个输入忽略即可。

## 2. 只用一段新种子把 $z$ 留在下一层

设 $z\in\mathscr H_m$，并且 $z\in W$。后者给出 $z\in B_{m+1}$。故在 $B_m$ 中存在 $f:V_\lambda\to B_m$、$c\in V_\lambda$ 使

$$
                       z=i_{m,m+1}(f)(c).
$$

此式是 $B_m$ 内的一阶断言，只需参数 $z,u_m,\lambda$。单步映射由其生成低图定义。I2 情形用从低图取出的同一标准有界种子延伸子。由 $\mathscr H_m\prec B_m$，可取 **$f,c\in\mathscr H_m$**。

选 $d(m)$ 足够大使 $c\in V_{\kappa_{m+1+d(m)}}$。此时 $i_{m,m+1}(c)$ 和 $e_m$ 都在 $\mathscr H_{m+1}$，且

$$
                       e_m(c)= i_{m,m+1}(c).
$$

因此在该初等子结构中求唯一原像，可知 $c\in\mathscr H_{m+1}$。又 $i_{m,m+1}(f)\in\mathscr H_{m+1}$，故 $z\in\mathscr H_{m+1}$。从 $m=0$ 起归纳，得到一列 $d$ 使每个 $m$ 都成功。可以逐步选取满足 $z\in\mathscr H_{m+1}$ 的最小下标，因有限次迭代和有界种子表示均在 $B_0$ 中可定义。

## 3. 把有限表示送到同一个极限

在 $B_0$ 内同时为 $m<\omega$ 取到表示函数 $f_m$，使

$$
                z=i_{0,m}(f_m)(t_0^m,\ldots,t_{m-1}^m).
$$

由 $i_{j+1,\omega}(\kappa_{j+1+d(j)})=\lambda_{d(j)}$ 得

$$
          i_{m,\omega}(t_j^m)=i_{j+1,\omega}(e_j)=r_d(j).
$$

故 $\vec G=i_{0,\omega}(\vec f)$ 给出 (2)。若有给定的 $\theta$ 长列，使用 $B_0$ 的 $\lambda$ 选择统一取得 $\theta\times\omega$ 张表示函数，再将整表送到直极限。因为 $\theta<\kappa_0$，每个表格下标不动。每行的 $d$ 合为秩小于 $\lambda$ 的一张表即可。

## 4. 对最低一层的直接推论

对 $z\in V_{\lambda+1}^W$，公式 (2) 给出

$$
                   z=\bigcup_m\bigl(G_m(r_d|m)\cap V_{\kappa_m}\bigr),
                                                                    \tag{3}
$$

因为 $i_{m,\omega}$ 逐点固定 $V_{\kappa_m}$。$\vec\kappa$ 可由 $r_d$ 读出，每个 $x_m$ 的临界点为 $\kappa_m$，而 $\lambda_{d(m)}\ge\lambda>\kappa_m$。故在 I0 的稀疏情形，

$$
          T_\infty=
              \bigcup_{d\in\omega^\omega}
                   V_{\lambda+1}^{L(R_A,r_d)} .
                                                                    \tag{4}
$$

I1 情形同样把 $R_A$ 换为 $V_{\lambda'+1}^{B_\omega}$。这些模型按 $d\le^* e$ 递增，因为从 $r_e$ 可截取 $r_d$ 除有限项外的全部项，有限缺项已在 $B_\omega$。本稿不声称逆向包含判据或模型之并等于整个 $W$。
