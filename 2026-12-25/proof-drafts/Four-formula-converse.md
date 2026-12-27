# Why the four formulas suffice in both directions

> Historical draft. See the [current paper](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/No-Berkeley.md) and [Lean verification](https://github.com/hzyhhzy/large-cardinal-research/blob/dbd38d1d69f10c240b806e2f6db9d87e9e9def2d/berkeley/lean/README.md) for the main result.

Work in ZF. Let $\delta$ be an ordinal, let $C\subseteq\delta$ be fixed, and assume that for every transitive set $N$ containing $\delta$ there is $j:N\to N$ with critical point in $C$ satisfying the four tests of the finite fragment. It preserves and reflects $=$ and $\in$, sends each top point to a top point, and carries every unordered pair in $N$ to the corresponding pair of images. A top point of $N$ is an element of $N$ that does not belong to any member of $N$.

**Proposition.** For every transitive $M$ containing $\delta$ there is an elementary embedding $q:M\to M$ with critical point in $C$.

The converse follows by testing the four formulas. Thus the two versions of the response property agree in ZF, including the proto-Berkeley, Berkeley and club Berkeley cases.

## A fixed parameter

Given any set $p$, take a transitive set $A$ containing $\delta,p,\{p\}$. Let $B=A\setminus\{p\}$ and $N=A\cup\{B\}$. Then $B\ne p$, since $\{p\}\in B$ and $\{p\}\notin p$. Also $B\notin A$, since otherwise $B\in B$. Thus $B$ is the unique top point of $N$. Indeed, each $x\in A$ belongs either to $B$ or to $\{p\}$. The response fixes $B$ and then $p$, the unique point distinct from $B$ outside $B$. Preservation of unordered pairs gives preservation of Kuratowski ordered pairs. Consequently we may request that any finite list of parameters be fixed by coding it as a single tuple. Fixing the graph of an operation, with its arguments in the model, yields $j(F(x))=F(j(x))$. Several arguments may be encoded by ordered pairs or curried graphs.

## Operations on sets of assignments

Fix $M$ as above. Take $S={}^\omega M$ and $X=\mathcal P(S)$. For $i,k<\omega$ form

$$
E_{ik}=\{s\in S:s(i)=s(k)\},
\qquad
R_{ik}=\{s\in S:s(i)\in s(k)\}.
$$

For $x\in M$ let $x^\frown s$ denote the sequence beginning with $x$ and continuing with $s$. For $P\in X$ put

$$
Q(P)=\{s\in S:\forall x\in M\ (x^\frown s\in P)\}.
$$

Request the fixed parameters $M,S,X,\omega,0$, the successor graph on $\omega$, the evaluation graph on $S\times\omega$, the two tables $E,R$, intersection and relative complementation on $X$, and $Q$. These are sets available by the usual axioms of ZF. Their definitions contain no truth predicate.

The resulting $j$ fixes every natural number by induction and takes $M$ into $M$. Put $q=j\upharpoonright M$. Since $\delta\in M$ and $M$ is transitive, $q$ has the same critical point as $j$. For each $s\in S$, $j(s)$ belongs to $S$ and

$$
j(s)(i)=q(s(i))\qquad (i<\omega).
$$

Let $H=\{P\in X:j(P)=P\}$. It contains every $E_{ik},R_{ik}$ and is closed under intersection, relative complement and $Q$. By induction, it therefore contains the set of assignments satisfying each first-order membership formula with its variables assigned to coordinates in $\omega$. In the quantifier step, assign the new variable to coordinate $0$ and increase every old coordinate by one. Applying $Q$ to the resulting set gives the required set for the universal quantifier. This is an ordinary induction on finite formulas, valid inside ZF.

For each formula with a tuple of parameters from $M$, use the tuple as the first coordinates of an assignment in $S$, filling unused coordinates with $\delta$. If $P$ is the associated set of satisfying assignments, preservation and reflection of membership give

$$
s\in P\quad\Longleftrightarrow\quad j(s)\in j(P)=P.
$$

The coordinates on the right are precisely the images under $q$ of those on the left. This proves elementarity.

In particular the converse uses no assumption that $j$ preserves arbitrary infinite unions, that it maps $S$ onto $S$, or that some set of representatives can be chosen for all assignments. Each assignment extends a finite tuple by a specified constant. All the arguments can be conducted in an arbitrary model of ZF with its own natural numbers, assignments and finite syntax.

The direct negative result in Lean needs only the implication from full elementary embeddings to the four tests.
