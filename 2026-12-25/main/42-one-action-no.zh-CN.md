# 42　同一套重排连第二层都造不出来

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

此处只用**一套**重排。没有对所有输入统一选图，没有共用的端点测度，也不要求作用高于 $V_H$。这给出一个与[统一回应反证](36-UR-no.zh-CN.md)不同的障碍。

设 $H$ 封闭，$r:H\to H$ 严格递增且 $r_\xi$ 都是封闭高度。对每个严格增映射 $f:H\to H$ 有初等图 $J_f:V_H\to V_H$，满足

$$
J_{\mathrm{id}}=\mathrm{id},\quad
J_fJ_g=J_{f\circ g},\quad J_f(r_\xi)=r_{f(\xi)}.
$$

若 $a$ 是 $f$ 的首动点，要求 $\operatorname{crit}(J_f)=r_a$。若只给最终恒等的改动也够，见[第 15 篇](15-bounded-support.zh-CN.md)。写 $R=\operatorname{ran}(r)$、$D=\{a:r_a=a\}$。

## 一　同一下标的所有首动图导出同一个测度

若 $f$ 首动 $a$，可写成 $p\circ\sigma_a$，其中 $\sigma_a$ 按序枚举 $H\setminus\{a\}$，$p(a)=a$，其余位置由 $p(\sigma_a(i))=f(i)$ 指定。$p$ 在 $a+1$ 上是恒等，故 $J_p$ 固定 $r_a$。于是对于任何 $X\subseteq r_a$，

$$
r_a\in J_f(X)\quad\Longleftrightarrow\quad r_a\in J_{\sigma_a}(X).
$$

记此测度为 $W_a$。

**结论。** 对每个 $a$ 都有

$$
R\cap r_a\notin W_a.
$$

若 $a<r_a$，则 $R\cap r_a$ 有界。若 $a=r_a$，使用[同列插入的反证](../obstructions/01-insertion-and-colours.zh-CN.md)。为使论证完整，取 $g$ 在 $a$ 以下将每个序数送到其后继，在其余地方恒等。设 $v=J_g$。$\sigma_a,g$ 交换，故 $v$ 与 $J_{\sigma_a}$ 交换，且 $v(a)=a$。于是

$$
X\in W_a\iff v(X)\in W_a\qquad(X\subseteq a).
$$

递归取 $\beta\in B\iff\beta\notin v(B\cap\beta)$。在 $v(\beta)>\beta$ 处，这意味着 $B$ 与 $v(B)$ 的判断相反，所以 $v$ 的不动点集属于 $W_a$。但 $v$ 移动 $R\cap a$ 中每个点，证毕。

若 $j=J_f$，$d=\operatorname{crit}(j)$，则它不可能保持任何满足

$$
d\in E\subseteq R
$$

的谓词 $E$。否则 $j(E\cap d)=E\cap j(d)\ni d$，与以上结论相反。

## 二　不能从一个重排作用里抽出两层

设第一行由这套作用中的图组成，有公共临界点 $d_0$，满足同行吸收。第一行的端点集 $S_0$ 包含于 $R$，因为 $d_0=r_a$，其所有跳跃都是 $r_{f(a)}$。若第二行也由同一套作用中的图组成，要求 $d_1\in S_0$、每张图保持第一行的记录，则任何一张第二行图都违反上一节取 $E=S_0$ 的结论。

特别地，即使不要求第二行吸收，也不要求其自身有端点，仍然失败。这个结论否定了只改下标方式而不改变底层作用的塔构造。由不同作用各出一层则须另查。

## 三　非常接近的等式却能自动成立

若 $D$ 无界，任取 $d<e$ 属于 $D$，能构造严格增 $f$，满足

$$
f\restriction d=\mathrm{id},\quad f(d)=e,\quad
f=J_f\restriction H.
$$

最后一个等式指 $J_f$ 在序数上的作用。递归作法如下。

* 到 $d$ 为止如上定义。在 $d$ 处有 $J_f(d)=J_f(r_d)=r_e=e$。
* 对后来的 $\alpha\in D$，取 $D$ 中大于所有先前值的首项。正则性和无界性保证存在。此处同样有 $J_f(\alpha)=f(\alpha)$。
* 对 $\alpha\notin D$，因 $\alpha<r_\alpha$，用[有界依赖](15-bounded-support.zh-CN.md)令 $f(\alpha)=J_q(\alpha)$，其中 $q$ 为已得前缀 $f\restriction\alpha$ 的任一严格增延伸。前缀可用最小尾段延伸。旧值在此扩张下不变，故 $J_q(\alpha)$ 大于每个旧值。该值也不会被以后的扩张改动。

于是对每个 $\beta<H$，

$$
J_f(r_\beta)=r_{J_f(\beta)}.
$$

尽管这个看似自然的等式逐点成立，$J_f$ 仍然**不是**带 $r$ 的语言中的初等图，因为第一节已经证明它连 $R$ 都不保持。具体说，取 $\beta=d$ 作截断，$J_f(R\cap d)$ 漏掉了 $R\cap e$ 中的 $d$。

这个例子说明，若在构造下一层时只验对原有下标的交换等式，就会漏掉图在新下标处必须满足的要求。也说明不能用这个办法把高处逐个参数的回应变成同一张母表。
