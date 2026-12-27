# 08. The direct limit at one power set

> Working draft · [Series index](README.md) · [Results and scope](../README.md)

*Conditional theorem in ZF from one instance of [07](07-stationary-equations.md), with predicate $A$. No choice of representatives or consistency result is used.*

Write $a=i(\lambda), b=j(\lambda), c=k(\lambda)$ for $i<j<k$. The two equations of 07 yield a transitive structure

$$
 V_\Theta\subseteq M\subseteq V_{\Theta+1}
$$

with elementary maps $P_i:V_{a+1}\longrightarrow M$ of critical point $a$. The structure has all sets of rank below $\Theta$ and some classes on that rank. It contains $A$, every individual graph in $K$, and a code for each individual $P_i$. It is correct for existential second-order formulas with its own class parameters. The hypotheses impose considerable coherence on $M$.

## 1. Exact transition maps

Use $K$ itself as index set, ordered by the first jumps as in 07, adjoining reflexivity. Any two indices have a strictly greater one, including two different indices at the same jump. Put

$$
 E_{ij}=(i\cdot j)\restriction V_{a+1}: V_{a+1}\to V_{b+1}.
$$

These are elementary with critical point $a$. They satisfy

$$
                         E_{jk}E_{ij}=E_{ik}.
$$

Indeed let $e=j\cdot k$. Then $e\cdot i=i$, and $(e\cdot j)\restriction V_{\lambda+1}=k\restriction V_{\lambda+1}$, since for $X\subseteq V_\lambda$ we have
$e(j(X))=j(k(X))=k(X)$. Application on a specified bounded piece transports equality on the corresponding source piece. Hence

$$
 (e\cdot(i\cdot j))\restriction V_{a+1}
 =(i\cdot(e\cdot j))\restriction V_{a+1}
 =(i\cdot k)\restriction V_{a+1}.
$$

Here $e$ fixes every input in $V_{a+1}$, proving the identity for ordinary composition.

## 2. Transitive limit

Define

$$
 P_i(Y)=\bigcup_{j>i}E_{ij}(Y),\quad
 M=\bigcup_{i\in K}P_i[V_{i(\lambda)+1}].
$$

For $Y\subseteq V_a$, the triangle shows

$$
 P_i(Y)\cap V_a=Y,\qquad P_i(Y)\cap V_b=E_{ij}(Y),\qquad P_j E_{ij}=P_i.
$$

For incomparable later indices take a common strictly later one to verify the first two equalities. Thus $P_i$ fixes $V_a$ pointwise, sends $a$ to $\Theta$, and is injective. Membership is preserved and reflected. An element bounded in rank below $a$ is fixed. A subset of $V_a$ of rank $a$ has images of rank $b$ at all subsequent heights and union of rank $\Theta$, so it cannot be an element of any member of $M$. These observations identify this construction with the ordinary directed limit. Induction on formulas proves elementarity of $P_i$. For the existential step move finitely many parameters and an alleged witness to one common stage. Every member of $V_\Theta$ occurs at a sufficiently high stage.

A class $Y\in M$ with representation at $i$ has, at every $j>i$, the representation $P_j(Y\cap V_b)$. We call $i$ a support. A bounded family in the following precise sense has one common support. If $I\in V_\Theta$ and $(Y_x:x\in I)$ is any external family of elements of $M$, the least jump supporting $Y_x$ exists and these jumps are bounded in $\Theta$ by closedness. At one greater stage $j$ with $I\in V_b$, the code

$$
 \{(x,y):x\in I,\ y\in Y_x\cap V_b\}
$$

lifts to the joint code for the entire family. The use of least ordinals avoids a choice of supporting maps.

The class $A$ belongs to $M$ since the transitions preserve it as a predicate. Likewise $i\in M$ as a graph, since all $j\cdot k$ with $i<j<k$ preserve $i$ and $i$ fixes their jumps. For any $j>i$, code $E_{ij}$ as

$$
                  \{(X,y):X\in V_{a+1},\ y\in E_{ij}(X)\}.
$$

