// ban.js — the people of the channel, drawn by hand for its pictures: few lines, one weight, flat colours, faces first. Every head has its middle at 0,0
const INK = '#2a1838', W = 13, o = (f, w = W) => `fill="${f}" stroke="${INK}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`, l = (c = INK, w = W) => `fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`, n = f => `fill="${f}"`;
const clip = (id, d) => `<clipPath id="${id}"><path d="${d}"/></clipPath>`;
const FL = 'M-154,-60 C-162,86 -92,170 0,170 C92,170 162,86 154,-60 C150,-170 -150,-170 -154,-60Z', TL = 'M-186,96 C-214,-60 -176,-240 8,-250 C172,-252 224,-90 192,96 C172,52 162,6 152,-44 C112,-62 76,-100 58,-146 C10,-88 -84,-58 -144,-48 C-152,2 -164,52 -186,96Z';
const linh = `
 <path ${o('#3d3070')} d="M-198,-20 C-214,-176 -108,-262 14,-262 C144,-262 222,-166 212,-16 C210,60 232,110 218,170 C208,212 150,216 100,196 L-100,196 C-150,218 -210,212 -218,170 C-228,110 -190,56 -198,-20Z"/>
 <path ${n('#291f50')} d="M-150,30 L150,30 L128,188 L-128,188Z"/>
 <path ${o('#eeb08a')} d="M-42,110 L-42,236 L42,236 L42,110Z"/>
 <path ${o('#ffd5b4')} d="${FL}"/><g clip-path="url(#fl)"><path ${n('#f5b990')} transform="translate(0,20)" d="${TL}"/><ellipse cx="-104" cy="76" rx="36" ry="23" ${n('#ff9d8e')}/><ellipse cx="104" cy="76" rx="36" ry="23" ${n('#ff9d8e')}/></g><path ${l()} d="${FL}"/>
 <ellipse cx="-64" cy="26" rx="20" ry="27" ${n(INK)}/><ellipse cx="64" cy="26" rx="20" ry="27" ${n(INK)}/><circle cx="-57" cy="15" r="8" fill="#fff"/><circle cx="71" cy="15" r="8" fill="#fff"/>
 <path ${l(INK, 10)} d="M-82,8 L-100,-3 M82,8 L100,-3"/>
 <path ${l('#d98a66', 9)} d="M-8,60 Q2,69 12,60"/>
 <path ${n('#3d3070')} d="${TL}"/><path ${l()} d="M-186,96 C-164,52 -152,2 -144,-48 C-84,-58 10,-88 58,-146 C76,-100 112,-62 152,-44 C162,6 172,52 192,96"/>
 <path ${l(INK, 12)} d="M-94,-24 Q-68,-46 -40,-34 M40,-38 Q68,-54 94,-32"/>
 <path ${l('#7d6cc4', 18)} d="M-120,-150 Q-72,-204 0,-210"/><path ${l('#7d6cc4', 18)} d="M36,-210 L44,-208"/>`;
const FK = 'M-126,-110 L-126,34 C-122,112 -66,152 0,152 C66,152 122,112 126,34 L126,-110Z', TK = 'M-140,6 C-156,-60 -160,-112 -132,-146 C-134,-196 -60,-232 24,-224 C92,-250 186,-222 172,-158 C168,-140 156,-130 152,-122 C158,-80 150,-36 140,6 C130,-30 124,-58 108,-90 C52,-72 -10,-92 -44,-112 C-62,-86 -92,-74 -112,-68 C-126,-44 -132,-22 -140,6Z';
const khoa = `
 <path ${o('#e5a676')} d="M-122,-6 C-162,-26 -168,46 -116,46Z"/><path ${o('#e5a676')} d="M122,-6 C162,-26 168,46 116,46Z"/>
 <path ${o('#e5a676')} d="${FK}"/><g clip-path="url(#fk)"><path ${n('#cf8a59')} transform="translate(0,18)" d="${TK}"/></g>
 <ellipse cx="-50" cy="24" rx="17" ry="21" ${n(INK)}/><ellipse cx="56" cy="24" rx="17" ry="21" ${n(INK)}/>
 <path ${n('#e5a676')} d="M-80,-6 H-20 V18 H-80Z M26,-6 H86 V18 H26Z"/><path ${l(INK, 12)} d="M-78,18 H-24 M30,18 H84"/>
 <path ${l('#b87446', 9)} d="M6,44 Q20,58 2,64"/><path ${l(INK, 12)} d="M-28,100 Q14,116 48,86"/>
 <path ${o('#4d2d22')} d="${TK}"/><path ${l('#4d2d22', 16)} d="M-84,-18 L-28,-12 M28,-28 Q58,-46 88,-28"/>
 <path ${l('#875642', 15)} d="M-86,-160 Q-30,-192 40,-186"/><path ${l(INK, 10)} d="M44,-136 Q104,-138 140,-168"/>`;
