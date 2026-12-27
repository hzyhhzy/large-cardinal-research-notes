# 交错位置的有界种子交

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

采用 [极限模型 63](../limit-models/63-finite-range-division.md)、[极限模型 64](../limit-models/64-crossing-ranges.md)、[57](57-i1-bounded-ultrapower.md) 的记号。$X=V_{\lambda+1}$，$X_*=(V_{\lambda_*+1})^P$，$Y=V_{\lambda_*}^P$，$\lambda_t=k^{\circ t}(\lambda)$，$Y_t=V_{\lambda_t}^P$。各 $I_s:M\to P$ 满足 $I_s(\kappa_{s+t})=\lambda_t$。$B(u)=[u^+[X]]_{V_\lambda}$。置

$$
    e_i^s=E_i^s|V_\lambda,\quad
       E_i^s=(J_{s-1}\circ\cdots\circ J_{i+1})\cdot J_i,\qquad
    W=J_s^{\circ(r-s)},\quad w=W|V_\lambda .
$$

**定理。** 当 $i\le j<s<r$ 时，

$$
 \begin{aligned}
         B(e_i^s)\cap B(e_j^r)
           &\subseteq B(w),\\
         B(e_i^s)\cap B(e_j^r)
           &=B(w\circ e_i^s\circ e_j^s) && (i<j),\\
         B(e_i^s)\cap B(e_i^r)
           &=B(w\circ e_i^s) .                                  \tag{1}
 \end{aligned}
$$

最后一行也可写成 $B((e_i^s)^{\circ(r-s+1)})$。特别 $s=i+1$ 时给出 [93 式 (4)](93-first-missing-coordinate.md) 的另证。与 ad 64 的普通值域证明相似，这里也用一个最小上界，区别是上界从含有一个有界秩段的求值闭包里取。共尾度矛盾在 $Y$ 内完成。

## 1. 截断的求值闭包

给低图 $u$，在 $X$ 或 $X_*$ 上采用相应的底集和低层 $V$（$V_\lambda$ 或 $Y$）。对有界段 $D\subset V$ 记

$$
        B_D(u)=\{u^+(F)(c):c\in D,\ F:V\to X\text{ 有平坦码}\}.
$$

在 $X_*$ 上把目标 $X$ 也换为 $X_*$。只用对有限配对封闭的 $D$。这个集合包含 $u^+$ 的逐点值域，对相应底集内含参的一阶单值运算封闭。确实把有限多个有界参数配成一个，在源中对各输入解相同公式，无唯一解时补固定值。所得函数仍有平坦码，再取像求值得到所需值。由此也可对唯一原像取闭包。

对 $b<\omega$、$l\ge1$ 写

$$
               H_b^l=B_{Y_l}(x_b)\cap Y.
$$

这个集合初等于 $Y$。具体地每个值可写成 $v_b(F)(c)$，$c\in Y_l$，$F:Y\to Y$ 的码在 $X_*$，坏输入可补空集。对 $Y$ 的任意一个存在式，在源中对有解输入取一个见证，这里 $P$ 内 $Y$ 具有良序，函数可由平坦码记录。初等性给出所需见证。因此 $H_b^l$ 满足 Tarski–Vaught 判据。相同论证也可对任意给定的有界秩段运用。

对 $N\ge1$，$H_b^l\cap\lambda_N$ 在 $Y$ 内，因它是 $X_*$ 内可定义的有界序数集。若 $i<j$，则

$$
               H_i^l\cap\lambda_N\in H_j^l .                     \tag{2}
$$

事实上 $x_i\in v_j[X_*]$，$\lambda_N,\lambda_l$ 亦在该值域内，由 $v_j(\lambda_t)=\lambda_{t+1}$。故这个有界集本身在 $v_j[X_*]$。注意本节用的是带 $l$ 的集合，不能只用对全体 $Y$ 的闭包。

**不连续性。** 若 $\gamma\in H_b^l$ 是极限序数，$\rho=\operatorname{cf}^P\gamma>\lambda_l$，则

$$
                         \sup(H_b^l\cap\gamma)<\gamma .            \tag{3}
$$

先考察 $\rho$。取 $t$ 使 $\lambda_t<\rho\le\lambda_{t+1}$，则 $t\ge l$。对任何 $\xi\in H_b^l\cap\rho$，因 $v_b(Y_{l-1})=Y_l$ 且 $v_b(\lambda_t)=\lambda_{t+1}$，可把表示函数限制为 $F:Y_{l-1}\to\lambda_t$，把超范围值改为零。于是

