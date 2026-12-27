# 04　每个单参数的 HOD、可在其中读出的限制及目标分离

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [01](01-od-coding.md) 到 [03](03-outer-reflection.md) 的 $B=V_b$，$X=V_{b+1}$，$\theta$。现在给每个 $x\in X$ 单独定义

$$
 N_x=\mathrm{HOD}_x,\qquad T_x(\eta)=V_\eta^{N_x}.
$$

这里 $\mathrm{HOD}_x$ 只准把整个 $x$ 作单个参数，不另准 $x$ 的成员。$\mathrm{OD}_x$ 类似，没有遗传性要求。单个 $x$ 时定义代码本身给出良序。因此 $N_x$ 是 ZFC 内模型。可能 $x\notin N_x$，也不要求 $X$ 可良序。如果 $y\in\mathrm{OD}_x$，则 $N_y\subseteq N_x$。

## 1　同时适用于每个参数的不可达性

对于所有 $x\in X$，$\theta$ 在 $N_x$ 中强不可达。还可在 [03](03-outer-reflection.md) 选取 $\kappa$ 时要求对所有 $x\in X$ 有

$$
 N_x\models\text{“$\kappa$ 强不可达”},\qquad
 T_x(\kappa)\prec T_x(\theta).
 \tag{1}
$$

先看 $\theta$。由 [02 §2](02-separated-pair.md)，没有 $\mathrm{OD}_x$ 的较短序数列在 $\theta$ 内共尾。对 $\eta<\theta$，把 $\mathcal P(\eta)\cap N_x$ 按每个集合最早的 $\mathrm{OD}_x$ 代码排序。其序型是 $X$ 的一个 $\mathrm{OD}_x$ 部分满射像，只需将 [01 (1)](01-od-coding.md) 给的 $\eta\to X$ 表筛出用两种固定值编码的这类子集，按上述良序取位置。故序型小于 $\theta$。良序在 $N_x$ 中，所以 $\theta$ 在其中正则且强极限。

由 ZFC 及该不可达性，每个 $\eta<\theta$ 都有 $N_x$ 中的双射从某个 $\alpha(x,\eta)<\theta$ 到 $T_x(\eta)$。用最小可行的基数和首个成功的定义代码统一指定双射。对 $T_x(\theta)$ 源自 $T_x(\eta)$ 有限参数的全部有见证存在公式，最小见证层号有界于 $W(x,\eta)<\theta$。这也可直接在 $N_x$ 中验证。令 $\alpha,W$ 均作为在 $X\times\theta$ 上定义的 OD 集合表，在选取 [02](02-separated-pair.md) 的两图 $d,e$ 之前加入常元。

当 $\eta<\kappa$ 时，$d,e$ 对 $x,\eta$ 有相同像，所以对 $\alpha(x,\eta)$ 和 $W(x,\eta)$ 有相同像。由 [02 §4](02-separated-pair.md)，两个值均严格小于 $\kappa$。$\kappa$ 外界正则，于是它在 $N_x$ 中正则，前一个界给出强极限，后一个界给出初等子结构。这里的同一 $\kappa$ 处理全部 $x$，不要求两图固定任一指定的 $x$。

## 2　关于原分歧图的限制

令 $s=d\restriction B=e\restriction B$，其图按序偶编码成一个 $X$ 成员。把 $T_x(\eta)$ 及前述规范双射的统一表也纳入两图固定的 OD 参数。两图给出

$$
 D,E:T_s(\theta)\longrightarrow T_{d(s)}(\theta)
$$

两个初等嵌入。目标是源的传递内模型，因为 $d(s)=e(s)=s^+(s)$ 可从 $s$ 和序数参数定义。对每个 $\eta<\theta$，两个嵌入在 $T_s(\eta)$ 上的限制都属于 $N_s$。理由如下。对任意 $\gamma<\theta$，

$$
 d[\gamma]=\pi_{d(\gamma)}[s^+[X]],\qquad
 e[\gamma]=\pi_{e(\gamma)}[s^+[X]].
 \tag{2}
$$

递增枚举这两个像集即得序数作用，允许分别用 $d(\gamma)$ 或 $e(\gamma)$ 作序数参数。把 $\gamma$ 取为 $\alpha(s,\eta)$，在源与目标分别使用第 1 节的双射，就读出在 $T_s(\eta)$ 上的作用。所得图是 $\mathrm{OD}_s$ 对象，且所有输入及输出都在 $N_s$，故图本身属于 $N_s$。

