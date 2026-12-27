# 105　同一批 07 图在每个方块内的四条边相容

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

假定 [103](103-two-jumps-and-a-square-of-actual-embeddings.md) 的 $\mathsf{Grid}(d,\Gamma,q)$，仍记 $D=U_q$。对一张方块 $t$ 用 $a,\gamma,r$ 表示它的两个低处高度和横图。于是 $t(a)=d,\ t(\gamma)=\Gamma,\ t(r)=q$。

## 一　全体许用图

取

$$
      i:V_a\prec V_a,\qquad F_i\in U_r=U_t .
$$

则以下四张自图都由这同一张 $i$ 产生：

$$
               i,\qquad r(i),\qquad t(i),\qquad
                               t(r(i))=q(t(i)).
$$

它们分别作用在 $V_a,V_\gamma,V_d,V_\Gamma$。按这个顺序，每一张图都是后一张的实际限制。

从 $V_a$ 到两个较高模型的限制由临界点和固定点条件得出。$r(i)=t(i)\restriction V_\gamma$ 因 103 式 (1) 可对图形 $i\subseteq V_a$ 使用，且 $t(i)$ 固定 $\gamma$，后者用 $\gamma\in t(F_i)$。最后 $t(F_i)\in D$，故 $q(t(i))$ 固定 $d$，在 $V_d$ 上限制成 $t(i)$。

沿四条初等边也相容。给 $p$ 为其中一条边，$j$ 为相应较低自图，在第一幂集上有

$$
                            p\,j^+=p(j)^+\,p .
$$

这是因为 $j^+$ 按有界截段取像再取并定义。四张图的普通复合与应用等式同样沿各边初等搬运。在 $V_{a+\theta}$ 上还可同时使用 [88](88-coherent-cover.md) 的作用表，见 104 第五节。

## 二　同一原族的三个真实截段

给定 $P(d,D)$ 的任一响应 $K$，取 $t$ 的像含 $K$，并令

$$
             K=t(K_0),\qquad H=q(K)=t(r(K_0)).
$$

由初等性 $K_0$ 是 $a$ 处满足两式、跳点集属于 $U_r$ 的族。共同临界点 $\lambda<a$ 不变。由重复种子及 $S_K\in D$，

$$
                            a,\gamma,d\in S_H .
$$

实际有

$$
  K_0=H_{<a}\restriction V_a,\qquad
  r(K_0)=H_{<\gamma}\restriction V_\gamma,\qquad
  K=H_{<d}\restriction V_d .
                                                               \tag{1}
$$

其中 $H_{<x}$ 指首跳严格小于 $x$ 的成员，截段逐个作。这里使用完整集合的像，不能把 $r(K_0)$ 仅当成 $r[K_0]$ 的逐点像。

证明。用 [09 第一节](09-external-coding.md) 的规范外码。每个成员的码由下一严格更高跳点 $b$ 和它在 $V_b$ 上的限制组成，关系表记下有效码和求值。令 $C_0\subseteq V_a$ 为 $K_0$ 的外码。$K,r(K_0),H$ 分别由

$$
             t(C_0),\qquad r(C_0),\qquad q(t(C_0))
$$

编码。它们在相应秩段上的截断恰是较低外码，由临界点和 103 式 (1) 得到。因此 $S_H$ 在三个高度下的截段都共尾，各较低成员的规范码也正是高处所有较早成员的规范码。对每个较早成员，高度本身被固定，因为该高度是 $S_H$ 的跳点。查看求值关系便得 (1)。

## 三　一批谓词的六条真实转移

现从一个给定方块出发，给定 $V_a$ 编号的一批 $X_\ell\subseteq V_a$。用一个谓词 $X\subseteq V_a$ 编码整批，按 $P(a,U_r)$ 取 $K_0$ 保持 $X$。取上节的 $K,H$。那么 $H$ 保持 $q(t(X))$，跳点包括 $a,\gamma,d$ 并无界于 $\Gamma$。

取任一跳点 $c>d$，在 $a,\gamma,d,c$ 四个位置各取 $H$ 中任一成员 $j_x$。对 $x<y$ 令

$$
                            e_{xy}=j_x\cdot j_y .
$$

每一张都是 $V_\Gamma$ 上的真实自图，临界点 $x$，将 $x$ 送到 $y$。它保持 $q(t(X))$。因 $\ell\in V_a$，该指标被所有 $e_{xy}$ 固定。置

$$
       A_a^\ell=X_\ell,\qquad A_\gamma^\ell=r(X_\ell),\qquad
       A_d^\ell=t(X_\ell),\qquad
       A_c^\ell=q(t(X_\ell))\cap V_c .
$$

这正是共同高谓词的第 $\ell$ 个截面在四个高度上的截段。因此

$$
          \boxed{\quad e_{xy}(A_x^\ell)=A_y^\ell
                 \qquad(x<y,\ \ell\in V_a).\quad}                \tag{2}
$$

同时由 08 的三角等式，同一选择的各条 $e_{xy}$ 在第一幂集上按复合相容。这四个位置只须有限次选择，而对任何更高 $c$ 都可用同一个 $H$。

从上端指定任一批 $(Y_\ell:\ell\in V_d)$ 也可操作。用 104 式 (4) 选取覆盖其整批图码的方块，就有 $Y_\ell=t(Y_\ell\cap V_a)$ 对 $\ell\in V_a$ 成立。因此对 $D^2$ 几乎所有 $(a,\gamma)$，(2) 能处理其相应低段。在这里每个方块可另取 $H$，没有在所有方块上统一选族。

## 四　还可同时运输较高秩的小对象

若 $y$ 的传递闭包连同 $y$ 可由 $V_a$ 的子集满射覆盖，可用 $V_a$ 上的等价关系、成员关系和一个指定编号编码 $y$。当 $y\in V_{a+\xi}$ 时，$r(y)$ 与 $t(y)$ 皆有定义。把相应关系表加入第三节的输入，按模型中传递坍缩的唯一性，得

$$
           e_{a\gamma}(y)=r(y),\qquad
           e_{ad}(y)=t(y),\qquad
           e_{\gamma d}(r(y))=t(y).
$$

对这些比较只用高度 $a,\gamma,d$ 以上有界余量即可。多个对象时，若已给出 $V_a$ 编号的一批码，也可同时保证。这里不要求每个任意高秩的小对象都有预选编码。

第三节的一次输入不能覆盖**全部** $X\subseteq V_a$。特别未得到 $e_{ad}$ 的临界点测度等于 $U_t$。下一篇给出一种情形，即使可在任意一批上述输入上相合，两个测度仍必定不同。
