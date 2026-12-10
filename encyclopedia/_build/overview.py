CSS.append('''
.ov-cover .bk-orb{position:absolute;right:-160px;top:-220px;width:820px;height:820px;border-radius:50%;background:radial-gradient(circle at 30% 70%,#9db0f7 0,#5b74f0 45%,#304ce5 100%)}
.ov-cover .bk-orb2{position:absolute;right:200px;top:330px;width:320px;height:400px;border-radius:30px;transform:rotate(-12deg);background:linear-gradient(170deg,#fff6b8,#f1e07a);box-shadow:0 30px 60px rgba(37,62,189,.25)}
.ov-cover .bk-orb3{position:absolute;right:120px;top:360px;width:300px;height:380px;border-radius:30px;transform:rotate(8deg);background:linear-gradient(170deg,#c9d3fb,#8ea2f3);opacity:.9}
.ov-cover .eb{position:absolute;left:110px;top:110px;font-size:18px;letter-spacing:.2em;color:#5269c5}
.ov-cover .logo{display:inline-block;background:#ff2442;color:#fff;font-weight:800;font-size:16px;padding:3px 12px;border-radius:999px;margin-right:14px;letter-spacing:.04em}
.ov-cover h1{position:absolute;left:106px;top:150px;margin:0;font-size:80px;line-height:1.22;font-weight:700;color:#26345b}
.ov-cover h1 span{color:#304ce5}
.ov-cover .sub{position:absolute;left:110px;top:500px;font-size:30px;color:#26345b;max-width:860px;line-height:1.5}
.ov-cover .sub b{color:#304ce5;font-weight:700}.ov-cover .sub i{font-style:normal;color:#aab6e8;margin:0 12px}
.ov-cover .kp{position:absolute;left:110px;top:600px;display:flex;gap:0;background:#fcfbf7cc;border:1px solid #dce3f2;border-radius:14px}
.ov-cover .kp div{padding:20px 30px;border-right:1px solid #dce3f2;min-width:200px}.ov-cover .kp div:last-child{border:0}
.ov-cover .kp b{display:block;font-size:44px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:400;line-height:1.15}
.ov-cover .kp span{font-size:16px;color:#52678c}
.ov-cover .meta{position:absolute;left:110px;bottom:70px;font-size:16px;color:#8397be;display:flex;gap:40px}
.ov-toc{position:absolute;left:88px;right:88px;top:176px;bottom:60px;display:grid;grid-template-columns:repeat(5,1fr);gap:18px}
.ov-toc .col{border-top:4px solid var(--c);background:#fcfbf7;border-radius:0 0 12px 12px;padding:20px 20px 10px;border:1px solid #dce3f2;border-top:4px solid var(--c)}
.ov-toc .vn{font-size:16px;color:var(--c);letter-spacing:.1em;font-weight:700}
.ov-toc .vt{font-size:26px;margin:4px 0 6px;font-family:'Songti SC','STSong','Noto Serif SC',serif;color:#26345b;line-height:1.3}
.ov-toc .vs{font-size:14px;color:#52678c;line-height:1.55;min-height:66px;border-bottom:1px solid #e3e8f4;padding-bottom:10px;margin-bottom:8px}
.ov-toc a{display:flex;justify-content:space-between;align-items:baseline;text-decoration:none;color:#26345b;padding:7px 0;font-size:17px;border-bottom:1px dashed #e3e8f4}
.ov-toc a b{font-weight:600}.ov-toc a i{font-style:normal;color:#8397be;font-size:14px;margin-left:6px}.ov-toc a span{color:#304ce5;font-size:15px;white-space:nowrap}
.ov-toc a.sm{font-size:15px;padding:5px 0 5px 10px;color:#52678c}
.ov-th .scene{position:absolute;left:88px;top:176px;width:820px;font-size:22px;line-height:1.75;color:#26345b;border-left:4px solid #304ce5;padding-left:22px}
.ov-th .para{position:absolute;left:88px;top:330px;width:820px;font-size:18px;line-height:1.8;color:#52678c}
.ov-th .para b{color:#26345b}
.ov-th .nv{position:absolute;left:88px;top:560px;width:820px;background:#304ce5;color:#fff;border-radius:14px;padding:22px 28px}
.ov-th .nv small{font-size:15px;opacity:.75;letter-spacing:.1em}.ov-th .nv b{display:block;font-size:40px;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:400;margin:4px 0}
.ov-th .nv span{font-size:17px;line-height:1.6;opacity:.92}
.ov-th .fac{position:absolute;right:88px;top:176px;width:540px;display:flex;flex-direction:column;gap:10px}
.ov-th .fac div{display:flex;align-items:center;gap:14px;background:#fcfbf7;border:1px solid #dce3f2;border-radius:10px;padding:16px 18px}
.ov-th .fac em{font-style:normal;font-size:14px;color:#fff;background:var(--c);border-radius:6px;padding:2px 8px;white-space:nowrap}
.ov-th .fac b{font-size:23px;color:#26345b;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:400;white-space:nowrap}
.ov-th .fac span{font-size:16px;color:#52678c;line-height:1.4}
.ov-th .cl{position:absolute;right:88px;width:540px;bottom:60px;text-align:center;font-size:22px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif}
.ov-th .cl i{font-style:normal;color:#aab6e8;margin:0 10px}
.ov-notes{position:absolute;left:88px;right:88px;top:176px;display:grid;grid-template-columns:1fr 1fr;gap:18px}
.ov-notes .n{background:#fcfbf7;border:1px solid #dce3f2;border-radius:12px;padding:22px 26px;min-height:190px}
.ov-notes .n h4{margin:0 0 10px;font-size:22px;color:#304ce5}.ov-notes .n p{margin:0;font-size:18px;line-height:1.75;color:#26345b}
.ov-notes .n.w{border-left:5px solid #d4574e}.ov-notes .n.w h4{color:#d4574e}
.ov-tab{position:absolute;left:88px;right:88px;top:176px;border-collapse:collapse;font-size:17px}
.ov-tab th{background:#26345b;color:#fff;text-align:left;padding:10px 12px;font-weight:600;font-size:15px}
.ov-tab td{padding:15px 12px;border-bottom:1px solid #dce3f2;vertical-align:middle;color:#26345b;background:#fcfbf7aa}
.ov-tab td.nm{font-size:21px;font-family:'Songti SC','STSong','Noto Serif SC',serif;white-space:nowrap}
.ov-tab td.nm i{display:block;font-style:normal;font-size:12px;color:var(--c);letter-spacing:.06em;font-family:inherit}
.ov-tab .num{font-size:19px;white-space:nowrap}.ov-tab .th{color:#304ce5;font-weight:700;white-space:nowrap}
.ov-tab .one{font-size:16px;color:#52678c;line-height:1.5}
.ov-tab a{color:#304ce5;text-decoration:none;white-space:nowrap}
.ov-rail{position:absolute;right:88px;top:176px;width:380px;display:flex;flex-direction:column;gap:14px}
.ov-rail .c{background:#fcfbf7;border:1px solid #dce3f2;border-left:5px solid #304ce5;border-radius:10px;padding:14px 18px}
.ov-rail .c.r{border-left-color:#d4574e}.ov-rail .c.y{border-left-color:#c9962b}
.ov-rail .c b{display:block;font-size:30px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:400;line-height:1.25}
.ov-rail .c.r b{color:#d4574e}.ov-rail .c.y b{color:#9a7410}
.ov-rail .c span{font-size:16px;color:#26345b;line-height:1.55;display:block}
.ov-left{position:absolute;left:88px;top:176px;width:1020px;bottom:130px}
.db{width:100%;border-collapse:collapse}
.db td{padding:10px 6px;font-size:18px;color:#26345b;border-bottom:1px solid #e6eaf4}
.db td.cat{width:130px;font-weight:700;white-space:nowrap}
.db td.cat i{display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--c);margin-right:8px}
.db td.l{width:210px;text-align:right;color:#52678c;font-size:16px}.db td.r{width:210px;color:#52678c;font-size:16px}
.db td.bar{width:470px;position:relative}
.db .ax{position:absolute;left:150px;top:2px;bottom:2px;width:1px;background:#9aa6c8}
.db .bn{position:absolute;height:22px;top:50%;margin-top:-11px;background:#e7a59f;border-radius:3px 0 0 3px}
.db .bp{position:absolute;left:150px;height:22px;top:50%;margin-top:-11px;background:#304ce5;border-radius:0 3px 3px 0}
.db .vn{position:absolute;font-size:15px;color:#d4574e;top:50%;margin-top:-10px;font-weight:700}
.db .vp{position:absolute;font-size:15px;color:#304ce5;top:50%;margin-top:-10px;font-weight:700}
.db thead td{font-size:13px;color:#8397be;border-bottom:1px solid #c8d6ed}
.ov-names{position:absolute;left:88px;top:176px;width:1020px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}
.ov-names .nc{background:#fcfbf7;border:1px solid #dce3f2;border-top:4px solid var(--c);border-radius:0 0 12px 12px;padding:20px 22px;min-height:270px}
.ov-names .nc h5{margin:0;font-size:16px;color:var(--c);letter-spacing:.06em}
.ov-names .nc b{display:block;font-size:46px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:400;margin:4px 0 2px}
.ov-names .nc p{margin:0 0 10px;font-size:18px;color:#26345b;line-height:1.5}
.pill{display:inline-block;border:1px solid #c8d6ed;background:#fff;border-radius:999px;padding:4px 12px;font-size:15px;color:#26345b;margin:3px 4px 0 0}
.pill i{font-style:normal;color:#304ce5;margin-left:6px;font-weight:700}.pill i.dn{color:#d4574e}
.ov-pp{position:absolute;left:88px;right:88px;top:172px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.ov-pp .p{background:#fcfbf7;border:1px solid #dce3f2;border-radius:12px;padding:16px 20px;position:relative;overflow:hidden;min-height:315px}
.ov-pp .p:before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:var(--c)}
.ov-pp .p h5{margin:4px 0 0;font-size:13px;color:var(--c);letter-spacing:.06em}
.ov-pp .p h4{margin:4px 0 6px;font-size:23px;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:700;color:#26345b}
.ov-pp .p .k{font-size:28px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif}.ov-pp .p .k small{font-size:14px;color:#52678c;font-family:sans-serif;margin-left:6px}
.ov-pp .p .q{margin:8px 0;padding:8px 12px;background:#eef1fd;border-radius:8px;font-size:15px;color:#26345b}
.ov-pp .p .q:before{content:"⌕ ";color:#304ce5}
.ov-pp .p dl{margin:0;font-size:14px;line-height:1.55}.ov-pp .p dt{color:#8397be;font-size:12.5px;margin-top:4px}.ov-pp .p dd{margin:0;color:#26345b}
.ov-pp .p.sum{background:#304ce5;border:0;color:#fff}.ov-pp .p.sum:before{display:none}
.ov-pp .p.sum h4{color:#fff;font-size:30px;font-weight:400;line-height:1.35}.ov-pp .p.sum p{font-size:16px;line-height:1.7;opacity:.92}
.ov-mx{position:absolute;left:88px;right:88px;top:166px;border-collapse:separate;border-spacing:0 7px;font-size:16.5px}
.ov-mx th{font-size:14px;color:#8397be;text-align:left;font-weight:600;padding:0 12px}
.ov-mx td{background:#fcfbf7;padding:15px 14px;color:#26345b;line-height:1.45;border-top:1px solid #e3e8f4;border-bottom:1px solid #e3e8f4}
.ov-mx td:first-child{border-left:5px solid var(--c);border-radius:8px 0 0 8px;font-weight:700;font-size:18px;white-space:nowrap;font-family:'Songti SC','STSong','Noto Serif SC',serif}
.ov-mx td:last-child{border-radius:0 8px 8px 0}
.ov-mx .up{color:#304ce5;font-weight:700}.ov-mx .dn{color:#d4574e;font-weight:700}
.ov-ice{position:absolute;left:88px;top:176px;width:1020px}
.ice-row{display:grid;grid-template-columns:170px 1fr 130px;align-items:center;gap:14px;margin-bottom:34px}
.ice-row .nm{font-size:22px;font-family:'Songti SC','STSong','Noto Serif SC',serif;color:#26345b}
.ice-row .nm i{display:block;font-style:normal;font-size:13px;color:#8397be;font-family:sans-serif}
.ice-bar{position:relative;height:58px;background:#e6ebfd;border-radius:6px}
.ice-bar .in{position:absolute;left:0;top:0;bottom:0;background:#304ce5;border-radius:6px 0 0 6px;min-width:4px}
.ice-bar .t1{position:absolute;left:12px;top:17px;font-size:17px;color:#fff;white-space:nowrap;text-shadow:0 0 4px #304ce5}
.ice-bar .t2{position:absolute;right:12px;top:17px;font-size:17px;color:#26345b}
.ice-row .pc{font-size:32px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif;text-align:right}
.op-l{position:absolute;left:110px;top:120px;width:860px}
.op-l .vn{font-size:18px;color:var(--c);letter-spacing:.12em;font-weight:700}
.op-l .en{font-size:16px;color:#8397be;letter-spacing:.2em;margin-top:6px}
.op-l h1{font-size:112px;margin:6px 0 4px;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:700;color:#26345b;line-height:1.1;white-space:nowrap}
.op-l h1 small{font-size:30px;color:#aab6e8;font-weight:400;margin-left:16px;font-family:'Avenir Next',Arial,sans-serif}
.op-l .def{font-size:19px;color:#52678c;margin:4px 0 22px}
.op-l .th{display:inline-flex;align-items:center;gap:14px;background:var(--c);color:#fff;border-radius:999px;padding:8px 24px 8px 10px;font-size:30px;font-family:'Songti SC','STSong','Noto Serif SC',serif}
.op-l .th small{font-family:sans-serif;font-size:14px;background:#ffffff33;border-radius:999px;padding:3px 10px}
.op-l .one{font-size:21px;line-height:1.7;color:#26345b;margin:18px 0 0}
.op-kp{position:absolute;left:110px;top:600px;width:860px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.op-kp div{background:#fcfbf7;border:1px solid #dce3f2;border-radius:12px;padding:14px 16px}
.op-kp b{display:block;font-size:34px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif;font-weight:400;line-height:1.2;white-space:nowrap}
.op-kp b.dn{color:#d4574e}.op-kp span{font-size:14px;color:#52678c}
.op-r{position:absolute;right:88px;top:120px;width:460px;display:flex;flex-direction:column;gap:14px}
.op-r .box{background:#fcfbf7;border:1px solid #dce3f2;border-radius:12px;padding:16px 20px}
.op-r h4{margin:0 0 8px;font-size:15px;color:#8397be;letter-spacing:.1em}
.op-r ol{margin:0;padding:0;list-style:none;counter-reset:a}
.op-r ol li{counter-increment:a;font-size:19px;color:#26345b;padding:5px 0;border-bottom:1px dashed #e3e8f4;font-family:'Songti SC','STSong','Noto Serif SC',serif}
.op-r ol li:before{content:"PART 0" counter(a);font-family:'Avenir Next',Arial,sans-serif;font-size:12px;color:var(--c);margin-right:12px;letter-spacing:.08em}
.op-r ul{margin:0;padding-left:18px;font-size:16px;line-height:1.7;color:#26345b}
.op-r .box.w{border-left:5px solid #c9962b}.op-r .box.w p{margin:0;font-size:15px;line-height:1.65;color:#52678c}
.op-r .rd{font-size:15px;color:#52678c}.op-r .rd a{color:#304ce5}
.end h2{position:absolute;left:120px;top:200px;margin:0;font-size:60px;line-height:1.5;font-weight:400;color:#26345b;font-family:'Songti SC','STSong','Noto Serif SC',serif}
.end h2 b{color:#304ce5;font-weight:400}
.end .tri{position:absolute;left:124px;top:600px;font-size:28px;color:#304ce5;font-family:'Songti SC','STSong','Noto Serif SC',serif}
.end .tri i{font-style:normal;color:#aab6e8;margin:0 14px}
.end .ft{position:absolute;left:124px;bottom:70px;font-size:15px;color:#8397be;max-width:1300px;line-height:1.7}
''')
C={c['key']:c for c in CATS}
def vc(c): return VOLC[c['vol']]
TAG='小红书成人职业兴趣百科全书 · 2026'
# 1 cover
add(sc(f'''<div class="bk-orb"></div><div class="bk-orb3"></div><div class="bk-orb2"></div>
<div class="eb"><span class="logo">小红书</span>XHS SEARCH ENCYCLOPEDIA / 2026</div>
<h1 class="bk-serif">2026 小红书<br><span>成人职业兴趣</span><br>百科全书</h1>
<div class="sub"><b>落地感</b><i>/</i>成年人不再问“值不值得学”，而是问“能不能落到生活里”</div>
<div class="kp"><div><b>7</b><span>个品类词条</span></div><div><b>2.36万</b><span>个搜索词</span></div><div><b>1,560万+</b><span>人次搜索（按词相加）</span></div><div><b>7</b><span>个品类新变量</span></div></div>
<div class="meta"><span>发布日期：2026年12月</span><span>数据：小红书站内搜索词，2026年 · 同比对比上年同期</span></div>''','ov-cover'),'封面','ov','cover')
# 2 toc
def tocrow(pid,name,extra=''): return f'<a href="#{pid}"><b>{e(name)}<i>{e(extra)}</i></b><span>P.{{{{PG:{pid}}}}}</span></a>'
cols=[]
cols.append(f'''<div class="col" style="--c:#304CE5"><div class="vn">卷首</div><div class="vt">搜索框里的成年人</div><div class="vs">七个入口、五个共同变化</div>
{tocrow('ov-theme','主题：落地感')}{tocrow('ov-notes','怎么读这本书')}{tocrow('ov-map','品类地图')}{tocrow('ov-index','七个词条速览')}{tocrow('ov-ice','证书只是一角')}{tocrow('ov-common','五个共同变化')}{tocrow('ov-people','七种成年人')}{tocrow('ov-plan','投放总表')}</div>''')
for v in VOLS[1:]:
    rows=''.join(tocrow('c-'+c['key'],c['name'],'  '+c['theme']) for c in CATS if c['vol']==v['id'])
    cols.append(f'<div class="col" style="--c:{v["color"]}"><div class="vn">{v["no"]}</div><div class="vt">{e(v["name"])}</div><div class="vs">{e(v["sub"])}</div>{tocrow(v["id"],v["no"]+"导读")}{rows}</div>')
