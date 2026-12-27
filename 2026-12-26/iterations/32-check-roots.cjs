"use strict";
// Standard Node.js, no dependencies, no file I/O. See 32-bounded-counts.md.
const assert = require("node:assert/strict");
const N = 10, mod = 65521;
const id = Array.from({length: N*N}, (_,i) => +(i%N === Math.floor(i/N)));
const gen = id.slice(), inv = id.slice();
gen[0] = mod-1; gen[1] = 2; gen[N] = 1; gen[N+1] = 0;
inv[0] = 0; inv[1] = 1; inv[N] = inv[N+1] = (mod+1)/2;
function mul(a,b) {
    const out = new Array(N*N);
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
        let z = 0;
        for (let k = 0; k < N; k++) z += a[i*N+k]*b[k*N+j];
        out[i*N+j] = z%mod;
    }
    return out;
}
function shift(a) {
    for (let i = 0; i < N; i++) {
        assert.equal(a[(N-1)*N+i], +(i === N-1));
        assert.equal(a[i*N+N-1], +(i === N-1));
    }
    return id.map((x,i) => i < N || i%N === 0 ? x : a[i-N-1]);
}
assert.deepEqual(mul(gen,inv),id);
assert.deepEqual(mul(mul(gen,shift(gen)),gen),mul(mul(shift(gen),gen),shift(gen)));
const inverse = w => w.slice().reverse().map(i => -i);
const sh = w => w.map(i => i + Math.sign(i));
function reduce(w) {
    const a = [];
    for (const i of w) {
        if (a.at(-1) === -i) a.pop();
        else a.push(i);
    }
    return a;
}
// Each rewrite follows from an Artin relation. Only successful reductions
// to the empty word are used. No completeness theorem is needed.
function reverseFraction(w) {
    const a = [], q = w.slice().reverse();
    let steps = 0;
    while (q.length > 0) {
        if (++steps > 10000000) throw Error("Reversing limit exceeded");
        const x = q.pop(), y = a.at(-1);
        if (!(x > 0 && y < 0)) { a.push(x); continue; }
        a.pop();
        if (x === -y) continue;
        if (Math.abs(x+y) > 1) q.push(y,x);
        else q.push(y,-x,-y,x);
    }
    return a;
}
let certificates = 0;
function certifyEqual(a,b) {
    const v = reverseFraction(reduce(a.concat(inverse(b))));
    let i = v.findIndex(t => t < 0);
    if (i === -1) i = v.length;
    const u = reverseFraction(inverse(v.slice(0,i)).concat(inverse(v.slice(i))));
    assert.equal(u.length,0);
    certificates++;
}
const x = {m:id, inv:id, e:0, w:[], h:1};
function app(a,b) {
    return {
        m: mul(mul(mul(a.m,shift(b.m)),gen),shift(a.inv)),
        inv: mul(mul(mul(shift(a.m),inv),shift(b.inv)),a.inv),
        e:b.e+1, w:reduce(a.w.concat(sh(b.w),1,sh(inverse(a.w)))),
        h:1+Math.max(a.h,b.h)
    };
}
const key = a => a.join(",");
const j = [x];
for (let i = 1; i <= 5; i++) j.push(app(x,j.at(-1)));
function insert(table,a) {
    const k = key(a.m), old = table.get(k);
    if (old) {
        certifyEqual(old.w,a.w);
        if (old.h <= a.h) return false;
    }
    table.set(k,a);
    return !old;
}
function rootOf(a,r) {
    if (a.e !== r-1) return false;
    const sq = app(a,a);
    if (key(sq.m) !== key(j[r].m)) return false;
    certifyEqual(sq.w,j[r].w);
    return true;
}
function showCounts(h,level) {
    const byDegree = [], bySquare = [];
    for (const a of level) byDegree[a.e] = (byDegree[a.e] || 0) + 1;
    for (let r = 1; r <= 5; r++) bySquare.push(level.filter(a => rootOf(a,r)).length);
    console.log({height:h, total:level.length, byDegree, bySquare});
}
let level = [x];
showCounts(1,level);
for (let h = 2; h <= 6; h++) {
    const next = new Map();
    insert(next,x);
    for (const a of level) for (const b of level) insert(next,app(a,b));
    level = Array.from(next.values());
    showCounts(h,level);
}
assert.equal(level.length,1930);
// W = a . b implies W . W = a . (b . b). Use its matrix equation
// before certifying the exact equality and any identification of words.
function squareIndex(bs) {
    const out = new Map();
    for (const b of bs) {
        const k = key(shift(app(b,b).m));
        if (!out.has(k)) out.set(k,[]);
        out.get(k).push(b);
    }
    return out;
}
function findProducts(as,index,r) {
    const out = new Map();
    let matched = 0;
    for (const a of as) {
        const q = mul(mul(mul(a.inv,j[r].m),shift(a.m)),inv);
        const list = index.get(key(q));
        if (!list) continue;
        for (const b of list) {
            matched++;
            const t = app(a,b);
            if (insert(out,t)) assert(rootOf(t,r));
        }
    }
    console.log({r, matched, roots:out.size});
    return out;
}
const r4at7 = findProducts(level,squareIndex(level.filter(b => b.e === 2)),4);
const r5at7 = findProducts(level,squareIndex(level.filter(b => b.e === 3)),5);
assert.equal(r4at7.size,41);
assert.equal(r5at7.size,3763);
// At height 8 for J_4, the right input b has degree 2.
// For the left input a, a . J_4 = (a . a) . J_4 implies that
// shift(beta_a) sigma_1 shift(beta_a)^(-1) is in B_5.
// Thus the first column of M_a is supported on positions 1 to 4.
function* rights() {
    for (const p of level) for (const q of level) if (q.e === 1) yield app(p,q);
}
function* lefts() {
    yield x;
    for (const p of level) for (const q of level) {
        let ok = true;
        for (let row = N-1; row >= 4; row--) {
            let z = -p.m[row*N];
            for (let k = 0; k < N-1; k++) z += p.m[row*N+k+1] * q.m[k*N];
            if (z%mod !== 0) { ok = false; break; }
        }
        if (ok) yield app(p,q);
    }
}
const r4at8 = findProducts(lefts(),squareIndex(rights()),4);
assert.equal(r4at8.size,45);
// A second finite representation for some support comparisons.
// The positive crossing acts on two permutations by (a,b) -> (aba^-1,a).
// No faithfulness is assumed. Different outputs certify inequality.
function hurwitz(word) {
    let state = 123456;
    const colors = Array.from({length:N}, () => {
        const a = Array.from({length:23},(_,i) => i);
        for (let i = a.length-1; i > 0; i--) {
            state = state*16807%2147483647;
            const j = state%(i+1);
            [a[i],a[j]] = [a[j],a[i]];
        }
        return a;
    });
    const compose = (a,b) => b.map(i => a[i]);
    const invert = a => a.map((_,i) => a.indexOf(i));
    for (const g of word) {
        const i = Math.abs(g)-1, a = colors[i], b = colors[i+1];
        if (g > 0) {
            colors[i] = compose(compose(a,b),invert(a));
            colors[i+1] = a;
        } else {
            colors[i] = b;
            colors[i+1] = compose(compose(invert(b),a),b);
        }
    }
    return colors.join(",");
}
function support(a,r) {
    let s = "";
    for (let i = 0; i < r; i++) {
        const u = app(j[i],a), v = app(j[i+1],a);
        if (key(u.m) === key(v.m) && hurwitz(u.w) === hurwitz(v.w)) certifyEqual(u.w,v.w);
        else s += i;
    }
    return s;
}
for (const [r,roots] of [[4,r4at8],[5,r5at7]]) {
    const bySupport = {}, byHeight = {};
    for (const a of roots.values()) {
        const s = support(a,r);
        bySupport[s] = (bySupport[s] || 0) + 1;
        byHeight[a.h] = (byHeight[a.h] || 0) + 1;
    }
    console.log({r, bySupport, byHeight});
}
const u = j[1], c = app(u,x), d = app(c,u);
const A = app(x,app(x,d)), B = app(d,c), C = app(B,d);
for (const [U,V] of [[A,C],[C,A]]) for (const y of [u,c]) {
    const t = app(app(U,B),app(V,y));
    assert(rootOf(t,4));
    assert.equal(t.h,8);
    assert(!r4at7.has(key(t.m)));
    assert(r4at8.has(key(t.m)));
    assert.equal(support(t,4),"0123");
}
console.log({certificates});