这里仅有**每个有界限制**属于 $N_s$。整对图不可能同时在 $N_s$ 中。否则从 $\kappa$ 起交替取两图的像再增一，经 $\omega$ 次取上确界，由 [02 §4](02-separated-pair.md) 在 $N_s$ 中就得到 $\theta$ 的可数共尾列，违背第 1 节。

## 3　保持同一较大正则高度时目标必分离

以下应用 [Goldberg, *The uniqueness of elementary embeddings*, Theorem 3.5](https://arxiv.org/pdf/2103.13961#page=5)。它在带选择的二阶背景下断言，从宇宙到同一内模型的两个初等嵌入必须在序数上相同。第二节缺乏整对图所需的类替代，不能直接应用在那里。

固定第 1 节的 $\kappa$。考虑两张**另外取得**的高处秩段自图 $a_0,a_1$，都固定 $b,\kappa,\theta,\pi$ 和以下 OD 表。

* $x\mapsto T_x(\kappa)$。
* $x\mapsto F_x$，其中 $F_x:\kappa\to T_x(\kappa)$ 是 $N_x$ 中的规范双射。这里由 $\kappa$ 在每个 $N_x$ 中不可达得到存在性。

设它们在 $\kappa$ 以下某个序数上的像不同。取 $x\in X$，使两个 $a_i\restriction B$ 均在 $\mathrm{OD}_x$ 中。例如 $x$ 可以打包两份限制图。则

$$
 \boxed{T_{a_0(x)}(\kappa)\ne T_{a_1(x)}(\kappa).} \tag{3}
$$

事实上，令 $s_i=a_i\restriction B$。每个 $a_i(x)=s_i^+(x)\in\mathrm{OD}_x$，故两个目标都包含于 $T_x(\kappa)$。用 (2) 在 $\gamma=\kappa$ 处的公式，此时两图均固定 $\kappa$，可知 $a_i\restriction\kappa\in N_x$。继而

$$
 a_i(F_x(\xi))=F_{a_i(x)}(a_i(\xi))\qquad(\xi<\kappa)
$$

给出 $a_i\restriction T_x(\kappa)\in N_x$。两图对这一源结构的作用是初等的，因为相应结构在原来足够高的域中是集合。若目标相同，记它为 $M$。在 $N_x$ 中，$T_x(\kappa)$ 及其全部内部子集作为类形成带全局选择的二阶宇宙。这里“内部子集”指 $\mathcal P(T_x(\kappa))\cap N_x$。其类替代由 $N_x$ 中 $\kappa$ 强不可达给出，类概括按集合结构满足性解释。$M$ 是其中包含全部序数的传递内模型，两张图都是该二阶宇宙的类。于是可用 Goldberg 的定理，得到 $\kappa$ 以下序数作用相同，矛盾。

这个条件确有实例。还可选定一个极限 $b_0$ 满足 $\delta<b_0<b$，并使 $b_0+\omega\le b$。令 $\theta_0$ 对应 $V_{b_0+1}$ 的 OD 截点。$\theta_0\le\Theta(V_{b_0+1})<\kappa$ 由 [03](03-outer-reflection.md) 的 $\Theta(B)<\kappa$ 保证。用 [02 §2](02-separated-pair.md) 在低界 $b_0$ 处要求同时固定本节的全部标记，得到 $a_0,a_1$ 在 $V_{b_0}$ 上相同而在 $\theta_0$ 以下分歧，因而适用 (3)。

## 4　剩余问题

若能把某对保持 $\kappa$、但序数作用不同的图的两个低限制，编码到单一 $x$ 中，同时使 $a_0(x),a_1(x)$ 在 $\kappa$ 下生成同一个 HOD 秩段，就已矛盾。把两份低限制直接配对只满足编码条件。它们的两个像是否同等可定义，需要另行证明。第 2 节中两图的目标确实相同，却只能分别确定每个有界限制。把域高为 $\theta$ 的这对图直接降到 $\kappa$ 上时，$E$ 不固定 $\kappa$，且它在源的 $T_s(\kappa)$ 上实际上与 $D$ 相同。