cols.append(f'<div class="col" style="--c:#8397BE"><div class="vn">卷尾</div><div class="vt">判断收束</div><div class="vs">成年人为能落地的下一步买单</div>{tocrow("end","结语")}</div>')
add(sc(head('目录 / CONTENTS','一本书，三卷七个词条')+f'<div class="ov-toc">{"".join(cols)}</div>'+src('点击条目可直接跳转；顶部导航可按品类切换')),'目录','ov','toc')
# 3 theme
fac=''.join(f'<div style="--c:{vc(C[k])}"><em>{e(C[k]["name"])}</em><b>{e(C[k]["theme"])}</b><span>{e(t)}</span></div>' for k,t in [
 ('kz','落到一种生活'),('rk','落到一次通关'),('aq','落到一双手上'),('pz','落到一次托付'),('ai','落到一个名字'),('fd','落到一口气里'),('wl','落到一杆秤上')])
add(sc(head('卷首 / 主题','成年人搜的不是一门课，是一个能落地的下一步')+f'''
<div class="scene">周五晚上十一点，一个32岁的人在小红书里连着搜了三次：“高压电工证好考吗”“陪诊师收入怎么样”“吴恩达ai课程在哪”。TA没有在闲逛，TA在给下一段生活找一个能落地的入口。</div>
<div class="para">这是我们在七个品类、<b>2.36万个搜索词</b>里反复看到的画面。“考证”总盘 <b>-19%</b>，但电工考证 <b>+24%</b>、陪诊需求端 <b>+12%</b>、AI课 <b>+95%</b>、自由潜 <b>+51%</b>。<br>过去比的是“多一张证、多一门课、多一个爱好”，是给自己做加法。今天这套逻辑在失效：无人机执照 -50%、安全员挂证 -35%、“减肥课程”大词 -28%。今天真正被比较的，是它能不能落到一份收入、一次通关、一双手、一个信得过的名字、一具身体上。</div>
<div class="nv"><small>新变量</small><b>落地感</b><span>一项证书、课程或爱好，能否被具体地兑现到生活里，决定了它今天是否还会被搜索。七个品类的新变量，是落地感的七个切面。</span></div>
<div class="fac">{fac}</div>
<div class="cl">证书决定入场<i>·</i>名字决定信任<i>·</i>落地决定投入</div>''','ov-th'),'主题：落地感','ov','ov-theme')
# 4 notes
add(sc(head('卷首 / 阅读说明','七份数据，一套口径')+'''<div class="ov-notes">
<div class="n"><h4>人数怎么算</h4><p>搜索人数按词相加，同一人搜多个词会重复计入。各品类数据独立抽取，品类间有少量重叠（如“陪诊师考证”同时出现在考证与陪诊师数据中），封面合计只作规模参考。</p></div>
<div class="n"><h4>同比怎么算</h4><p>去年人数 = 今年人数 ÷（1+同比）反推后按词加权。今年新出现的词没有去年数据，不计同比，另报“新词占比”。软考、安全员与电工剔除了带年份的词（如“软考报名2026”），避免天然暴涨。</p></div>
<div class="n w"><h4>⚠ 单词暴涨</h4><p>一个词贡献了某个方向大部分增量时，页面上标“单词暴涨”或“单词”。减肥课程：“keep减肥课程哪个好”+520%，贡献约90%净增量，剔除后老词 -26%。AI课程：“学习ai课程”+11951%，剔除后整体 +77%。软考：“泄题”+1154% 为事件驱动。</p></div>
<div class="n"><h4>年龄与人群</h4><p>只有“考证”数据带年龄段。其余六个品类没有年龄字段，用搜索意图、需求端/从业端、科目级别、动机、地域和人群信号词（如“女生考电工证”）替代人群维度。</p></div>
<div class="n"><h4>噪声已剔除</h4><p>考证：含“考证”但不是证书的词（证件照、报考证明）约22%；安全员与电工：企业品牌、“水利水电工程”等字面误匹配、驾考“安全员”约21%；软考：“X软考研”、帆软等约1.2%。</p></div>
<div class="n"><h4>怎么读</h4><p>卷首看全景和共性；三卷各收两到三个品类词条，每个词条以一页“词条卡”开篇，后接该品类完整的洞察报告。每页标题都是一句判断，蓝色后半句是结论。</p></div>
</div>'''+src('数据来源：小红书站内搜索词数据，2026年；同比对比上年同期')),'怎么读这本书','ov','ov-notes')
# 5 part divider: 七个入口
def divider(pid,crumb,pn,title,sub,chips,ch='ov',title_nav=None,color=None):
    ch_html=''.join(chips)
    orb='' if not color else f' style="background:radial-gradient(circle at 30% 70%,#fff 0,{color} 70%)"'
    add(sc(f'<div class="bk-orb"{orb}></div><div class="bk-orb2"></div><div class="bk-bc">{e(crumb)}</div><div class="bk-pn">{e(pn)}</div><div class="bk-dt bk-serif">{e(title)}</div><div class="bk-ds">{sub}</div><div class="bk-dk">{ch_html}</div>','bk-div'),title_nav or title,ch,pid)
