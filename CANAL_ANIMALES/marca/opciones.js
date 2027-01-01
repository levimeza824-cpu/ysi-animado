// 6 logos amables de Zoom Salvaje. node marca/opciones.js (0 creditos)
const {chromium}=require('playwright'),fs=require('fs'),D=__dirname+'/opciones/';
const mir=s=>`<g>${s}</g><g transform="translate(1000 0) scale(-1 1)">${s}</g>`;
const bg=(a,b,x='')=>`<defs><radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></radialGradient></defs><rect width="1000" height="1000" fill="url(#bg)"/>${x}`;
const rays=(c,o)=>Array.from({length:12},(_,i)=>`<path d="M500 500L420 -400L580 -400Z" fill="${c}" opacity="${o}" transform="rotate(${i*30} 500 500)"/>`).join('');
const leaf=(x,y,r,s,c,d)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="M0 0C-95 -90 -85 -250 0 -350C85 -250 95 -90 0 0Z" fill="${c}"/><path d="M0 0V-310M0 -80L-45 -130M0 -80L45 -130M0 -160L-45 -210M0 -160L45 -210" stroke="${d}" stroke-width="9" fill="none" stroke-linecap="round"/></g>`;
const eye=(x,y,r,ir,p=.72)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#fff"/><circle cx="${x}" cy="${y}" r="${r*.9}" fill="${ir}"/><circle cx="${x}" cy="${y}" r="${r*p}" fill="#15121c"/><circle cx="${x-r*.28}" cy="${y-r*.32}" r="${r*.27}" fill="#fff"/><circle cx="${x+r*.28}" cy="${y+r*.3}" r="${r*.12}" fill="#fff" opacity=".85"/>`;
const L={};
// 1 ranita
L[1]=bg('#ffe45c','#ff9d1c',rays('#fff',.16))+leaf(120,960,-28,1.15,'#1d9b57','#127243')+leaf(880,960,28,1.15,'#1d9b57','#127243')+`
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fe03c"/><stop offset="1" stop-color="#35ab3a"/></linearGradient></defs>
<path d="M150 1000C150 800 320 720 500 720S850 800 850 1000Z" fill="#2f9c38"/><path d="M330 1000C330 850 410 790 500 790S670 850 670 1000Z" fill="#fff6c9"/>
${mir(`<circle cx="298" cy="352" r="150" fill="url(#g)"/>`)}<path d="M120 560C120 390 290 330 500 330S880 390 880 560C880 735 700 815 500 815S120 735 120 560Z" fill="url(#g)"/>
<path d="M135 620C240 700 380 722 500 722S760 700 865 620C835 755 680 815 500 815S165 755 135 620Z" fill="#fff6c9"/>
<path d="M165 600C290 725 710 725 835 600" stroke="#1b5e2a" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M420 690C425 790 575 790 580 690Z" fill="#ff6b81"/>
${mir(`${eye(298,352,112,'#ff4b2b',.62)}<ellipse cx="455" cy="505" rx="11" ry="15" fill="#1b5e2a"/><ellipse cx="215" cy="560" rx="50" ry="32" fill="#ff8f6b" opacity=".6"/>
<g stroke="#ff8a1f" stroke-width="42" stroke-linecap="round"><path d="M250 1000V925M250 960L180 905M250 960L320 905"/></g><g fill="#ffa63d"><circle cx="250" cy="915" r="34"/><circle cx="176" cy="900" r="34"/><circle cx="324" cy="900" r="34"/></g>`)}`;
// 2 camaleon
L[2]=bg('#7be8ff','#1690e0',rays('#fff',.1))+leaf(70,620,40,1.0,'#14a06a','#0c7a50')+`
<defs><linearGradient id="c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8f24a"/><stop offset=".5" stop-color="#4fcf57"/><stop offset="1" stop-color="#12a58c"/></linearGradient></defs>
<path d="M-20 905C300 850 700 930 1020 870" stroke="#8a5430" stroke-width="74" fill="none"/><path d="M-20 888C300 833 700 913 1020 853" stroke="#a96b40" stroke-width="22" fill="none"/>
<path d="M210 690C60 700 60 500 180 500C270 500 285 610 205 620C160 622 155 570 190 568" stroke="url(#c)" stroke-width="58" fill="none" stroke-linecap="round"/>
<g stroke="#2fae62" stroke-width="58" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M330 740L275 800L315 880"/><path d="M560 750L610 810L575 895"/></g>
<path d="M170 700C190 500 330 400 480 400C455 300 500 190 590 175C640 260 760 300 850 420C890 475 870 540 810 560C760 640 690 660 640 680C600 790 420 810 300 780C220 765 165 740 170 700Z" fill="url(#c)"/>
<g stroke="#ffd93b" stroke-width="34" stroke-linecap="round" opacity=".9"><path d="M300 530L280 690"/><path d="M385 490L375 710"/><path d="M470 490L470 700"/></g>
<path d="M850 520C760 575 690 575 625 545" stroke="#0d6e55" stroke-width="15" fill="none" stroke-linecap="round"/><ellipse cx="640" cy="590" rx="42" ry="24" fill="#ff8f7a" opacity=".6"/>
<circle cx="655" cy="420" r="118" fill="#a6e94a"/><circle cx="655" cy="420" r="96" fill="#ffb52e"/>${eye(668,420,70,'#ff7a1a',.7)}<circle cx="838" cy="448" r="9" fill="#0d6e55"/>
<path d="M845 530C960 575 965 690 870 690C810 690 800 625 850 620" stroke="#ff5b7f" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="852" cy="620" r="27" fill="#ff7d9a"/>`;
// 3 oso hormiguero
L[3]=bg('#ffd1e0','#ff6f9c',rays('#fff',.14))+`
<path d="M640 1000C760 940 900 800 1000 730V1000Z" fill="#a5582f"/><ellipse cx="1000" cy="1010" rx="330" ry="130" fill="#8c4826"/>
<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9a2b4"/><stop offset="1" stop-color="#777085"/></linearGradient></defs>
<path d="M-20 1000V470C60 300 230 235 380 285C430 480 470 750 520 1000Z" fill="url(#a)"/><path d="M-20 700C110 560 260 560 345 620C400 660 440 850 470 1000H250C240 850 120 760 -20 860Z" fill="#fff"/><path d="M-20 745C110 620 240 610 310 665C370 720 400 870 420 1000H290C270 830 130 730 -20 810Z" fill="#2c2636"/>
<circle cx="225" cy="262" r="78" fill="#8a8297"/><circle cx="232" cy="268" r="44" fill="#ffb3c4"/>
<path d="M150 440C170 290 330 215 480 290C620 360 760 500 850 610C890 660 850 715 795 695C660 645 560 640 440 640C270 640 135 580 150 440Z" fill="url(#a)"/>
<path d="M795 695C850 715 890 660 850 610C835 592 818 574 800 556C765 590 752 640 758 682Z" fill="#3a3346"/><ellipse cx="846" cy="636" rx="13" ry="18" fill="#15121c" transform="rotate(-40 846 636)"/>
<path d="M500 630C590 625 680 640 750 668" stroke="#4d465a" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M500 630C480 626 468 612 465 596" stroke="#4d465a" stroke-width="13" fill="none" stroke-linecap="round"/>
${eye(420,425,66,'#7a4a24',.8)}<path d="M352 345C385 318 440 318 470 340" stroke="#5d566b" stroke-width="16" fill="none" stroke-linecap="round"/><ellipse cx="365" cy="545" rx="46" ry="27" fill="#ff8fa8" opacity=".65"/>
<path d="M822 690C850 790 800 850 725 830C665 812 680 745 730 752" stroke="#ff4f7b" stroke-width="27" fill="none" stroke-linecap="round"/>
${[[600,850,12],[715,905,-14]].map(([x,y,r])=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(1.25)"><g stroke="#3b1410" stroke-width="5" stroke-linecap="round"><path d="M-10 0L-22 24M0 0L0 26M10 0L22 24M30 -8L42 -28M36 -6L54 -20"/></g><ellipse cx="-24" rx="20" ry="15" fill="#b3261e"/><circle r="11" fill="#b3261e"/><circle cx="25" r="15" fill="#d6372d"/><circle cx="30" cy="-3" r="4.5" fill="#fff"/></g>`).join('')}`;
// 4 tigrecito
L[4]=bg('#4fe0b0','#078a72',leaf(90,330,-35,1,'#0fb07c','#08785a')+leaf(910,330,35,1,'#0fb07c','#08785a')+leaf(150,1050,-60,1.2,'#0b9a6e','#08785a')+leaf(850,1050,60,1.2,'#0b9a6e','#08785a'))+`
<defs><linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb02e"/><stop offset="1" stop-color="#ff7a14"/></linearGradient></defs>
${mir(`<circle cx="262" cy="275" r="122" fill="#ff8d1c"/><circle cx="268" cy="285" r="72" fill="#ffd9c0"/>`)}
<path d="M500 195C720 195 875 340 885 545C893 755 710 880 500 880S107 755 115 545C125 340 280 195 500 195Z" fill="url(#t)"/>
${mir(`<path d="M175 690C150 620 230 585 300 600C400 620 440 640 500 640V880C330 880 205 800 175 690Z" fill="#fff8ec"/><ellipse cx="335" cy="415" rx="92" ry="58" fill="#fff8ec"/><g fill="#2a1a18"><path d="M118 500C190 490 235 500 262 525C215 540 165 545 114 540Z"/><path d="M122 610C180 585 215 588 245 606C210 630 170 645 130 650Z"/><path d="M395 207C400 260 425 300 455 318C458 275 448 235 436 198Z"/><path d="M270 260C310 285 345 300 385 303C365 268 335 240 312 234Z"/></g>${eye(335,510,84,'#2fb36a',.74)}<ellipse cx="230" cy="690" rx="50" ry="30" fill="#ff9c8a" opacity=".7"/><path d="M500 715C485 775 400 780 375 730" stroke="#2a1a18" stroke-width="15" fill="none" stroke-linecap="round"/><g fill="#2a1a18"><circle cx="330" cy="690" r="7"/><circle cx="300" cy="715" r="7"/><circle cx="345" cy="725" r="7"/></g>`)}
<path d="M500 195C515 250 515 290 500 335C485 290 485 250 500 195Z" fill="#2a1a18"/><path d="M455 772C460 845 540 845 545 772C525 765 510 752 500 735C490 752 475 765 455 772Z" fill="#ff5f78"/>
<path d="M430 640C430 610 570 610 570 640C570 680 525 715 500 715S430 680 430 640Z" fill="#ff6f86"/><ellipse cx="478" cy="636" rx="22" ry="9" fill="#fff" opacity=".6"/>`;
// 5 lupa con huella
L[5]=bg('#ffd84a','#ffab0f',rays('#fff',.14))+`<path d="M690 690L865 865" stroke="#1d2b4a" stroke-width="120" stroke-linecap="round"/><path d="M745 745L865 865" stroke="#ff4f3e" stroke-width="84" stroke-linecap="round"/>
<circle cx="450" cy="450" r="330" fill="#1d2b4a"/><defs><radialGradient id="v" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#8cf0a6"/><stop offset="1" stop-color="#14a45c"/></radialGradient><clipPath id="k"><circle cx="450" cy="450" r="268"/></clipPath></defs><circle cx="450" cy="450" r="268" fill="url(#v)"/>
<g clip-path="url(#k)">${leaf(215,720,-10,1,'#0e8f4d','#0a703c')+leaf(690,720,12,1,'#0e8f4d','#0a703c')}</g>
<g fill="#fff"><path d="M450 450C520 450 585 525 578 590C570 650 500 628 450 628S330 650 322 590C315 525 380 450 450 450Z"/><ellipse cx="298" cy="430" rx="44" ry="60" transform="rotate(-28 298 430)"/><ellipse cx="392" cy="340" rx="47" ry="66" transform="rotate(-8 392 340)"/><ellipse cx="508" cy="340" rx="47" ry="66" transform="rotate(8 508 340)"/><ellipse cx="602" cy="430" rx="44" ry="60" transform="rotate(28 602 430)"/></g>
<path d="M225 380C245 300 300 245 370 222" stroke="#fff" stroke-width="26" fill="none" stroke-linecap="round" opacity=".75"/>`;
// 6 tucan
L[6]=bg('#ff8fb8','#8a3ffc',rays('#fff',.1))+leaf(60,900,-15,1.3,'#14b07a','#0b7f58')+leaf(230,1040,-35,1.1,'#0f9a69','#0b7f58')+leaf(960,1010,20,1.1,'#14b07a','#0b7f58')+`
<defs><linearGradient id="p" x1="0" y1="0" x2="1" y2=".5"><stop offset="0" stop-color="#ffd52e"/><stop offset=".6" stop-color="#ff8a1c"/><stop offset="1" stop-color="#ff4b2b"/></linearGradient></defs>
<path d="M130 1000C90 760 130 520 200 400C270 275 420 235 520 310C610 380 600 520 575 600C560 720 620 860 640 1000Z" fill="#221b35"/>
<path d="M330 470C420 420 540 450 560 560C575 680 560 800 480 800C380 800 300 720 290 620C285 550 300 495 330 470Z" fill="#fff7e0"/><path d="M345 790C400 835 480 845 545 800C560 850 545 890 470 890C400 890 350 850 345 790Z" fill="#ff4b3e"/>
<path d="M500 335C660 240 850 300 915 440C945 520 935 610 890 660C800 575 620 545 530 575C480 510 470 410 500 335Z" fill="url(#p)"/><path d="M530 575C620 540 790 545 890 660C770 690 600 690 530 640Z" fill="#f26a14"/>
<path d="M915 440C945 520 935 610 890 660C870 632 840 608 806 592C862 550 890 490 880 385C895 400 907 420 915 440Z" fill="#221b35"/><path d="M560 352C640 315 740 325 800 365" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round" opacity=".55"/><path d="M530 575C620 540 790 545 890 660" stroke="#8c3208" stroke-width="11" fill="none"/>
<circle cx="415" cy="420" r="98" fill="#25c3f0"/>${eye(415,420,74,'#3a2450',.8)}<ellipse cx="400" cy="570" rx="46" ry="27" fill="#ff9fb0" opacity=".75"/>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1080}});
const svg=(k,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="${s}" height="${s}" style="display:block">${L[k]}</svg>`;
for(const k in L){await p.setContent(`<body style="margin:0">${svg(k,1080)}`);await p.screenshot({path:D+`logo_${k}.png`});}
const N={1:'Ranita',2:'Camaleón',3:'Oso hormiguero',4:'Tigrecito',5:'Lupa y huella',6:'Tucán'},u=k=>'data:image/png;base64,'+fs.readFileSync(D+`logo_${k}.png`).toString('base64');
await p.setViewportSize({width:1500,height:1240});await p.setContent(`<style>body{margin:0;background:#fff;font-family:Montserrat,Arial,sans-serif;display:grid;grid-template-columns:repeat(3,1fr);padding:30px;gap:10px}div{text-align:center;font-size:36px;font-weight:800;color:#1c1e21}img{border-radius:50%}.a{width:420px}.b{width:72px;vertical-align:middle;margin-left:16px}</style>`+Object.keys(L).map(k=>`<div><img class=a src="${u(k)}"><p style="margin:14px 0 20px">${k}. ${N[k]}<img class=b src="${u(k)}"></p></div>`).join(''));await p.screenshot({path:D+'todos.png'});await b.close()})();
