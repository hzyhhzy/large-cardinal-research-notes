# 149　单一弱正规超滤同时包含所有低自图的不动点集

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

只假设[144](144-a-short-outer-map-repairs-an-arbitrary-family.zh-CN.md) 的短外图 $p:V_{d+1}\prec V_{L+1}$，临界点 d，记 $U=U_p$。不要求 07。

**定理。** 存在 d 上的一个可数完备超滤 D，包含全部 club，且

$$
 \boxed{\quad
   ({}^dd/D,<_{D})\text{ 为良序},\qquad
   (\forall t:V_d\prec V_d)\quad F_t\in D .
       \quad}
\tag{1}
$$

并且 D 弱正规。即每个 $f:d\to d$ 若在正序数上退缩，则某个 $\gamma<d$ 使 $\{\xi:f(\xi)<\gamma\}\in D$。这里没有断言 D 一定 d 完备或正规。

## 一　构造

以全部 $V_d$ 初等自图作 144 的输入，取所得的单一 w。定义

$$
                  D=\{A\subseteq d:w^+(A)\in U\}.
$$

对每个 $A\subseteq d$ 和 $\alpha<d$，

$$
                   w^+(A)\cap w(\alpha)=w(A\cap\alpha).
\tag{2}
$$

因 $w[d]$ 共尾，沿这些截段便知 $w^+$ 保持布尔运算以及可数交。后者只需在每个截段对整列取像，w 逐点固定自然数。故 D 为可数完备超滤。club 的闭性可在每个截段检验，无界性由逐点像保证，因而 D 包含全部 club。

同样，对任意 $f:d\to d$，按函数图取 $w^+$ 得到 d 上的函数。每个有界定义域截段的值的秩有界于 d，所以也能用 (2) 的函数版计算。由此

$$
                      [f]_D\longmapsto [w^+(f)]_U
$$

为保序单射，目标由 p 的求值为良序。若 f 退缩，则 $w^+(f)$ 也退缩。利用 U 的正规性取其大集上的常值 $\beta$，再取 $w(\gamma)>\beta$ 即得弱正规。

## 二　同时检验任意一张图

取任意 $t:V_d\prec V_d$，令 $r=w\cdot t$。对每个 $A\subseteq d$，

$$
             r^+(w^+(A))=w^+(t^+(A)),\qquad F_r\in U.
$$

第一式是 $(w\cdot t)\circ w=w\circ t$ 的逐段延长，第二式由 w 的选择。因 $F_r\in U$，任何 d 的子集都和它的 $r^+$ 像在 U 大集上相同。所以

$$
                          A\in D\quad\Longleftrightarrow\quad t^+(A)\in D.
$$

用[142 第二节](142-pure-counterexamples-in-the-real-rank-and-its-inner-model.zh-CN.md) 的对角递归，即得 $F_t\in D$。这里不要求 $t^+$ 在整个 $V_{d+1}$ 上初等。

反向对于任意超滤，$F_t\in D$ 也蕴含上述等价，因为在每个固定点上成员判定相同。因此 (1) 是对全部低图共同保持每个 d 子集之测度判定的等价表述。

## 三　反射性质及限制

对任一固定公式 $\varphi$ 和 $A\subseteq V_d$，置

$$
              C_\varphi(A)=\{\xi<d:
                     (V_{\xi+1},\in)\models\varphi(A\cap V_\xi)\}.
$$

从低端直接按截段计算，有 $w^+(C_\varphi(A))=C_\varphi(w^+(A))$。沿 p 对原来的相对化公式取像，并在 d 处求值，得到

$$
                 C_\varphi(A)\in D
                  \quad\Longleftrightarrow\quad
                   V_{d+1}\models\varphi(w^+(A)).
$$

这一步只对固定公式逐条作相对化，不要求 $V_{d+1}$ 内有它自己的满足关系。因此 D 反射所有无参句子，也反射 w 固定的谓词上的全部真值。若在开头只取保持某个给定谓词的全部低图，所得 D 对这些图有 (1)，并且对该谓词反射全部真值。

在[145](145-stationary-high-predicates-with-no-assumption-on-the-jump-measure.zh-CN.md) 的条件下，(1) 的 D 属于该篇的 $W_*$。该模型保留全部低图，所以内部仍同时支持它们。这个 D 与 p 给出的 U 在构造中承担不同作用。若 (1) 的 D 还是某张短外图的临界点测度，则每个 t 都会像 144 第一节那样向上初等到 $V_{d+1}$。本篇没有给出这种额外实现。