divider('ov-p1','卷首 / PART 01','PART 01','七个入口','七个品类摆在一张地图上：谁大、谁快、谁在退，以及“考证”之外的那九成需求',
 [f'<span class="bk-chip">{e(c["name"])}<i>{e(c["ppl"])} · {e(c["yoy"])}</i></span>' for c in CATS])
# 6 map
def X(v):
    import math
    return 60+ (math.log10(v)-math.log10(0.8))/(math.log10(700)-math.log10(0.8))*900
def Y(v): return 40+(110-v)/(150)*470
pts=[('考证',400,-19,None,2854,'v1'),('电工',376.8,12.8,None,7593,'v1'),('安全员',108.8,-5.8,None,2322,'v1'),('软考',300.7,3.0,None,4956,'v1'),
 ('陪诊师',230.8,-2.5,None,3491,'v2'),('AI课程',28.6,95,77,469,'v2'),('自由潜',114.3,51,21,1912,'v3'),('减肥课程',1.04,37,-26,20,'v3')]
svg=['<svg width="1020" height="580" viewBox="0 0 1020 580" font-family="PingFang SC,Noto Sans SC,sans-serif">']
svg.append(f'<rect x="60" y="{Y(0)}" width="900" height="{510-Y(0)}" fill="#fbe7e1" opacity=".45"/><rect x="60" y="40" width="900" height="{Y(0)-40}" fill="#e6ebfd" opacity=".45"/>')
for v in [-30,0,30,60,90]:
    svg.append(f'<line x1="60" x2="960" y1="{Y(v)}" y2="{Y(v)}" stroke="{"#7a88b0" if v==0 else "#d0d9e9"}" stroke-dasharray="{"0" if v==0 else "4 4"}"/><text x="50" y="{Y(v)+5}" font-size="14" fill="#8397be" text-anchor="end">{pct(v) if v else "0"}</text>')
