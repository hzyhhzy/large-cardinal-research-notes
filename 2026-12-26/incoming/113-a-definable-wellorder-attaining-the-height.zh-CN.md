# 113　在 d 上用一个无参数良序正好达到新高度

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用[110](110-parameter-free-bi-interpretability.zh-CN.md) 的条件，记 $H=\mathcal H_d,\Omega=\Omega_d$。考虑 d 的子集上的实际良序，要求每个真初段的底集及该段上的整个序关系都属于 H。对整张良序本身不加这个要求。

**定理。** 这类良序的序型具有最大值 $\Omega$。可以用 d 整体作为底集达到最大值，且有统一的一阶公式在 $V_d$ 的序数类上无参数定义这样一张良序 $\triangleleft$。同一关系也在 H 中无参数可定义。对任一 $u:V_d\prec V_d$，它在 d 上的作用经此良序的坍缩恰好是 $u^\uparrow$ 在 $\Omega$ 上的作用。

## 一　上界

若某一真初段属于 H，则可取 $\nu<d$ 使该段的底集与关系属于 $L(V_\nu)$。其中计算的序型绝对，且严格小于 $(d^+)^{L(V_\nu)}$。因此全序型至多为 $\Omega$。同理，若全序型等于 $\Omega$，整张关系就不在 H 中。

## 二　按低码秩产生一列序型

取[111 第二节](111-the-application-operation-also-lifts.zh-CN.md) 的小集 $X_\beta$，定义

$$
        \alpha_\beta=\max\bigl(d,\
          \sup\{\eta+1:\eta\in X_\beta\cap\mathrm{Ord}\}\bigr)
             \qquad(\beta<d).
$$

它们都严格小于 $\Omega$，因为各 $X_\beta\in H$，并且在 $\Omega$ 中共尾，因为每个序数都有低码。这些定义在 H 内从 $\beta$ 统一给出。

下面对任意 $d\le\alpha<\Omega$ 统一给出一张属于 H 的双射 $e_\alpha:d\to\alpha$。H 内存在从 d 到 $\alpha$ 的满射，由[107 第二节](107-coherent-local-self-embeddings-and-a-sharp-separation-obstruction.zh-CN.md) 即知。在代表这类满射的低码中取全部最小秩的码，以此为下标的满射族属于 H，由[105 第三节](105-the-canonical-union-and-its-ordinal-height.zh-CN.md) 得到。对每个 $\xi<d$，令 $Y_\xi$ 为它们在 $\xi$ 的所有取值。每个 $Y_\xi$ 的序型都小于 d，否则可从低秩的码域满射到 d。依次用 $\xi$ 和 $Y_\xi$ 中的位置给 $\alpha$ 编号，得到 $d\times d$ 到 $\alpha$ 的部分满射。

固定序数对的标准配对，先按最大坐标，再按两个坐标的字典序排列。它在每个无限初始序数上给出正方形到自身的双射。于是按最小原像得到 $\alpha$ 到 d 的单射。再与包含 $d\subseteq\alpha$ 作通常的双射构造，得到 $e_\alpha$。所有这些对满射族的操作均可在含该族的同一个 $L(V_\nu)$ 中作，结果仍在 H 中。以存在相应图并核对逐项等式的方法，这些运算在 H 中也可统一定义。无需为各 $\alpha$ 选一张满射。

## 三　合并各段

把 d 按上述标准配对拆成 $d\times d$。先按第一坐标 $\beta$ 排列，再把第 $\beta$ 段的第二坐标按 $e_{\alpha_\beta}$ 的值排列。这就是 $\triangleleft$。到任意给定位置为止只用到 $\beta+1<d$ 张双射。由 105 第三节该段双射族整体属于 H。再在某个含此族的 $L(V_\nu)$ 中形成相应初段，所以每个真初段都属于 H。合并后的序型至少为每个 $\alpha_\beta$，由第一节恰为 $\Omega$。

此定义在 H 内无参数，d 是其中的最大基数。由 110 双解释，限制到普通的序数参数后得到 $V_d$ 中无参数的一阶定义。对每个 $\xi<d$，其真前段的序型 $\pi(\xi)$ 可在 H 内从 $\xi$ 唯一定义，因为该真前段及其实际坍缩图同属某个 $L(V_\nu)$，图的秩低于 $\Omega$。故

$$
                  u^\uparrow(\pi(\xi))=\pi(u(\xi)).
$$

这把新结构中所有序数上的作用归结为一张固定良序上的旧作用，且该良序的全部真初段仍落在新结构中。