$$
           |H_b^l\cap\rho|^P\le
                        \lambda_t^{\lambda_{l-1}}\cdot\lambda_l
                                      =\lambda_t<\rho .
$$

所列函数、参数与低图的相关限制都在 $Y$ 中，基数计算只用 $\lambda_t$ 的不可达性。故 $\sup(H_b^l\cap\rho)<\rho$。由 $H_b^l\prec Y$，可在其中取 $\rho\to\gamma$ 的严格递增共尾列。每个 $\xi\in H_b^l\cap\gamma$ 都能由该列的一个 $H_b^l\cap\rho$ 内下标越过，遂得 (3)。

## 2. 上界比较

先取序数 $\xi<\lambda$，设对某个 $l\ge1$，

$$
      \xi\in B_{V_{\kappa_{s+l}}}(e_i^s)
                         \cap B_{V_{\kappa_{r+l}}}(e_j^r).
$$

将证明

$$
                      \xi\in B_{V_{\kappa_{r+l}}}(w).             \tag{4}
$$

令 $u=I_r(\xi)$。由 $I_r(e_j^r)=x_j$，有 $u\in H_j^l$。另置

$$
       H=\{I_s(F)(c):c\in Y_l,\ F:V_\lambda\to V_\lambda
                                        \text{ 在 }M\text{ 中}\}.
$$

如 §1 所述，$H\prec Y$，并且 $Y_l\subset H$，$\lambda_l\in H$。任意 $N\ge1$ 时

$$
                        H_j^l\cap\lambda_N\in H,                  \tag{5}
$$

因为 $j<s$，所以 $x_j=I_s(e_j^s)$，而 $\lambda_l,\lambda_N$ 也都是 $I_s$ 的像。定义这个有界集可用 $X_*$ 上的公式，故该集属于 $I_s[X]$，它是 $Y$ 的元素，因而属于 $H$。

在 $X$ 中取

$$
        \tau=\min\{\alpha\ge\xi:\alpha<\lambda,\
                              \alpha\in B_{V_{\kappa_{r+l}}}(w)\}.
$$

该集合非空，因为 $w[\lambda]$ 共尾。$\tau$ 由 $\xi,w,\kappa_{r+l}$ 单值定义，而 $w,\kappa_{r+l}$ 在 $(e_i^s)^+[X]$ 中。前一项用 $e_i^s\cdot e_i^s=i_s$，后一项用 $E_i^s(\kappa_t)=\kappa_{t+1}$ 对 $t\ge s$ 成立。故

$$
                   \tau\in B_{V_{\kappa_{s+l}}}(e_i^s)
$$

由 §1 的单值运算封闭性。于是

$$
              \gamma=I_r(\tau)=\min(H\cap[u,\lambda_*))
                            \quad\text{且}\quad \gamma\in H_i^l .  \tag{6}
$$

核对最小性。由 $I_s=I_r W$，对表示 $\tau=W(F)(d)$，$d\in V_{\kappa_{r+l}}$，取像就有 $\gamma=I_s(F)(I_r(d))\in H$。若 $I_s(F)(c)$ 在 $[u,\gamma)$ 中且 $c\in Y_l$，则对参数 $W(F),\xi,\tau,\kappa_{r+l}$ 沿 $I_r$ 反映存在这样的有界参数，违反 $\tau$ 的最小性。

核对 (6) 末项。记 $D=B_{V_{\kappa_{s+l}}}(e_i^s)$。有 $D\prec X$，使用 $M$ 中 $\lambda$ 选择即可。具体地把有限参数同时表示，针对源中所有有解输入选见证，所得函数由 $X$ 的平坦码表示，再沿 $E_i^s$ 取像。故可在 $D$ 中选取上段所需 $F$ 的码，使 $\tau=W(F)(d)$，$d\in V_{\kappa_{r+l}}$。所用存在式在 $X$ 中按 $w$ 的自然延拓求值，$w,\tau,\kappa_{r+l}$ 均在 $D$。因此 $I_s(F)$ 的码在 $B_{Y_l}(x_i)$ 内。$I_r(d)\in Y_l$，所以

$$
                        \gamma=I_s(F)(I_r(d))\in H_i^l .
$$

这里不要求 $I_r(e_i^s)=x_i$，也不要求 $I_s(d)$ 落在 $Y_l$。两个截断的下标 $s+l,r+l$ 分别供这两种表示使用。

若 $u<\gamma$，因 $H$ 对前驱封闭，$\gamma$ 必为极限。并有

