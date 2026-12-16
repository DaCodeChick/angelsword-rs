// Parse asar header and list files with sizes/offsets
import fs from 'fs';
const p = process.argv[2];
const fd = fs.openSync(p, 'r');
const sizeBuf = Buffer.alloc(16);
fs.readSync(fd, sizeBuf, 0, 16, 0);
// asar pickle format: 4 uint32s: [4, headerSizePickleSize, ..., jsonStringSize]
const vals = [sizeBuf.readUInt32LE(0), sizeBuf.readUInt32LE(4), sizeBuf.readUInt32LE(8), sizeBuf.readUInt32LE(12)];
const jsonSize = vals[3];
const headerBuf = Buffer.alloc(jsonSize);
fs.readSync(fd, headerBuf, 0, jsonSize, 16);
const header = JSON.parse(headerBuf.toString('utf8'));
const out = [];
function walk(node, path, baseOffset) {
  for (const [name, ent] of Object.entries(node.files || {})) {
    const full = path + '/' + name;
    if (ent.files) walk(ent, full, baseOffset);
    else out.push({ path: full, size: ent.size, offset: ent.offset !== undefined ? parseInt(ent.offset,10) : null, unpacked: !!ent.unpacked });
  }
}
walk(header, '', 0);
out.sort((a,b)=>a.path.localeCompare(b.path));
console.log(JSON.stringify({headerSize: vals, count: out.length, files: out}, null, 1));
