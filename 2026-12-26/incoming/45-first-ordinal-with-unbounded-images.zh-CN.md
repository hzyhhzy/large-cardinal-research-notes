# 45　计算整个低临界点族在超滤秩上的第一个无界位置

> 研究草稿 · [本辑目录](README.md) · [总览与适用范围](../README.zh-CN.md)

沿用 [41](41-capturing-prescribed-classes.zh-CN.md) 的 $b=i(\beta)<d=k(\beta)<C=c(\beta)<T<\Gamma$，$r=i\cdot k$，以及固定 $b,C,T$、逐项固定 $P_b(X),P_C(X)$ 的高图族 H。除恒等外所有成员的临界点均为 $\beta$。写

$$
   \sigma=\rho_\beta(U),\quad \sigma_b=i(\sigma)=\rho_b(i(U)),\quad
   \lambda_b=\sup i[\sigma],\qquad
   \lambda_d=\sup k[\sigma].
$$

这里 $\lambda_b$ 与总高度 $\lambda$ 不同。只用第一条方程。

## 一　精确的界

有

$$
        b<\lambda_b<\sigma_b,\qquad \operatorname{cf}(\lambda_b)=\sigma,
$$

并且对每个 $\alpha<K_b$，

$$
\begin{cases}
   \sup_{h\in H}h(\alpha)<\lambda_b,&\alpha<\lambda_b,\\
   \sup_{h\in H}h(\alpha)=K_b,&\lambda_b\le\alpha<K_b .
\end{cases}                                                       \tag{1}
$$

前一行基本事实由 $\sigma$ 和 $\sigma_b$ 的正则性及 $\sigma<b$ 得出。对每个 $\delta<\sigma$，可取 $f:\beta\to\beta$ 使 $\delta=c(f)(\beta)$，于是

$$
                   i(\delta)=c(f)(b),\qquad k(\delta)=c(f)(d).
$$

所以 H 的所有成员逐一固定 $i[\sigma]$，i 也逐一固定 $k[\sigma]$。由此得到 (1) 的第一行。

## 二　越过整个首漏点以下的每个界

沿 r 有

$$
                  r(\lambda_b)=\lambda_d,\qquad
                  i(\lambda_d)=\sup r[\sigma_b].
\tag{2}
$$

第一式因为 $\sigma<b$，$r(i(\delta))=i(k(\delta))=k(\delta)$ 对每个 $\delta<\sigma$ 成立。第二式是把 $k|\sigma$ 沿 i 搬运，得到 $r|\sigma_b$。

任给 $\eta<\sigma_b$，在 $V_\lambda$ 中问能否有 $h\in H$ 使 $h(\lambda_b)>\eta$。沿 r 搬运后，$r(H)$ 含 $i|V_\Gamma$，而 (2) 给出

$$
                        i(\lambda_d)>r(\eta).
$$

故在原处有解。这证明 $\sup_{h\in H}h(\lambda_b)\ge\sigma_b$。

最后用 r 在 b 的首个种子包 $\mathcal H_0$。它含 $H,\lambda_b,K_b$。H 用 b、$\beta$、$P_b$ 的关系码、$P_C$ 及其余固定高度定义，$P_b$ 的关系码在 $V_{b+1}$ 内。又

$$
                      \lambda_b=\sup_{f:\beta\to\beta}P_d(f)(b),
$$

且 $P_d=r(P_b)$。因此上述上确界也属于 $\mathcal H_0$。若低于 $K_b$，就严格低于 $\sigma_b$，与上一段冲突。H 中每张图都固定 $K_b$，由单调性得到 (1) 的第二行。

## 三　逆像截点与后续要求

把 $h^{-1}[\alpha]$ 按其自然意义视作一个序数初段。对每个 $\lambda_b\le\alpha<K_b$，

$$
                         \min_{h\in H} h^{-1}[\alpha]=\lambda_b.
\tag{3}
$$

第一行 (1) 保证每一项至少是 $\lambda_b$。取一张 h 将 $\lambda_b$ 送到不低于 $\alpha$ 处，即得等号。

更强，在 41 中完成任给的地面谓词捕获并最小化有限组逆像超滤秩以后，仍可追加右侧复合，使得

$$
                         \ell(\lambda_b)>\eta,\qquad
                         \ell(\beta)>\zeta
\tag{4}
$$

对任给 $\eta<K_b,\zeta<b$ 同时成立。因为对已达最小的 $\ell_0$，每一张 $\ell_0\circ h$ 仍有同样的最小逆秩，且保留原先捕获的类和 41 的截面条件。取一个 h 提高 $\lambda_b$ 的像，再在最右侧复合另一张图提高 $\beta$ 的像。每次只用序数不减。

特别地，$\ell(i(U))$ 的真实比较秩在 $K_b$ 共尾。取 $\eta\ge\sigma_b$ 时，$\ell$ 必将 $i(U)$ 当作对象移动。这一结论本身不能判定 $F_\ell\cap b$ 是否属于 $i(U)$，见 [固定方程分支 46](../stronger-ranks/46-failure-of-fixed-point-inclusion.md)。共同支撑的是 $\ell(h|V_T)$ 这批图，原始平移 $\ell$ 的测度作用和它们应分开。