This is in $V_{b+1}$. Each transition from $j$ sends it to the corresponding code, by the triangle and pointwise fixation of $V_{a+1}$. Its image in $M$ codes all of $P_i$.

## 3. The entire local action

For $i<j<k$, $j\cdot k$ fixes every $Y$ supported at $i$, as a predicate. To see this take $l>k$ and $e=j\cdot k$. On $X\subseteq V_\lambda$, both $j$ and $k$ fix $l(X)$, so $e(l(X))=l(X)$. Hence $e\cdot l$ agrees with $l$ on $V_{\lambda+1}$. Using $e\cdot i=i$, transport equality through $i$ to conclude that $e$ fixes $E_{il}(Y\cap V_a)$. Taking cofinally many cuts proves the claim.

Every $i\in K$ extends to an elementary selfmap of $M$ by

$$
               i^+(Y)=\bigcup_{\xi<\Theta}i(Y\cap V_\xi).
$$

Indeed for $j>i$ the restrictions $i\restriction V_{b+1}$ are elementary selfmaps there. Every subsequent transition commutes with $i$ by the second equation of 07 and the usual identity for application. Thus the displayed rule is exactly their action on the limit. The same proof works for any finite term in the original maps under composition and application. All sufficiently late transitions preserve each constituent as a predicate, hence preserve the term as a predicate, and every sufficiently late jump is fixed by the term.

For each finite tuple of class parameters $\vec Y$ from $M$ the class

$$
 T_{\vec Y}=\{(n,\vec x):\vec x\in V_\Theta^{<\omega},\
                     M\models\varphi_n(\vec x,\vec Y)\}
$$

belongs to $M$. At every sufficiently late support $j$, the corresponding code uses the full truth of $V_{b+1}$ with those parameters restricted to $V_b$ and all set parameters in $V_b$. The map $j\cdot k$ is elementary on $V_\Theta$, which contains the whole bounded satisfaction calculation, so it sends this code to the next. Elementarity of $P_j$ identifies the limit with the displayed class. This concerns truth with a fixed list of class parameters and arbitrary set parameters. No internal satisfaction predicate for arbitrary varying class parameters follows.

## 4. Existential second-order correctness

Regard $M$ as a two-sorted structure with set part $V_\Theta$ and classes $M$. For any fixed first-order formula in the set sort allowing finitely many class predicates,

$$
 (V_\Theta,V_{\Theta+1})\models\exists X\,\varphi(X,\vec Y,\vec x)
 \quad\Longleftrightarrow\quad
 (V_\Theta,M)\models\exists X\,\varphi(X,\vec Y,\vec x),
$$

provided the parameters belong to the smaller structure. The implication from right to left uses the common full set sort. For the other direction take an actual witness. The club of cuts reflecting the finite first-order calculation in these predicates meets the stationary set of jumps above all supports. This club is obtained using least ranks of witnesses for the relevant existential subformulas and closedness of $\Theta$, without making simultaneous choices of witnesses. At such a cut $b$, restricting the witness to $V_b$ proves the formula at $V_{b+1}$. Applying $P_j$ for $j(\lambda)=b$ proves the right side. A finite tuple of existential class variables is equivalent to one by tagging.

In particular the truth of “there is an elementary selfmap of $V_\Theta$ preserving these predicates with the specified critical point and jump” is correct. Include satisfaction classes for the first-order set structure among the existential variables and check their recursion in first-order terms.

## 5. A sharp coding obstruction

No member of $M$ codes a family of classes indexed by $V_\Theta$ that covers all of $M$. Indeed the class complementary to the diagonal of any such relation belongs to $M$, by the corresponding comprehension instance at any support and elementarity. Consequently, although every $P_i$ individually and their bounded joint codes occur, one cannot require a single class of $M$ coding a cofinal sequence of the full $P_i$'s with indices in $V_\Theta$. Their sections, with an additional argument in $V_{i(\lambda)+1}$, would cover $M$.

The obstruction is internal. Externally $M$ admits the surjection obtained by using the least supporting jump and a bounded cut as data when a canonical supporting transition at each jump exists. No such choice is used or needed above.