const curl = [[-132, -56, 44], [-114, -122, 50], [-56, -168, 54], [18, -180, 54], [86, -154, 52], [130, -96, 48], [138, -34, 38], [-70, -96, 46], [0, -112, 50], [70, -96, 44], [-142, -6, 32], [44, -140, 46], [-20, -140, 46]];
const FM = 'M-120,-110 L-120,34 C-116,112 -62,150 0,150 C62,150 116,112 120,34 L120,-110Z', cs = (d, y = 0) => curl.map(([x, yy, r]) => `<circle cx="${x}" cy="${yy + y}" r="${r + d}"/>`).join('');
const minh = `
 <path ${o('#d69668')} d="M-116,-2 C-154,-20 -158,50 -110,48Z"/><path ${o('#d69668')} d="M116,-2 C154,-20 158,50 110,48Z"/>
 <path ${o('#d69668')} d="${FM}"/><g clip-path="url(#fm)"><g ${n('#bd7a4d')}>${cs(6, 16)}</g></g>
 <g ${n(INK)}>${cs(6)}</g><g ${n('#633826')}>${cs(-6)}</g>
 <path ${l('#96624a', 13)} d="M-74,-186 Q-48,-204 -24,-188 M28,-194 Q54,-206 74,-188 M-130,-132 Q-114,-150 -94,-142 M-30,-122 Q-6,-140 16,-124"/>
 <circle cx="-55" cy="26" r="47" ${o('#fff')}/><circle cx="55" cy="26" r="47" ${o('#fff')}/><path ${l()} d="M-9,20 Q0,12 9,20"/>
 <ellipse cx="-63" cy="34" rx="15" ry="19" ${n(INK)}/><ellipse cx="43" cy="34" rx="15" ry="19" ${n(INK)}/>
 <path ${o('#7b1f33', 12)} d="M-36,94 Q0,102 36,94 Q32,134 0,134 Q-32,134 -36,94Z"/><path ${n('#fff')} d="M-27,101 Q0,107 27,101 L25,110 Q0,115 -25,110Z"/>`;