for v,l in [(1,'1万'),(10,'10万'),(100,'100万'),(500,'500万')]:
    svg.append(f'<line x1="{X(v)}" x2="{X(v)}" y1="40" y2="510" stroke="#d0d9e9" stroke-dasharray="4 4"/><text x="{X(v)}" y="532" font-size="14" fill="#8397be" text-anchor="middle">{l}</text>')
svg.append('<text x="510" y="565" font-size="15" fill="#52678c" text-anchor="middle">搜索人数（对数刻度） →   气泡大小 = 搜索词数</text><text x="70" y="62" font-size="15" fill="#304ce5">↑ 同比增长</text><text x="70" y="500" font-size="15" fill="#d4574e">↓ 同比下降</text>')
for nm,p,y,alt,w,vol in pts:
    r=6+w**0.5*0.36;col=VOLC[vol];x=X(p)
    if alt is not None:
        svg.append(f'<line x1="{x}" x2="{x}" y1="{Y(y)}" y2="{Y(alt)}" stroke="{col}" stroke-dasharray="3 3" stroke-width="2"/><circle cx="{x}" cy="{Y(alt)}" r="{r}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="4 3"/>')
        lab='老词' if nm=='自由潜' else '剔除单词暴涨'
        svg.append(f'<text x="{x+r+6}" y="{Y(alt)+5}" font-size="13" fill="#52678c">{lab} {pct(alt)}</text>')
    svg.append(f'<circle cx="{x}" cy="{Y(y)}" r="{r}" fill="{col}" fill-opacity=".78" stroke="#fff" stroke-width="2"/>')
    dx= -r-8 if nm in('考证','电工','软考') else r+8; anc='end' if dx<0 else 'start'
    dy= {'电工':-8,'软考':16,'考证':6,'陪诊师':22,'安全员':6}.get(nm,5)
    svg.append(f'<text x="{x+dx}" y="{Y(y)+dy}" font-size="18" font-weight="700" fill="#26345b" text-anchor="{anc}">{nm} <tspan font-weight="400" fill="{"#d4574e" if y<0 else "#304ce5"}">{pct(y)}</tspan></text>')
