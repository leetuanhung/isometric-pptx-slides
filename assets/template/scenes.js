// Scenes of the deck. w and h are slide points (the slide is 960x540), so labels keep their real size.
// Ground units: +x goes right and down, +y goes right and up, so (n, n) runs straight to the right.
import { tag, B, F, P, bad, ok } from './tool/engine/kit.js';

const row = (i, s = 6) => [i * s, i * s];                                   // a straight line, left to right
const go = (route, kind = 'msg', at = .5, glyph) => ({ route, kind, at, glyph }); // a packet that keeps moving

export const SCENES = {
  // Cover and closing slide: 470x400, no frame
  bia: { w: 470, h: 400, entities: { u: F(0, 0, 'alice', 'Người dùng', 'user'), r: P('cabinet', 6, 6, 'Resolver', 'database', { drawers: [{ label: 'CACHE', tone: 'blue' }, { label: 'TTL', tone: 'gold' }] }), s: P('rack', 13, 13, 'Máy chủ web', 'server', { n: 2 }) },
    links: { a: { from: 'u', to: 'r' }, b: { from: 'r', to: 's', tone: 'green' } }, flows: [go(['a', 'b'], 'msg', .25)] },

  // Full width flow: 888x222
  luong: { w: 888, h: 222, entities: { u: F(...row(0), 'alice', 'Trình duyệt', 'user'), r: P('cabinet', ...row(1), 'Resolver', 'database', { drawers: [{ label: 'CACHE', tone: 'blue' }] }), root: B(...row(2), 'root', 'globe', 'violet'), tld: B(...row(3), '.vn', 'network', 'blue'), auth: P('rack', ...row(4), 'Máy chủ của miền', 'server') },
    links: { a: { from: 'u', to: 'r', label: '1' }, b: { from: 'r', to: 'root', label: '2' }, c: { from: 'root', to: 'tld', label: '3' }, d: { from: 'tld', to: 'auth', label: '4' } }, flows: [go(['a', 'b', 'c', 'd'], 'msg', .1)] },

  // Two scenes side by side: 435x262 each
  that: { w: 435, h: 262, entities: { u: F(0, 0, 'alice', 'Người dùng', 'user'), r: P('cabinet', 3, 11, 'Resolver', 'database', { drawers: [{ label: 'bank.vn', tone: 'green' }], tags: [tag('bản ghi đúng', 'green')] }), s: P('window', 6, 22, 'Trang thật', 'globe', { bar: 'bank.vn', barTone: 'green' }) },
    links: { a: { from: 'u', to: 'r' }, b: { from: 'r', to: 's', tone: 'green' } }, flows: [go(['a', 'b'], 'sealed', .25)] },
  gia: { w: 435, h: 262, entities: { u: F(0, 0, 'alice', 'Người dùng', 'user'), r: P('cabinet', 3, 11, 'Resolver', 'database', { drawers: [{ label: 'bank.vn', tone: 'red' }], badge: bad, tags: [tag('bản ghi bị đổi', 'red')] }), s: P('window', 6, 22, 'Trang giả', 'skull', { bar: 'bank.vn', barTone: 'red' }) },
    links: { a: { from: 'u', to: 'r' }, b: { from: 'r', to: 's', style: 'infected' } }, flows: [go(['a', 'b'], 'attack', .75)] },

  // Tall scene next to text: 440x396
  dnssec: { w: 440, h: 396, entities: { key: P('safe', 19, -3, 'Khóa ký', 'key', { tone: 'gold' }), auth: P('rack', 0, 0, 'Máy chủ miền', 'server', { n: 2 }), r: P('gate', 4, 17, 'Kiểm chữ ký', 'shieldCheck', { sign: 'RRSIG', state: 'ok', badge: ok }) },
    links: { a: { from: 'key', to: 'auth', label: 'ký', at: .5 }, b: { from: 'auth', to: 'r', tone: 'green', label: 'bản ghi đã ký' } }, flows: [go(['a', 'b'], 'sealed', .9)] },
};
