# 60　在整个第二临界像以下预测谓词

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

对 [58](58-common-correct-cuts.md) 更换递归。新断言的一个特点是固定真实的高临界点 $k$ 之后，仍可任意指定一个 $\mathrm{OD}$ 谓词 $A\subseteq V_\delta$，在第二图送出的第一临界像 $\lambda$ 的整个秩段上精确读出 $A$。同时 $(V_\lambda,A\cap V_\lambda)$ 对外层正确。以下不沿用 58 的两张具体表。

## 1　结论

保留 58 的 $\delta,C$。存在 $c<\alpha<\delta$ 及三张 OD 表

$$
                  t,f:c\to c,\qquad b:c\to\mathcal P(V_c),
$$

其中 $c,\alpha$ 都是充分高真图的临界点，满足如下断言。对每个高于 $\alpha$ 的真临界点 $k$，以及每个 $\mathrm{OD}$ 谓词 $A\subseteq V_\delta$，有初等图

$$
      e:V_{\alpha+1}\to V_{J+1},\qquad r: V_J\to V_M,
$$

其中 $J,M\in C$，并且

$$
   c<\alpha<u<e(c)<J<k<\lambda=r(e(c))<M<\delta,
   \qquad
   \operatorname{crit}e=c,\quad \operatorname{crit}r=u,\quad r(u)=k .
$$

有

$$
         e(t)(c)=\alpha,\qquad e(f)(c)=u,\qquad
         r(e(b)(c))=A\cap V_\lambda,\qquad
            (V_\lambda,A\cap V_\lambda)\prec(V_\delta,A).           \tag{1}
$$

这里 $\lambda$ 是外界正则不可数基数，且从每个较低的 $V_\xi$ 到 $\lambda$ 都没有部分共尾映射。仍可预定 $c$ 的一个小于 $\delta$ 的下界。

## 2　使用恰当截断的失败表

递归出 $T,F:\delta\to\delta$ 和 $B:\delta\to\mathcal P(V_\delta)$。在 $a<\delta$ 处设置

$$
   t_a=T|a,\quad f_a=F|a,\quad
                  b_a=\langle B(v)\cap V_a:v<a\rangle.
$$

注意每一行都截在**同一个 $a$**，而非截在各自的下标处。

本阶段输入为 $\beta\in C$ 正则不可数、$a<\beta<y<\delta$ 和一个 $\mathrm{OD}$ 谓词 $P\subseteq V_\delta$。要求 $t_a,f_a$ 值均小于 $a$，且 $\beta$ 给参数留足余量。不符合时视为本阶段没有相应输入。

直接图仍取 58 的 $e:V_{\beta+1}\to V_{J+1}$，$J\in C$，临界点 $a$，改成

$$
            e(t_a)(a)=\beta,\qquad e(f_a)(a)=u,\qquad
                           \beta<u<e(a)<J.
$$

以 $e$ 为**直接见证**时，要求 $u=y$ 及

$$
                         e(b_a)(a)=P\cap V_{e(a)} .
$$

以 $e$ 配第二图时，不加这两项。改为要求 $r:V_J\to V_M$ 初等，$M\in C$，临界点 $u$，$r(u)=y>J$，以及

$$
    \lambda=r(e(a)),\qquad
    r(e(b_a)(a))=P\cap V_\lambda,\qquad
              (V_\lambda,P\cap V_\lambda)\prec(V_\delta,P).
                                                                  \tag{2}
$$

有直接见证或有这样的一对图就算通过。失败则取最小 OD 代码所给失败输入为 $T(a),F(a),B(a)$。无失败填 $0,0,\varnothing$。整个递归可在外界完成，判断 (2) 用集合满足关系，不使用外界真理谓词。

取充分高的真图 $p$ 固定标记及全部三张表，临界点为 $c$。因此 $t_c,f_c$ 的值都严格小于 $c$，且

$$
                           p(b_c)(c)=B(c)\cap V_{p(c)} .
$$

若 $c$ 处有失败，限制 $p$ 就对该失败给出直接见证。故全部允许输入通过。此处 $p(c)>F(c)$ 若有失败，是因为 $F(v)<c$ 对所有 $v<c$ 成立，且 $p(F|c)(c)=F(c)$。

## 3　两个参数下的正确切点

固定 $t=t_c,f=f_c,b=b_c$。把整张 $B$ 编成谓词 $\widehat B\subseteq V_\delta$，用 $(v,x)$ 的成员关系表示 $x\in B(v)$。则