svg.append('</svg>')
leg=''.join(f'<span style="margin-right:22px"><i style="display:inline-block;width:12px;height:12px;border-radius:50%;background:{v["color"]};margin-right:6px"></i>{v["no"]} {e(v["name"])}</span>' for v in VOLS[1:])
add(sc(head('卷首 / 品类地图','大盘在回落，增长长在小而具体的品类里')+f'<div class="ov-left" style="bottom:auto"><div style="font-size:14px;color:#52678c;margin-bottom:4px">{leg}<span>虚线圈 = 口径调整后的同比</span></div>{"".join(svg)}</div>'+
 '''<div class="ov-rail"><div class="c r"><b>-19% / -2.5% / -6%</b><span>考证、陪诊师、安全员：体量最大的三块证书需求在回落或持平</span></div>
<div class="c"><b>+13% / +3%</b><span>电工、软考：大盘里仍在长的两块，增长都来自“考完能干什么、什么时候拿证”这类具体问题</span></div>
<div class="c"><b>+95% / +51%</b><span>AI课程、自由潜：盘子小、长得快，新词分别占人数的41%和20%</span></div>
<div class="c y"><b>⚠ +37% → -26%</b><span>减肥课程的增长几乎全部来自一个词；剔除后老词在缩，读图时以虚线圈为准</span></div></div>'''+
 concl('一句话','体量大的证书类在稳住或回落，真正的增量落在“小而具体”的技能与兴趣上。')+src('同比口径见“怎么读这本书”；电工、安全员分开绘制；人数按词相加')),'品类地图','ov','ov-map')
# 7 index table
rows=''.join(f'''<tr style="--c:{vc(c)}"><td class="nm">{e(c["name"])}<i>{VOLN[c["vol"]]["no"]} · {e(VOLN[c["vol"]]["name"])}</i></td><td class="num">{e(c["ppl"])}</td><td class="num">{e(c["words"])}</td>
<td class="num {"dn" if c["yoyv"]<0 else "up"}">{e(c["yoy"])}</td><td class="th">{e(c["theme"])}</td><td class="one">{e(c["one"])}</td><td><a href="#c-{c["key"]}">P.{{{{PG:c-{c["key"]}}}}} →</a></td></tr>''' for c in CATS)
add(sc(head('卷首 / 词条速览','七个词条，七种落地方式')+f'<table class="ov-tab"><thead><tr><th>词条</th><th>搜索人数</th><th>搜索词</th><th>人数同比</th><th>新变量</th><th>一句话</th><th>页码</th></tr></thead><tbody>{rows}</tbody></table>'+src('安全员与电工同比：电工 +13%、安全员 -6%；陪诊师同比：需求端 +12%、从业端 -12%；AI课程剔除单词暴涨后 +77%；减肥课程剔除单词暴涨后 -26%')),'七个词条速览','ov','ov-index')
# 8 iceberg
ice=[('陪诊师',230.8,16.2,'+12%'),('自由潜',114.3,6.2,'+21%'),('软考',300.7,7.5,'+9%'),('安全员与电工',485.7,3.0,'10倍+')]
ir=''
for nm,full,cert,y in ice:
    w=max(0.6,cert/full*100)
    ir+=f'<div class="ice-row"><div class="nm">{nm}<i>考证总表内同比 {y}</i></div><div class="ice-bar"><div class="in" style="width:{w:.2f}%"></div><span class="t1" style="left:{w+1:.1f}%;color:#304ce5;text-shadow:none">带“考证”的搜索 {cert:g}万</span><span class="t2">品类全部搜索 {full:g}万</span></div><div class="pc">{cert/full*100:.1f}%</div></div>'