$$
                            \operatorname{cf}^P\gamma>\lambda_l.
$$

否则在 $H$ 中取长至多 $\lambda_l$ 的共尾列，每个下标均属 $H$，与 $\gamma$ 的最小性冲突。

取 $N$ 使 $\gamma<\lambda_N$。由 (5)，$\sup(H_j^l\cap\gamma)$ 在 $H$ 内。因 $u\in H_j^l\cap\gamma$，这个上确界至少为 $u$，故按最小性必须等于 $\gamma$。于是 (3) 给出 $\gamma\notin H_j^l$。这已排除 $i=j$。若 $i<j$，对每个 $\beta\in H_j^l\cap\gamma$，取 $H_i^l\cap\lambda_N$ 内不小于 $\beta$ 的最小点。它存在且至多为 $\gamma$，由 (6)。它在 $H_j^l$，由 (2) 和初等性，所以严格小于 $\gamma$。这说明 $H_i^l\cap\gamma$ 也在 $\gamma$ 中共尾，违反 (3) 与 (6)。故 $u=\gamma$，证毕 (4)。

## 3. 对全部底集成员同时压住种子高度

取 $y\in B(e_i^s)\cap B(e_j^r)$。固定 $l$ 足够大，使 $y$ 的两个表示分别使用 $V_{\kappa_{s+l}}$ 和 $V_{\kappa_{r+l}}$ 的参数。在 $V_{\kappa_1}$ 中选双射 $p:\kappa_0\to V_{\kappa_0}$，写 $p_n=J^{\circ n}(p)$。对 $n\ge r$，$p_n$ 在 $E_i^s,E_j^r,W$ 三者的普通值域中，因 $J^{\circ n}$ 有三者为左因子。对 $E_i^s,E_j^r$ 用 [极限模型 63 §2](../limit-models/63-finite-range-division.md) 的同高度分解，或直接把所需因子移至最外侧。$W$ 用 $J^{\circ r}=W J^{\circ s}$ 及 $J^{\circ n}=J^{\circ r}J^{\circ(n-r)}$。

$\kappa_n=J^{\circ n}(\kappa_0)$ 也在三个普通值域内。用 $p_{n+1}$ 编码 $y\cap V_{\kappa_n}$ 为序数 $\xi_n$。由 §1，$\xi_n$ 满足 (4) 的两项假设，故 $\xi_n\in B_{V_{\kappa_{r+l}}}(w)$。再用 $p_{n+1}$ 解码，得

$$
            y\cap V_{\kappa_n}\in B_{V_{\kappa_{r+l}}}(w)
                                     \quad(n\ge r).
$$

同时取 $F_n,d_n$ 使 $y\cap V_{\kappa_n}=W(F_n)(d_n)$，$d_n\in V_{\kappa_{r+l}}$。由 $M$ 中可数选择，且 $\vec d$ 的秩仍小于 $\lambda$，用 $F(\vec t)=\bigcup_{n\ge r} F_n(t_n)$ 就有 $y=W(F)(\vec d)$。只在 $V_\lambda$ 中的合法列上按此求值，别的输入补空集。得到 (1) 首行。

## 4. 精确公式

因 $w\in B(e_i^s)$，由 [80 式 (3)](80-bounded-mutual-obstruction.md)，

$$
       B(e_i^s)\cap B(w)=B(w\circ e_i^s).
$$

另外 $w\cdot e_j^s=e_j^r$，故 [57 式 (4)](57-i1-bounded-ultrapower.md) 给 $B(e_j^r)\cap B(w)=B(w\circ e_j^s)$。一般地，若 $B(p)\cap B(q)=B(v)$，则

$$
        B(w\circ p)\cap B(w\circ q)=B(w\circ v).                 \tag{7}
$$

事实上 $B(p)$ 的成员资格在 $X$ 中由 $p$ 一阶定义，因有界求值可用平坦码作检验。将交的等式写为成员资格等价，沿 $w^+$ 取像便得 $B(w\cdot p)\cap B(w\cdot q)=B(w\cdot v)$。再与 $B(w)$ 相交并用 57 式 (4) 即得 (7)。

同高度时 $B(e_i^s)\cap B(e_j^s)=B(e_i^s\circ e_j^s)$ 对 $i<j$ 由 [83 式 (4)](83-product-domination.md)，因为两者是 $i_s$ 的有序根。$i=j$ 时只保留一项。利用 (1) 首行与 (7) 得其余两行。