const mom = `<path ${o('#a8324a', 9)} d="M-20,108 C-20,88 20,88 20,108 C20,126 -20,126 -20,108Z"/><path ${l('#e58f7c', 7)} d="M-42,96 Q-50,110 -42,124 M42,96 Q50,110 42,124"/>`;
const straw = (x0, y0, x1, y1, w) => { const L = Math.hypot(x1 - x0, y1 - y0), a = Math.atan2(y1 - y0, x1 - x0) * 180 / Math.PI; return `<g transform="translate(${x0},${y0}) rotate(${a})"><path ${o('#ffdf5e')} d="M0,${-w / 2} H${L} V${w / 2} H0Z"/><path ${n('#e0b434')} d="M5,${w * .12} H${L} V${w * .12 + 5} H5Z"/></g>`; };
const chu = (x, y, s, a = 0) => `<g transform="translate(${x},${y}) rotate(${a}) scale(${s})" fill="#22418f" font-family="Barlow" text-anchor="middle"><text font-size="44" y="0">KHOA LUẬT</text><text font-size="17.5" y="27">TRƯỜNG ĐẠI HỌC KINH TẾ</text><text font-size="17.5" y="46">ĐẠI HỌC ĐÀ NẴNG</text></g>`;
const cup = `
 <path d="M-112,44 C-112,-50 112,-50 112,44Z" fill="rgba(255,255,255,.6)" stroke="${INK}" stroke-width="${W}"/>
 <path ${o('#dca066')} d="M-116,60 L116,60 L92,330 L-92,330Z"/><path ${n('#c08048')} d="M52,60 L109,60 L86,324 L36,324Z"/><path ${n('#fff4e2')} d="M-109,60 L109,60 L106,98 L-106,98Z"/><path ${n('rgba(255,255,255,.5)')} d="M-92,104 L-66,104 L-52,320 L-76,320Z"/>
 ${[[-52, 196], [6, 188], [58, 200], [-26, 238], [34, 240], [-66, 246], [76, 246]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="25" ${n('#35190f')}/><circle cx="${a - 8}" cy="${b - 9}" r="6" fill="#fff" opacity=".8"/>`).join('')}
 <path ${l()} d="M-116,60 L116,60 L92,330 L-92,330Z"/><rect x="-134" y="30" width="268" height="44" rx="20" ${o('#fff')}/>`;
const shirt = (x, y, s) => `<g transform="translate(${x},${y}) scale(${s})"><path ${o('#fff')} d="M-210,700 C-206,190 -178,84 -64,44 L64,44 C178,84 206,190 210,700Z"/><path ${n('#dfe6f5')} d="M-203,700 C-200,250 -190,170 -150,110 C-150,240 -140,400 -130,700Z"/><path ${o('#fff')} d="M-60,34 L-106,98 L-36,134 L0,74 L36,134 L106,98 L60,34Z"/><path ${l('#2459ad', 12)} d="M-90,92 L-40,117 M90,92 L40,117"/></g>`;

const cuoi = `<path ${o('#7b1f33', 12)} d="M-46,92 Q0,104 46,92 Q42,146 0,146 Q-42,146 -46,92Z"/><path ${n('#fff')} d="M-36,100 Q0,110 36,100 L34,112 Q0,120 -34,112Z"/><path ${n('#ff8a94')} d="M-20,138 Q0,120 20,138 Q0,144 -20,138Z"/>`;
const FT = 'M-104,-120 L-108,44 C-104,134 -56,184 0,184 C56,184 104,134 108,44 L104,-120Z', TT = 'M-120,10 C-136,-70 -136,-150 -92,-188 C-40,-228 62,-228 102,-182 C138,-146 134,-70 120,10 C114,-26 108,-60 94,-96 C40,-114 -16,-116 -66,-98 C-94,-78 -108,-46 -120,10Z';
const thay = `
 <path ${o('#dda77c')} d="M-104,0 C-142,-18 -146,52 -98,52Z"/><path ${o('#dda77c')} d="M104,0 C142,-18 146,52 98,52Z"/>
 <path ${o('#dda77c')} d="${FT}"/><g clip-path="url(#ft)"><path ${n('#c78c5f')} transform="translate(0,18)" d="${TT}"/></g>
 <path ${l('#c78c5f', 8)} d="M-76,72 Q-56,84 -34,76 M34,76 Q56,84 76,72"/>
 ${[-54, 54].map(x => `<rect x="${x - 45}" y="-12" width="90" height="72" rx="20" ${o('#fff')}/><path ${n('#dda77c')} d="M${x - 38},-5 H${x + 38} V22 H${x - 38}Z"/><path ${l(INK, 11)} d="M${x - 40},22 H${x + 40}"/><path ${n(INK)} d="M${x - 24},22 H${x + 4} C${x + 4},48 ${x - 24},48 ${x - 24},22Z"/>`).join('')}<path ${l()} d="M-9,14 Q0,8 9,14"/>
 <path ${l('#b87446', 10)} d="M2,50 Q20,78 -4,82"/>
 <path ${n('#3a3644')} d="M-56,116 C-40,92 -12,92 0,102 C12,92 40,92 56,116 C34,120 14,122 0,114 C-14,122 -34,120 -56,116Z"/><path ${l(INK, 10)} d="M-18,142 H18"/>
 <path ${o('#5b5868')} d="${TT}"/><path ${n('#a3a0b2')} d="M-112,-10 C-120,-60 -116,-90 -102,-100 C-98,-72 -100,-44 -106,-20Z M112,-10 C120,-60 116,-90 102,-100 C98,-72 100,-44 106,-20Z"/>
 <path ${l('#8a8798', 13)} d="M-66,-166 Q-10,-196 60,-176"/><path ${l(INK, 9)} d="M-6,-216 Q-14,-248 14,-256"/>
 <path ${l('#3a3644', 16)} d="M-86,-34 L-30,-36 M30,-36 L86,-34"/>`;
const FV = 'M-116,-110 C-126,50 -62,166 0,170 C62,166 126,50 116,-110Z', TV = 'M-134,16 C-156,-120 -96,-212 0,-214 C96,-212 156,-120 134,16 C126,-40 104,-92 44,-122 C-6,-98 -86,-82 -112,-50 C-122,-30 -128,-8 -134,16Z';
const vy = `
 <path ${o('#231a33')} d="M60,-176 C150,-230 236,-150 226,-20 C220,70 250,130 206,214 C178,150 158,90 156,10 C152,-70 120,-130 60,-150Z"/><path ${l('#5a4a7d', 11)} d="M168,-128 Q204,-60 194,20"/>
 <path ${o('#ffdcc6')} d="${FV}"/><g clip-path="url(#fv)"><path ${n('#f0bd9f')} transform="translate(0,16)" d="${TV}"/><ellipse cx="-78" cy="82" rx="28" ry="16" ${n('#ffb3a5')}/><ellipse cx="78" cy="82" rx="28" ry="16" ${n('#ffb3a5')}/></g><path ${l()} d="${FV}"/>
 ${[-52, 52].map(x => `<path ${n(INK)} d="M${x - 19},22 H${x + 15} C${x + 15},56 ${x - 19},56 ${x - 19},22Z"/><circle cx="${x + 3}" cy="32" r="5" fill="#fff"/><path ${l(INK, 12)} d="M${x - 30},22 H${x + 30}"/>`).join('')}<path ${l(INK, 9)} d="M-84,20 L-102,8 M84,20 L102,8"/>
 <path ${l(INK, 8)} d="M-94,0 C-96,66 -20,72 -14,18 C-12,-2 -80,-6 -94,0Z M94,0 C96,66 20,72 14,18 C12,-2 80,-6 94,0Z M-14,16 Q0,8 14,16"/>
 <path ${l('#d98a66', 8)} d="M-6,70 Q3,78 11,70"/><path ${o('#e2263f', 9)} d="M-34,112 Q-14,96 0,106 Q14,96 34,112 Q0,142 -34,112Z"/><path ${l(INK, 6)} d="M-28,113 Q0,120 28,113"/><circle cx="52" cy="104" r="5" ${n(INK)}/>
 <path ${o('#231a33')} d="${TV}"/><path ${l('#5a4a7d', 14)} d="M-92,-120 Q-56,-176 10,-180"/><path ${o('#e2263f', 10)} d="M52,-206 C78,-216 98,-196 90,-172 C72,-160 50,-178 52,-206Z"/>
 <path ${l(INK, 10)} d="M-84,-26 Q-58,-44 -30,-32 M30,-32 Q58,-44 84,-26"/>
 <circle cx="-122" cy="88" r="20" ${l(INK, 14)}/><circle cx="-122" cy="88" r="20" ${l('#ffc933', 6)}/><circle cx="122" cy="88" r="20" ${l(INK, 14)}/><circle cx="122" cy="88" r="20" ${l('#ffc933', 6)}/>`;
const neck = c => `<path ${o(c)} d="M-40,-60 L-40,60 L40,60 L40,-60Z"/>`;
const aoThay = (x, y, s) => `<g transform="translate(${x},${y}) scale(${s})">${neck('#c78c5f')}<path ${o('#f7ecd2')} d="M-214,700 C-206,190 -178,84 -64,44 L64,44 C178,84 206,190 214,700Z"/><path ${o('#8a3350')} d="M-140,700 L-128,92 L-70,56 L0,250 L70,56 L128,92 L140,700Z"/><path ${o('#ffc933')} d="M-22,96 L22,96 L14,132 L26,250 L0,290 L-26,250 L-14,132Z"/><path ${o('#f7ecd2')} d="M-60,34 L-90,96 L-30,126 L0,84 L30,126 L90,96 L60,34Z"/></g>`;
const aoVy = (x, y, s) => `<g transform="translate(${x},${y}) scale(${s})">${neck('#f0bd9f')}<path ${o('#fff')} d="M-206,700 C-200,190 -170,88 -60,46 L60,46 C170,88 200,190 206,700Z"/><path ${o('#e2263f')} d="M-52,44 L52,44 L0,300Z"/><path ${n('#ffdcc6')} d="M-38,40 L38,40 L0,120Z"/><path ${o('#fff')} d="M-62,40 L-124,120 L-76,150 L-92,180 L0,330 L-46,46Z M62,40 L124,120 L76,150 L92,180 L0,330 L46,46Z"/></g>`;
const shirtN = (x, y, s) => shirt(x, y, s);
// a figure: head and shoulders. k: size, a: tilt of the head
const nguoi = { khoa: (x, y, k, a = 0) => `${shirt(x, y + 108 * k, .86 * k)}${chu(x + 66 * k, y + 280 * k, .74 * k)}<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${khoa}</g>`, minh: (x, y, k, a = 0) => `${shirt(x, y + 108 * k, .86 * k)}${chu(x + 66 * k, y + 280 * k, .74 * k)}<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${minh}</g>`,
  linh: (x, y, k, a = 0) => `${shirt(x, y + 126 * k, .94 * k)}${chu(x + 66 * k, y + 290 * k, .74 * k)}<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${linh}${cuoi}</g>`, thay: (x, y, k, a = 0) => `${aoThay(x, y + 132 * k, .9 * k)}<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${thay}</g>`, vy: (x, y, k, a = 0) => `${aoVy(x, y + 128 * k, .84 * k)}<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${vy}</g>` };
// everything the drawings need, and a white edge round whatever is inside: vien(svg)
const DEFS = (r = 13) => `<defs>${clip('fl', FL)}${clip('fk', FK)}${clip('fm', FM)}${clip('ft', FT)}${clip('fv', FV)}<filter id="vien" x="-5%" y="-10%" width="110%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="${r}"/><feGaussianBlur stdDeviation="${r * .4}"/><feComponentTransfer result="m"><feFuncA type="linear" slope="14" intercept="-6"/></feComponentTransfer><feFlood flood-color="#fff"/><feComposite in2="m" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>`, vien = g => `<g filter="url(#vien)">${g}</g>`;