add(sc(head('卷首 / 证书只是一角','带“考证”的搜索，只是需求露出水面的一角')+f'<div class="ov-ice">{ir}<div style="font-size:16px;color:#52678c;line-height:1.8;margin-top:10px">左：考证总表中该证书的搜索人数；右：该品类全部相关搜索。考证总表里正在增长的证书，陪诊师 +12%、自由潜 +21%、软考 +9%、安全员/电工 10倍+、AI训练师 +134%，正是本书单独展开的品类。</div></div>'+
 '''<div class="ov-rail"><div class="c"><b>&lt; 7%</b><span>四个品类里，带“考证”二字的搜索只占全部需求的0.6%到7.0%</span></div>
<div class="c"><b>怎么找 · 多少钱 · 能干什么</b><span>水面下的九成多，是找服务、比价格、问出路、等出分、选目的地</span></div>
<div class="c y"><b>总目录 + 分卷</b><span>考证报告回答“哪些证书在涨”，分卷回答“涨起来的人到底要什么”</span></div></div>'''+
 concl('一句话','只看“考证”二字，会把一个生活需求误读成一个考试需求。')+src('考证总表数据见卷一“考证”；各品类全量见对应词条')),'证书只是一角','ov','ov-ice')
# 9 part divider: 五个共同变化
divider('ov-common','卷首 / PART 02','PART 02','五个共同变化','七个品类各有各的故事，但搜索框里有五件事在同时发生',
 [f'<span class="bk-chip">{t}</span>' for t in ['人没多，问题变具体了','信任从品类转向名字','入场券在贬值，落地账在升值','先问风险，再掏钱','学生在退，换轨的成年人留下']])
def dbars(rows,neg_max=100,pos_max=250):
    # rows: (key, lefttext, negv, righttext, posv)
    t='<table class="db"><thead><tr><td></td><td class="l">在退的说法</td><td class="bar" style="position:relative"><span style="position:absolute;left:0">同比 ←</span><span style="position:absolute;left:160px">→ 同比</span></td><td class="r">在涨的说法</td></tr></thead><tbody>'
    for k,lt,nv,rt,pv in rows:
        c=C[k];nw=min(abs(nv),neg_max)/neg_max*140;pw=min(pv,pos_max)/pos_max*230
        cap='+' if pv>pos_max else ''
        t+=f'''<tr style="--c:{vc(c)}"><td class="cat"><i></i>{e(c["name"])}</td><td class="l">{e(lt)}</td><td class="bar" style="height:64px"><div class="ax"></div>
<div class="bn" style="width:{nw:.1f}px;right:auto;left:{150-nw:.1f}px"></div><span class="vn" style="left:{max(0,150-nw-48):.1f}px">{pct(nv)}</span>
<div class="bp" style="width:{pw:.1f}px"></div><span class="vp" style="left:{156+pw:.1f}px">{pct(pv)}{" ▸" if cap else ""}</span></td><td class="r">{e(rt)}</td></tr>'''
    return t+'</tbody></table>'
# C1
add(sc(head('五个共同变化 / 01','人没多，问题变具体了')+'<div class="ov-left">'+dbars([
 ('kz','“大学考证大全”',-72,'“考证时间表2026”',817),('rk','泛词（软考/软考高级）',-1.7,'成绩与证书',37),('aq','“安全员”泛词',-9.9,'电工证好不好考',76),
 ('pz','泛词（陪诊/陪诊师）',-13,'价格收费',35),('ai','知识付费平台AI课',-21,'“在哪/入口/中文版”',325),('fd','大词“自由潜”',-29,'问原理/怎么做',201),('wl','“减肥课程”大词',-28,'怎么样/有用吗/效果',31)])+
 '<div style="font-size:13px;color:#8397be;margin-top:6px">右侧超过 +250% 的数值截断显示（▸）</div></div>'+
 '''<div class="ov-rail"><div class="c"><b>+21% vs +3%</b><span>软考搜索次数涨了21%，人数只涨3%：人没多，同一个人搜得更勤、更细</span></div>
<div class="c"><b>82%</b><span>软考精准词占比；自由潜 Top20 里一半是“为什么”</span></div>
<div class="c r"><b>七个品类都一样</b><span>没有一个品类的大词在涨。用户带着具体问题进搜索框，而不是带着一个品类名</span></div></div>'''+
 concl('对品牌','别再买品类大词，去买用户问出口的那个具体问题：时间点、价格、难度、入口、原理。')+src('数据：各品类报告；考证、软考、安全员与电工剔除噪声后计算')),'01 人没多，问题变具体了','ov')
# C2
nm=[('ai','AI课程','51%','带名字的搜索占比，其中58%是今年新词',[('吴恩达','+337%'),('影视飓风','新兴'),('上海交大','+1189%')]),
 ('wl','减肥课程','20%→67%','带名字的搜索占比，一年翻了三倍',[('Keep','+520% ⚠'),('朱少禹','+89%'),('T25','新词')]),
 ('pz','陪诊师','57%','品牌词中今年新词的占比',[('滴滴陪诊','1.1万 新兴'),('人社局报名入口','新词')]),
 ('rk','软考','12.9万','人在挑课程与老师，新词占24%',[('希赛','1.7万'),('哪个老师讲得好','新词')]),
 ('fd','自由潜','+1033%','“吴磊自由潜”同比，好奇心有了具体的脸',[('吴磊','5,099'),('黄景瑜','新词')]),
 ('aq','安全员与电工','+70%','在比价选培训机构的人',[('培训机构','6.8万'),('电工证费用','4.8万')])]
cards=''.join(f'<div class="nc" style="--c:{vc(C[k])}"><h5>{e(n)}</h5><b>{e(v)}</b><p>{e(d)}</p>'+''.join(f'<span class="pill">{e(a)}<i>{e(b)}</i></span>' for a,b in ps)+'</div>' for k,n,v,d,ps in nm)
add(sc(head('五个共同变化 / 02','用户先找一个名字，再走进一个品类')+f'<div class="ov-names">{cards}</div>'+
 '''<div class="ov-rail"><div class="c"><b>名师 · 博主 · 平台</b><span>名字的来源不一样：AI课是名师和创作者，减肥课是平台和老师，陪诊是平台品牌，自由潜是明星</span></div>
<div class="c r"><b>-21%</b><span>没有名字的货架在退：知识付费平台AI课 -21%，“减肥课程推荐”-49%</span></div>
<div class="c"><b>新名字=新词</b><span>带名字的搜索大多是今年第一次出现，名字的更替速度比品类快得多</span></div></div>'''+
 concl('对品牌','让一个具体的人或品牌被搜到：名字是新的入口，也是新的担保。')+src('⚠ Keep“哪个好”为单词暴涨；软考“新词”为今年首次出现的老师/机构搜索')),'02 用户先找一个名字','ov')
