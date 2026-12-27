# 34　让固定像的图接到自身产生的测度上

> [历史记录](README.md) · [最新结论及适用范围](../README.zh-CN.md)。文中关于哪些问题仍未解决的说明只反映写作当时的进度。

沿用[第 32 篇](32-range.zh-CN.md)的 $D(h,\theta)$，把最后一条改为

$$
\boxed{\quad S\in e(U_e),\qquad U_e=\{X\subseteq h:h\in e(X)\}.\quad}
$$

记为 $D^\circ(h,\theta)$，且要求 $\theta>h+\omega\cdot 3$。令 $Y^\circ(h)$ 表示对每个这样的 $\theta$ 都有记录。

## 同一个高度的能力与禁令

从一次 $D^\circ(h,\theta)$ 就有

$$
N(h,U_e),\qquad \mathrm{LCP}(h),\qquad \neg\mathrm{UR}(h).
$$

对给定 $P\subseteq V_h$，把 $k_i$ 限制到 $V_H$，它们保持 $e(P)$ 且端点集属于 $e(U_e)$。沿 $e$ 拉回得到[第 33 篇](33-readout.zh-CN.md)的 $N(h,U_e)$。

令 $A=\{\alpha<h:\mathrm{LCP}(\alpha)\}$。由 $N(h,U_e)$ 和[捕获反射](../obstructions/06-absorption-no.zh-CN.md)知 $A\in U_e$，所以 $h\in e(A)$。$V_H$ 对 $\mathrm{LCP}(h)$ 正确，故 $\mathrm{LCP}(h)$ 成立。由同篇反证，$\mathrm{UR}(h)$ 不可能。甚至[第 30 篇](30-bounds-no.zh-CN.md)的粗略上界也不能统一给出。

事实上只要 $N(h,U)$ 加上 $U$ 来自一个以 $h$ 为临界点、目标为足够高真实秩段的嵌入，这个反证就有效。因此任何 $\mathrm{UR}$ 表的端点测度都不能本身由这样的向外图导出。

## 低处的模型

第 33 篇说明

$$
V_h\models\mathrm{ZF}+\exists d\,Y_{\rm read}(d).
$$

还可把 $Y_{\rm read}$ 放到 $h$ 本身，但目标限于 $H$ 以下。由初等性有 $N(H,e(U_e))$，该断言在目标秩段绝对。取 $k_i\restriction V_H$ 为第 33 篇的第一行，其原临界点是 $h$，所以

$$
V_H\models Y_{\rm read}(h).
$$

$H$ 可以任意高时，得到原宇宙 $Y^\circ(h)\Rightarrow Y_{\rm read}(h)$。对任一固定 $\gamma,\theta$ 及所要读出的参数，先取一份 $H$ 足够高的记录即可。

## 测度可固定

若 $Y^\circ(h)$，则有一个固定 $U$ 在无界高目标上可作 $U_e$。否则对每个测度取其能处理的高度的最小严格上界，再对一个集合的上界取上界，矛盾。由限制可见这一个 $U$ 对每个目标都适用。因而对**任意** $\gamma>h+\omega$ 和任意附加谓词 $P\subseteq V_\gamma$，都有一行 $V_\gamma$ 的自图保持 $h,P$，端点集属于同一个 $U$，做法仍是第 32 篇的反射。

这项高处能力在任一更大的封闭秩段 $V_H$ 内向下绝对。所有固定 $\gamma<H$ 的问题只需有限层额外秩检验。因此沿一次外图将「存在这样的高度和测度」从 $V_H$ 拉回 $V_h$，得到这项高处能力的集合模型。

若还要求高处自图实现**所有**严格递增的下标变化，且高度列的不动点集属于该测度，用 $P$ 点名 $U$，就落入[全后继移位反证](23-shift-no.zh-CN.md)。原条件只涉及吸收行。没有证明它相容，未证明能给出统一回应的模型。