$$
                  (V_c,\widehat B\cap V_c)\prec(V_\delta,\widehat B).
                                                                  \tag{3}
$$

因为 $p$ 固定 $\widehat B,\delta$，先有从 $c$ 到 $p(c)$ 的包含初等性，再用临界序列取并。取另一张高图也固定 $\widehat B$，临界点 $\alpha>c$，则 $\alpha$ 也满足 (3) 的相应版本。特别，对 $v<c$，

$$
       (V_c,B(v)\cap V_c)\prec
       (V_\alpha,B(v)\cap V_\alpha)\prec (V_\delta,B(v)).
                                                                  \tag{4}
$$

量词中可使用 $v$，因为它低于 $c$。

在 $V_{\alpha+1}$ 中用单个参数

$$
                    W=\{(v,x):v<c,\ x\in B(v)\cap V_\alpha\}
$$

即可恢复 $b_v$（所有 $v<c$）及 $b$。其中每行都是对外部谓词的限制。低失败的否定只在 $v<c$ 且 $F(v)>0$ 时使用。由 (4) 以及 58 (1)，可以在 $V_{\alpha+1}$ 中断言没有相应的二图见证恰以 $\alpha$ 为末端。在这个局部断言中，把 (2) 的最后一项换成对

$$
                       (V_\alpha,W_v)
$$

的初等性，其中 $W_v=B(v)\cap V_\alpha$，其余用 58 的局部核验。该否定是真的，因为任何这样的局部见证都是真正的全局见证。此处把 $v$ 及此前各段所需参数直接作为表来读，不需要内部判定 $\mathrm{OD}$。

## 4　直接图的排除及临界处的截断

给定真临界点 $k>\alpha$。若有直接图 $e$ 使 $u=k$，无论其谓词输出为何，取 58 §3 的高图有限次迭代 $h$，临界点 $k$，使 $h(k)>J$。令

$$
                      j=h\circ e,\qquad W'=j(W),\qquad
                      P'=(W')_c,\qquad M=h(J).
$$

通过 $j$ 把第 3 节的否定断言转移到 $V_{M+1}$，在下标 $c$，它断言没有二图见证恰以 $M$ 为末端，目标为 $\alpha,h(k),P'$。此时的早期表仍为 $t,f,b$。其中前两张表只用所有值小于 $c$。最后一张表要核实

$$
            (W')_v\cap V_c=W_v\cap V_c\qquad(v<c)
$$

因为 $j$ 逐点固定 $V_c$，而参数 $W'$ 本身可以移动。

但 $e$ 配 $h|V_J$ 就是这样的见证。两个较微妙的条件如下。

- 由 $b(v)=W_v\cap V_c$ 在源端对 $v<c$ 成立，转移给出

$$
        h(e(b)(c))=j(b)(c)=P'\cap V_{j(c)} .
$$

- 由 (4) 左半在源端对 $v<c$ 成立，转移给出

$$
                (V_{j(c)},P'\cap V_{j(c)})\prec(V_M,P').
$$

两项都使用临界下标 $c$ 的新行。无需 $h$ 固定 $W'$ 或 $e(W)$。由此矛盾，$k$ 不可能是直接图的序数输出。第 2 节的通过性遂对每个 $A$ 给出 (1)。最后 $\lambda$ 的正则性及无小共尾映射性质由 $c$ 的相应性质先沿 $e$ 再沿 $r$ 转移，两个高度都有充分余量。

## 5　可同时指定的参数

用有限元组编码把任意有限多个 $\mathrm{OD}$ 谓词及一个序数 $\gamma<\delta$ 的单点标记放入 $A$。由 (1) 有 $\lambda>\gamma$，并可从预测结果分离出各个谓词在 $\lambda$ 以下的部分。例如可要求 $\lambda$ 同时对 $C$ 及若干已有的 $\delta$ 上的序数表正确。有限项可以换成一张带指标表，但单独解码任一指定项时要让其指标落在 $\lambda$ 以下。

这个增强与 58、59 需要分别运行。这里对于一项失败，只知道没有带有 (2) 最后那一项正确性的二图见证。故不能直接引用 58 (4) 去排除不带该条件的更早二图见证。即使 $A$ 取某个结构的真值表，也没有从 (1) 推出在 $V_\lambda$ 中能够统一计算自身的全真值。