# C3
add(sc(head('五个共同变化 / 03','入场券在贬值，落地账在升值')+'<div class="ov-left">'+dbars([
 ('aq','安全员“挂证”',-35,'电工理论/口诀',59),('rk','价值与政策（E类人才/职称）',-25,'成绩与证书',37),('pz','“怎么入行”',-83,'陪诊师收入',111),
 ('kz','无人机执照',-50,'人工智能训练师',134),('kz','健身教练',-40,'瑜伽教练',116),('wl','“减肥课程推荐”',-49,'有没有用/效果',31),('ai','学历考试机构AI课',-33,'名校与官方公开课',218)])+'</div>'+
 '''<div class="ov-rail"><div class="c r"><b>挂证 · 补贴 · 入行</b><span>一张证“值多少政策、能挂多少钱、怎么进这行”的问题，在各品类同时降温</span></div>
<div class="c"><b>会做 · 能赚 · 有用</b><span>涨起来的是“理论口诀怎么背、一个月能赚多少、这门课有没有用”</span></div>
<div class="c y"><b>2026新规</b><span>持高压电工证可直接从事低压作业，“一证多用”让高压证 +89%</span></div></div>'''+
 concl('对品牌','卖证书和课程时，讲清楚“拿到之后的那一天”：能接什么活、赚多少、多久见效。')+src('数据：各品类报告；考证数据为考证总表内对应证书')),'03 入场券在贬值','ov')
# C4
risk=[('fd','LMC/BO 缺氧与黑视','2.1万','+306%','安全顾虑占比 2.3% → 4.1%'),('aq','“24岁安全员被判42年”','2.9万','+90%','证是要担责的，所有人重算了一遍'),
 ('rk','泄题与回应','3.3万','+1154%','事件驱动；分批机考公平性 +44%'),('ai','“ai课程诈骗案例”','0.31万','+548%','口碑求证5.4万人，是最大的具体意图'),
 ('wl','怎么样/有用吗/效果','675','+31%','5个验课词里4个落在个人老师'),('pz','“陪诊师证书哪个含金量高”','4,516','新词','从业端开始比证书真假')]
rr=''.join(f'<tr style="--c:{vc(C[k])}"><td class="nm">{e(C[k]["name"])}</td><td style="font-size:17px">{e(a)}</td><td class="num">{e(b)}</td><td class="num up">{e(y)}</td><td class="one">{e(d)}</td></tr>' for k,a,b,y,d in risk)
add(sc(head('五个共同变化 / 04','先问风险，再掏钱')+f'<table class="ov-tab" style="right:500px;font-size:19px"><thead><tr><th>品类</th><th>在涨的风险/验证类搜索</th><th>人数</th><th>同比</th><th>说明</th></tr></thead><tbody>{rr}</tbody></table>'+
 '''<div class="ov-rail"><div class="c"><b>风险前置</b><span>“会不会出事、会不会被骗、会不会担责”被搜得越来越早，常在报名、下单之前</span></div>
<div class="c r"><b>-58%</b><span>软考“包过渠道与骗局”反而在跌：用户不再找捷径，而是找确定答案</span></div>
<div class="c y"><b>⚠ 事件驱动</b><span>泄题、判决类搜索随事件起落，适合做科普承接，不宜当长期趋势</span></div></div>'''+
 concl('对品牌','把安全科普、真实案例和效果证据前置，它们是成交前的最后一步。')+src('⚠ 软考“泄题”、安全员判决事件为事件驱动；减肥课程样本仅20词')),'04 先问风险，再掏钱','ov')
# C5
grp=[('kz','考证 · 年龄','19-22岁 -33%','26-30岁仅 -11%；36-40岁搜AI训练师 +168%'),('pz','陪诊师 · 年龄','46%','陪诊师搜索者为31岁以上（考证总表）；需求端是为父母找陪诊的子女'),
 ('aq','安全员与电工 · 人群','5.1万','“女生考电工证”等 +26%；海外电工 18.5万人 +23%'),('ai','AI课程 · 人群','+218%','自学进阶者（名师名校线）；学龄家长 +78%，海外华人新兴'),
 ('rk','软考 · 级别','42%→47%','中级考生占指明级别搜索的比例；中项 +103%'),('fd','自由潜 · 动机','32%→42%','好奇围观占比；考证进阶 26%→21%')]
g=''.join(f'<div class="nc" style="--c:{vc(C[k])}"><h5>{e(t)}</h5><b>{e(v)}</b><p>{e(d)}</p></div>' for k,t,v,d in grp)
add(sc(head('五个共同变化 / 05','学生在退场，换轨的成年人留了下来')+f'<div class="ov-names">{g}</div>'+
 '''<div class="ov-rail"><div class="c r"><b>-33% / -34%</b><span>19-22岁、16-18岁搜索考证的人退得最快，“大学考证大全”-72%</span></div>
<div class="c"><b>26岁以上</b><span>体量稳、增长证书集中在这里：AI训练师、瑜伽教练、陪诊师、康复治疗</span></div>
<div class="c y"><b>人群在变宽</b><span>女生、失业的中年人、回村的大学生、海外华人，都在搜一张能落地的证</span></div></div>'''+
 concl('对品牌','把预算从“学生攒证”挪到“成年人换轨”：他们更少比较，更快决定。')+src('只有考证数据含年龄段；其他品类以人群信号词、级别、动机替代')),'05 换轨的成年人','ov')
# people
pp=[('kz','考证','换一种生活的职场人','2.1万','AI训练师 · +134%','人工智能训练师怎么考','考完能不能换一份工作','证书背后的岗位与收入'),
 ('rk','软考','等出分的考生','41.0万','考后需求 · +37%','软考什么时候出成绩了','出分时间、证书怎么领','出分倒计时、领证全流程'),
 ('aq','安全员与电工','往高压走的电工','25.6万','高压电工证 · +89%','高压电工证好考吗','考了高压还要考低压吗','一门手艺的完整账单'),
 ('pz','陪诊师','替父母找陪诊的子女','107.2万','需求端 · +12%','北京陪诊师价格表','多少钱、找谁、去哪家医院','价格透明、医院场景'),
 ('ai','AI课程','认名字的自学者','5.7万','名校与官方课 · +218%','吴恩达ai课程在哪','从哪开始、有没有免费入口','名师路线、学习入口'),
 ('fd','自由潜','被一口气击中的围观者','48.3万','好奇围观 · +101%','自由潜为什么可以憋那么久','会不会有危险','原理可视化、安全科普'),
 ('wl','减肥课程','下单前验课的减重者','675','验课词 · +31%','王宁健身减肥课有用吗','钱花出去有没有用','真实打卡、体重曲线')]
