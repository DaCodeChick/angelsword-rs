// Strip ALL whitespace outside strings/template literals/comments and regex
// literals; if the two stripped streams are identical, the files differ only in
// inter-token whitespace (semantics-preserving beautification, modulo ASI risk).
import { readFileSync } from "node:fs";

function scan(src) {
  const out = [];
  let i = 0, n = src.length;
  const outStr = () => out.join("");
  const prevWord = () => {
    const m = outStr().match(/([A-Za-z_$][\w$]*)[^A-Za-z_$]*$/);
    return m ? m[1] : "";
  };
  while (i < n) {
    const c = src[i];
    if (c === "/" && src[i + 1] === "/") {
      while (i < n && src[i] !== "\n") i++;
    } else if (c === "/" && src[i + 1] === "*") {
      i += 2;
      while (i < n && !(src[i] === "*" && src[i + 1] === "/")) i++;
      i += 2;
    } else if (c === '"' || c === "'" || c === "`") {
      const q = c; out.push(c); i++;
      while (i < n) {
        if (src[i] === "\\") { out.push(src[i], src[i + 1]); i += 2; continue; }
        out.push(src[i]);
        if (src[i] === q) { i++; break; }
        i++;
      }
    } else if (c === "/" && /^(return|typeof|case|in|of|new|delete|void|do|else|yield|await)$/.test(prevWord())) {
      out.push(c); i++;
      let inClass = false;
      while (i < n) {
        if (src[i] === "\\") { out.push(src[i], src[i + 1]); i += 2; continue; }
        if (src[i] === "[") inClass = true;
        if (src[i] === "]") inClass = false;
        if (src[i] === "/" && !inClass) { out.push(src[i]); i++; break; }
        if (src[i] === "\n") break;
        out.push(src[i]); i++;
      }
      while (i < n && /[gimsuyv]/.test(src[i])) { out.push(src[i]); i++; }
    } else if (/\s/.test(c)) {
      i++;
      while (i < n && /\s/.test(src[i])) i++;
    } else {
      out.push(c);
      i++;
    }
  }
  return out.join("");
}

const a = scan(readFileSync(process.argv[2], "utf8"));
const b = scan(readFileSync(process.argv[3], "utf8"));
if (a === b) {
  console.log("WHITESPACE-ONLY DIFFERENCES (stripped streams identical), len=" + a.length);
} else {
  let i = 0;
  while (i < Math.min(a.length, b.length) && a[i] === b[i]) i++;
  console.log("DIFFER: lengths", a.length, b.length, "first diff at", i);
  console.log("A: ..." + JSON.stringify(a.slice(Math.max(0, i - 100), i + 100)));
  console.log("B: ..." + JSON.stringify(b.slice(Math.max(0, i - 100), i + 100)));
}