cards=''.join(f'<div class="p" style="--c:{vc(C[k])}"><h5>{e(n)}</h5><h4>{e(t)}</h4><div class="k">{e(v)}<small>{e(m)}</small></div><div class="q">{e(q)}</div><dl><dt>TA们担心的</dt><dd>{e(w)}</dd><dt>种草点</dt><dd>{e(s)}</dd></dl></div>' for k,n,t,v,m,q,w,s in pp)
cards+='<div class="p sum"><h4>七种成年人，<br>一种共同的心态</h4><p>他们已经决定要做了，在搜索框里确认的是：能不能落地、跟谁、多少钱、多久见效。</p></div>'
add(sc(head('卷首 / 人群','七种成年人，七笔落地账',)+f'<div class="ov-pp">{cards}</div>'),'七种成年人','ov','ov-people')
# plan matrix
mx=[('kz','26岁以上人群；陪诊师 +12%、AI训练师 +134%、养老护理员（新兴）','无人机执照 -50%、健身教练 -40%、调酒师 -44%','考完能做什么：岗位、收入、生活方式'),
 ('rk','考完等分的人 +37%、中项考生 +103%、在挑老师的人','价值与政策 -25%、包过渠道 -58%','出分倒计时、领证全流程、中项一次过'),
 ('aq','高压电工证 +89%、比价选培训 +70%、出海电工 +23%','安全员挂证 -35%、B证 -31%','一门手艺的完整账单：难度、费用、能接的活'),
 ('pz','广深与中部省会、价格收费 +35%、涉外陪诊 +73%','怎么入行 -83%、报名入口 -51%','把价格、医院、场景讲清楚'),
 ('ai','名师名校 +218%、创作者AI课、一线城市线下','知识付费平台 -21%、幼儿园AI课 -69%','谁来教、在哪学、值不值'),
 ('fd','原理好奇者 48.3万、菲律宾潜旅 +191%、一线城市找教练 +107%','仙本那 -27%、冲绳 -40%','先回答“为什么”，再接住行程与考证'),
 ('wl','平台课比较者、下单前验课的人、认准老师的人','“减肥课程”大词 -28%、课程表 -66%','平台横评、真实28天打卡')]
mr=''.join(f'<tr style="--c:{vc(C[k])}"><td>{e(C[k]["name"])}</td><td class="up">{e(a)}</td><td class="dn">{e(b)}</td><td>{e(d)}</td><td><a href="#c-{k}" style="color:#304ce5;text-decoration:none">P.{{{{PG:c-{k}}}}}</a></td></tr>' for k,a,b,d in mx)
add(sc(head('卷首 / 投放总表','七张投放清单，一条共同原则：给确定答案')+f'<table class="ov-mx"><thead><tr><th>品类</th><th>加投</th><th>收缩</th><th>内容抓手</th><th></th></tr></thead><tbody>{mr}</tbody></table>'+
 concl('共同原则','预算跟着“具体问题”走：哪里有人在问时间、价格、难度、效果和名字，哪里就是下一笔投放。')),'投放总表','ov','ov-plan')
# ----- volumes & categories -----
for v in VOLS[1:]:
    cs=[c for c in CATS if c['vol']==v['id']]
    divider(v['id'],f'{v["no"]} / VOLUME','VOLUME '+{'v1':'I','v2':'II','v3':'III'}[v['id']],v['no']+'  '+v['name'],e(v['sub']),
      [f'<span class="bk-chip">{e(c["name"])}<i>{e(c["theme"])}</i></span>' for c in cs],ch=cs[0]['key'],title_nav=v['no']+' '+v['name'],color=v['color'])
    for c in cs:
        kp=''.join(f'<div><b class="{x[2] if len(x)>2 else ""}">{e(x[0])}</b><span>{e(x[1])}</span></div>' for x in c['kpis'])
        parts=''.join(f'<li>{e(p)}</li>' for p in c['parts'])
        looks=''.join(f'<li>{e(l)}</li>' for l in c['looks'])
        add(sc(f'''<div class="bk-tag" style="position:absolute;right:88px;top:40px">{TAG}</div>
<div class="op-l" style="--c:{v['color']}"><div class="vn">{v['no']} · {e(v['name'])} ／ 词条 {c['no']}</div><div class="en">{e(c['en'])}</div>
<h1>{e(c['name'])}<small>{c['no']}</small></h1><div class="def">{e(c['define'])}</div>
<div class="th"><small>新变量</small>{e(c['theme'])}</div><p class="one">{e(c['one'])}</p></div>
<div class="op-kp">{kp}</div>
<div class="op-r" style="--c:{v['color']};top:110px"><div class="box"><h4>本词条结构</h4><ol>{parts}</ol></div><div class="box"><h4>三个看点</h4><ul>{looks}</ul></div><div class="box w"><h4>口径提示</h4><p>{e(c['note'])}</p></div></div>
<div class="bk-src"><span>词条数据：{e(c['ppl'])} 人次 · {e(c['words'])} 个搜索词 · 小红书站内搜索，2026年</span><span>后接该品类完整洞察报告</span></div>'''),f'词条{c["no"]} · {c["name"]}',c['key'],'c-'+c['key'])
        for h,t in REPORT[c['key']]:
            add(h,f'{c["name"]} · {t}',c['key'])
# end
add(sc('''<h2>成年人没有停止学习，<br>只是不再为“多一个”买单。<br><b>他们为能落地的下一步买单。</b></h2>
<div class="tri">证书决定入场<i>·</i>名字决定信任<i>·</i>落地决定投入</div>
<div class="ft">数据：小红书站内搜索词，2026年。考证 2,854 个词、软考 4,956 个、安全员与电工 9,915 个、陪诊师 3,491 个、AI课程 469 个、自由潜 1,912 个、减肥课程 20 个。人数按词相加，同比按反推去年人数加权，新词不计同比；单词暴涨与事件驱动已在页面中标注。</div>''','end'),'结语','end','end')
