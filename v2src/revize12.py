import re
# Revize 12 (03.12.2026): Kurumsal (hakkimizda.html) MediCare Pharma dilinde — docs/revize-12-kurumsal.md
# Açık hero, binen 4 ikonlu kart, Biz kimiz, Vizyon/Misyon/Kalite kartları, değerler, adımlar, tek koyu sertifika bandı,
# logo ızgarası, SSS akordeonu, iş birliği CTA'sı. Medya bölümü bu sayfadan kalktı (menüde Medya Merkezi var).
# Yeni metinler yalnız TR (k12_*); diğer dillerde IF.tr TR'ye düşer. WordPress teması onaydan sonra.
# transform.py'nin sonunda revize11'den sonra uygulanır. Eşleşmezse derleme durur.


def _r12(old, new, h, count=1):
    n = h.count(old)
    if n != count:
        raise SystemExit('REVİZE 12 EŞLEŞMEDİ (%d): %s' % (n, old[:100]))
    return h.replace(old, new)


_IC_F = [  # binen kart ikonları
    'M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3',
    'M12 3l7 3v6c0 4-3 7-7 9-4-2-7-5-7-9V6zM9 12l2 2 4-4',
    'M3 8l9-4 9 4-9 4zM7 10v5c3 2 7 2 10 0v-5',
    'M3 7h11v9H3zM14 10h4l3 3v3h-7M7 19a2 2 0 1 0 0-.1M17 19a2 2 0 1 0 0-.1',
]
_IC_V = [  # değer ikonları (Dikkatli, Şeffaf, Etik, Doğaya Saygılı)
    'M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-5-5',
    'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',
    'M12 3v18M5 7h14M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z',
    'M5 19c0-8 6-14 15-14 0 9-6 15-14 15M5 19l7-7',
]
_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>'
_ARW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg>'


def _view():
    feat = ''.join('<div class="k12-f"><span class="k12-fi k12-fi%d">%s</span><b data-t="k12_f%d"></b><span data-t="k12_f%dp"></span></div>'
                   % (i, _SVG % _IC_F[i - 1], i, i) for i in range(1, 5))
    vals = ''.join('<article class="k12-v"><span class="k12-vi">%s</span><h3 data-t="hk_v%d"></h3><p data-t="hk_v%dp"></p></article>'
                   % (_SVG % _IC_V[i - 1], i, i) for i in range(1, 5))
    steps = ''.join('<li><i>0%d</i><h3 data-t="hk_s%d"></h3><p data-t="hk_s%dp"></p></li>' % (i, i, i) for i in range(1, 5))
    certs = ''.join('<div class="k12-ce"><span class="k12-cr">[%s]</span><span><b data-t="k12_c%d"></b><small data-t="cert_c"></small></span></div>'
                    % (k, i) for i, k in enumerate(['GMP', 'ISO', 'CE', 'ÜTS'], 1))
    faq = ''.join('<details class="k12-q" name="k12sss"%s><summary><b data-t="k12_q%d"></b><span class="k12-qi" aria-hidden="true"></span></summary><p data-t="k12_a%d"></p></details>'
                  % (' open' if i == 1 else '', i, i) for i in range(1, 5))
    return (
        '<div class="view" id="vHakkimizda" hidden>\n'
        # 1) hero (koyu perde ve video yok)
        '    <section class="k12-hero" aria-labelledby="hkH"><div class="k12-w k12-hero-in">'
        '<div class="k12-hero-t pg-in"><p class="k12-ey" data-t="k12_ey"></p><h1 id="hkH" class="k12-h1" data-t="k12_h"></h1><p class="k12-lede" data-t="hk_lede"></p>'
        '<div class="k12-btns"><a class="k12-b k12-b1" href="#biz"><span data-t="k12_b1"></span> →</a><a class="k12-b k12-b2" href="#kalite" data-t="nv_kal"></a></div></div>'
        '<figure class="k12-hero-f"><img src="{{BASE}}media/genis/hero-uretim.webp" alt="" decoding="async">'
        '<span class="k12-rz"><b>15</b><span data-t="k12_yil"></span></span><span class="k12-tag" data-t="k12_tag"></span></figure>'
        '</div></section>\n'
        # 2) hero'ya binen kart
        '    <div class="k12-feat-w"><div class="k12-w k12-feat">' + feat + '</div></div>\n'
        # 3) Biz kimiz
        '    <section class="k12-sec k12-biz" id="biz" aria-labelledby="hkPosH"><div class="k12-w k12-biz-in">'
        '<div class="k12-biz-f"><img class="k12-im1" src="{{BASE}}media/gorsel/regenyal-equipe.jpg" alt="Regenyal Laboratories, İtalya" loading="lazy" decoding="async">'
        '<img class="k12-im2" src="{{BASE}}media/gorsel/regenyal-laboratuvar.jpg" alt="" loading="lazy" decoding="async"><span class="k12-ort" data-t="k12_ort"></span></div>'
        '<div class="k12-biz-t"><p class="k12-ey" data-t="k12_e_biz"></p><h2 id="hkPosH" class="k12-h2" data-t="k12_biz_h"></h2><p class="k12-p" data-t="hk_pos_p"></p><p class="k12-p2" data-t="k12_biz_p2"></p>'
        '<div class="k12-nums"><span><b class="k12-n" data-auto="urun">39</b><small data-t="k12_s1"></small></span><span><b class="k12-n">20+</b><small data-t="k12_s2"></small></span><span><b class="k12-n">35+</b><small data-t="k12_s3"></small></span></div>'
        '<a class="k12-b k12-b3" href="#is-ortaklari"><span data-t="nav_ort"></span> →</a></div></div></section>\n'
        # 4) Vizyon / Misyon / Kalite
        '    <section class="k12-sec k12-vmk" id="vizyon" aria-labelledby="hkVizH"><h2 class="vh-hid" id="hkVizH" data-t="nv_viz"></h2><div class="k12-w k12-vmk-g">'
        '<article class="k12-k k12-k1"><span class="k12-kl" data-t="k12_l1"></span><h3 data-t="hk_vz"></h3><p data-t="hk_vzp"></p></article>'
        '<article class="k12-k k12-k2"><span class="k12-kl" data-t="k12_l2"></span><h3 data-t="hk_ms"></h3><p data-t="hk_msp"></p></article>'
        '<article class="k12-k k12-k3"><span class="k12-kl" data-t="k12_l3"></span><h3 data-t="nv_kal"></h3><p data-t="k12_kalp"></p></article>'
        '</div></section>\n'
        # 5) Değerlerimiz
        '    <section class="k12-sec k12-val" id="degerler" aria-labelledby="hkValH"><div class="k12-w"><div class="k12-hd k12-c"><p class="k12-ey" data-t="k12_e_deg"></p><h2 id="hkValH" class="k12-h2" data-t="k12_deg_h"></h2></div>'
        '<div class="k12-val-g">' + vals + '</div></div></section>\n'
        # 6) Nasıl çalışıyoruz
        '    <section class="k12-sec k12-how" aria-labelledby="hkHowH"><div class="k12-w"><div class="k12-hd k12-c"><p class="k12-ey" data-t="k12_e_how"></p><h2 id="hkHowH" class="k12-h2" data-t="k12_how_h"></h2></div>'
        '<ol class="k12-steps">' + steps + '</ol></div></section>\n'
        # 7) sertifika bandı (sayfadaki tek koyu bant)
        '    <section class="k12-cert" id="kalite" aria-labelledby="hkKalH"><div class="k12-w"><div class="k12-cert-hd"><div><p class="k12-ey" data-t="k12_e_cert"></p><h2 id="hkKalH" class="k12-h2" data-t="k12_cert_h"></h2></div><p data-t="k12_cert_p"></p></div>'
        '<div class="k12-cert-g">' + certs + '</div><p class="k12-cert-n" data-t="cert_n"></p></div></section>\n'
        # 8) Global İş Birliklerimiz: logo ızgarası (kayan şerit ana sayfada kalır)
        '    <section class="k12-sec k12-pt" id="is-ortaklari" aria-labelledby="hkPtH"><div class="k12-w"><div class="k12-hd k12-hd2"><div><p class="k12-ey" data-t="k12_e_pt"></p><h2 id="hkPtH" class="k12-h2" data-t="k12_pt_h"></h2></div><span class="k12-hn" data-t="k12_pt_n"></span></div>'
        '<div class="k12-logos" id="hkPt"></div></div></section>\n'
        # 9) SSS
        '    <section class="k12-sec k12-sss" id="sss-kurumsal" aria-labelledby="k12SssH"><div class="k12-w k12-sss-in"><div class="k12-sss-t"><p class="k12-ey" data-t="k12_e_sss"></p><h2 id="k12SssH" class="k12-h2" data-t="k12_sss_h"></h2><p class="k12-p" data-t="k12_sss_p"></p>'
        '<a class="k12-lnk" href="iletisim.html#form"><span data-t="k12_sss_a"></span> →</a></div><div class="k12-sss-l">' + faq + '</div></div></section>\n'
        # 10) iş birliği CTA'sı
        '    <section class="k12-sec k12-cta" aria-labelledby="hkEndH"><div class="k12-w k12-cta-in"><div class="k12-cta-t"><h2 id="hkEndH" data-t="k12_cta_h"></h2><p data-t="k12_cta_p"></p>'
        '<a class="k12-b k12-b4" href="iletisim.html#bayilik"><span data-t="k12_cta_b"></span> →</a></div>'
        '<img src="{{BASE}}media/brans/noroloji-banner.webp" alt="" decoding="async"></div></section>\n'
        '    </div>\n')


_R12_JS = r"""
/* Revize 12 · Kurumsal: iş ortakları sabit logo ızgarası (kayan şerit ana sayfada kalır), ürün sayısı listeden */
function renderHK12(){const g=$('#hkPt');if(!g||P!=='hakkimizda'||!g.classList.contains('k12-logos'))return false;
 const seen=new Set();g.innerHTML='';
 $$('#ptTrack .pt-l').forEach(l=>{if(l.getAttribute('aria-hidden')==='true')return;const im=l.querySelector('img'),key=im?im.getAttribute('src'):l.textContent;if(seen.has(key))return;seen.add(key);
  const c=document.createElement('div');c.className='k12-lg';if(im){const i=new Image();i.src=im.getAttribute('src');i.alt=im.alt||'';i.decoding='async';c.appendChild(i);}else c.textContent=l.textContent;g.appendChild(c);});
 {const n=document.querySelector('#vHakkimizda .k12-n[data-auto=urun]'),PR=(window.IFD&&IFD.PRODS)||[];if(n&&PR.length)n.textContent=PR.length;}
 return true;}
function renderHK(){if(renderHK12())return;"""

_R12_CSS = r'''
/* ===================== Revize 12: Kurumsal (MediCare Pharma dili) ===================== */
#vHakkimizda{--k-a:#1E5AA8;--k-ah:#2468C2;--k-d:#12365F;--k-aq:#4CBDB4;--k-t1:#1C9AA0;--k-t2:#17707A;--k-cd:#F0EEE9;--k-ice:#EAF2FB;--k-z:#F4F8FC;--k-tx:#1A2B3C;--k-tx2:#5B6B7A;color:var(--k-tx);background:#fff}
#vHakkimizda .k12-w{max-width:1280px;margin-inline:auto;padding-inline:clamp(16px,4vw,56px);box-sizing:content-box}
#vHakkimizda .k12-sec{padding-block:clamp(72px,8vw,104px)}
#vHakkimizda .k12-ey{margin:0 0 10px;font:700 13px/1.3 var(--f-b);letter-spacing:.08em;text-transform:uppercase;color:var(--k-t2)}
#vHakkimizda .k12-h1,#vHakkimizda .k12-h2{margin:0;font-family:var(--f-d);font-weight:800;letter-spacing:-.025em;color:var(--k-d)}
#vHakkimizda .k12-h1 em,#vHakkimizda .k12-h2 em{font-style:normal;color:var(--k-a)}
#vHakkimizda .k12-h1{font-size:clamp(34px,3.5vw,48px);line-height:1.06;letter-spacing:-.03em}
#vHakkimizda .k12-h2{font-size:clamp(30px,3vw,42px);line-height:1.08}
#vHakkimizda .k12-hd{margin-bottom:clamp(28px,3.5vw,48px)}
#vHakkimizda .k12-c{text-align:center}
#vHakkimizda .k12-hd2{display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:16px}
#vHakkimizda .k12-hn{font-size:15px;color:var(--k-tx2)}
#vHakkimizda .k12-p{margin:0 0 14px;font-size:17px;line-height:1.65;color:#4A5B6C}
#vHakkimizda .k12-p2{margin:0 0 24px;font-size:15px;line-height:1.65;color:var(--k-tx2)}
#vHakkimizda .k12-b{display:inline-flex;align-items:center;gap:6px;min-height:50px;padding:0 26px;border-radius:999px;font:700 15px/1 var(--f-b);text-decoration:none;transition:background .2s,color .2s,box-shadow .2s}
#vHakkimizda .k12-b1{background:var(--k-a);color:#fff;box-shadow:0 12px 26px rgba(30,90,168,.28)}
#vHakkimizda .k12-b1:hover{background:var(--k-ah)}
#vHakkimizda .k12-b2{background:#fff;color:var(--k-d);border:1.5px solid #D3E4F5}
#vHakkimizda .k12-b2:hover{border-color:var(--k-a);color:var(--k-a)}
#vHakkimizda .k12-b3{background:var(--k-d);color:#fff}
#vHakkimizda .k12-b3:hover{background:var(--k-a)}
#vHakkimizda .k12-b4{background:var(--k-aq);color:#0E2A4A}
#vHakkimizda .k12-b4:hover{background:#6FD0C8}
#vHakkimizda .k12-lnk{font:700 15px/1.3 var(--f-b);color:var(--k-a);text-decoration:none}
#vHakkimizda .k12-lnk:hover{color:var(--k-d)}
/* 1 · hero */
#vHakkimizda .k12-hero{background:linear-gradient(115deg,#fff 0%,#F2F8FE 45%,#D3E6FA 100%);padding:calc(var(--hdr,76px) + clamp(28px,4vw,56px)) 0 150px;overflow:hidden}
#vHakkimizda .k12-hero-in{display:flex;flex-wrap:wrap;gap:48px;align-items:center}
#vHakkimizda .k12-hero-t{flex:1 1 440px;min-width:0;max-width:none!important;padding:0!important;margin:0!important;text-align:start!important;color:var(--k-tx)!important}
#vHakkimizda .k12-lede{margin:22px 0 30px;max-width:520px;font-size:18px;line-height:1.6;color:#4A5B6C}
#vHakkimizda .k12-btns{display:flex;gap:12px;flex-wrap:wrap}
#vHakkimizda .k12-hero .bc{margin:0 0 22px}
#vHakkimizda .k12-hero .bc :is(a,span,li){color:var(--k-tx2)!important}
#vHakkimizda .k12-hero .bc [aria-current]{color:var(--k-d)!important;font-weight:700}
#vHakkimizda .k12-hero-f{flex:1.15 1 520px;min-width:0;position:relative;margin:0}
#vHakkimizda .k12-hero-f img{display:block;width:115%;max-width:none;height:440px;object-fit:cover;object-position:60% 50%;border-radius:32px 0 0 32px;box-shadow:0 30px 60px rgba(18,54,95,.18)}
html[dir=rtl] #vHakkimizda .k12-hero-f img{border-radius:0 32px 32px 0;margin-inline-start:-15%}
#vHakkimizda .k12-rz{position:absolute;inset-inline-start:-34px;top:-26px;width:128px;height:128px;border-radius:50%;background:var(--k-a);color:#fff;display:grid;place-content:center;text-align:center;box-shadow:0 0 0 10px #fff,0 20px 40px rgba(30,90,168,.35);font-size:13px;line-height:1.2}
#vHakkimizda .k12-rz b{display:block;font:800 40px/1 var(--f-d)}
#vHakkimizda .k12-tag{position:absolute;inset-inline-end:4%;bottom:-22px;background:#fff;border-radius:16px;padding:12px 16px;font-size:13px;color:var(--k-tx2);box-shadow:0 14px 30px rgba(18,54,95,.14)}
#vHakkimizda .k12-tag b{color:var(--k-d)}
/* 2 · binen kart */
#vHakkimizda .k12-feat-w{position:relative;margin-top:-92px}
#vHakkimizda .k12-feat{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));background:#fff;border-radius:24px;box-shadow:0 30px 70px rgba(18,54,95,.12);padding-inline:0;margin-inline:auto;max-width:1280px;width:calc(100% - 2*clamp(16px,4vw,56px))}
#vHakkimizda .k12-f{padding:30px 28px;border-inline-end:1px solid #EEF3F8;display:flex;flex-direction:column;gap:6px}
#vHakkimizda .k12-f:last-child{border-inline-end:0}
#vHakkimizda .k12-f b{font-size:17px;color:var(--k-d)}
#vHakkimizda .k12-f>span:last-child{font-size:14px;line-height:1.55;color:var(--k-tx2)}
#vHakkimizda .k12-fi{width:52px;height:52px;border-radius:16px;display:grid;place-items:center;margin-bottom:10px}
#vHakkimizda .k12-fi svg,#vHakkimizda .k12-vi svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
#vHakkimizda .k12-fi1{background:#EAF2FB;color:var(--k-a)}#vHakkimizda .k12-fi2{background:#E1F4F2;color:var(--k-t2)}
#vHakkimizda .k12-fi3{background:#F0EEE9;color:var(--k-d)}#vHakkimizda .k12-fi4{background:#E6EEFB;color:var(--k-a)}
/* 3 · Biz kimiz */
#vHakkimizda .k12-biz{padding-top:clamp(88px,9vw,112px)}
#vHakkimizda .k12-biz-in{display:flex;flex-wrap:wrap;gap:64px;align-items:center}
#vHakkimizda .k12-biz-f{flex:1.1 1 480px;min-width:0;position:relative;height:520px}
#vHakkimizda .k12-im1{position:absolute;inset-inline-start:0;top:0;width:72%;height:360px;object-fit:cover;border-radius:24px}
#vHakkimizda .k12-im2{position:absolute;inset-inline-end:0;bottom:0;width:54%;height:300px;object-fit:cover;border-radius:24px;border:8px solid #fff;box-shadow:0 24px 50px rgba(18,54,95,.16);box-sizing:border-box}
#vHakkimizda .k12-ort{position:absolute;inset-inline-start:6%;bottom:40px;background:#E1F4F2;color:var(--k-t2);border-radius:16px;padding:14px 18px;font-size:13px;font-weight:600;max-width:210px;line-height:1.35}
#vHakkimizda .k12-ort b{color:var(--k-d);font-size:15px}
#vHakkimizda .k12-biz-t{flex:1 1 420px;min-width:0}
#vHakkimizda .k12-biz-t .k12-h2{margin-bottom:18px}
#vHakkimizda .k12-nums{display:flex;gap:36px;flex-wrap:wrap;padding:22px 0;margin-bottom:28px;border-block:1px solid #E6EEF6}
#vHakkimizda .k12-nums b{display:block;font:800 30px/1.1 var(--f-d);color:var(--k-a)}
#vHakkimizda .k12-nums small{font-size:13px;color:var(--k-tx2)}
/* 4 · Vizyon / Misyon / Kalite */
#vHakkimizda .k12-vmk{padding-top:0}
#vHakkimizda .k12-vmk-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
#vHakkimizda .k12-k{border-radius:24px;padding:36px 32px;min-height:240px;box-sizing:border-box}
#vHakkimizda .k12-k h3{margin:16px 0 12px;font:700 26px/1.2 var(--f-d);letter-spacing:-.01em}
#vHakkimizda .k12-k p{margin:0;font-size:15px;line-height:1.6}
#vHakkimizda .k12-kl{font:700 13px/1.3 var(--f-b);letter-spacing:.08em;text-transform:uppercase}
#vHakkimizda .k12-k1{background:var(--k-a);color:#fff}#vHakkimizda .k12-k1 .k12-kl{color:#CFE0F2}#vHakkimizda .k12-k1 p{color:#E3EEFA}
#vHakkimizda .k12-k2{background:#E1F4F2;color:var(--k-d)}#vHakkimizda .k12-k2 .k12-kl{color:var(--k-t2)}#vHakkimizda .k12-k2 p{color:#2B3D4C}
#vHakkimizda .k12-k3{background:var(--k-cd);color:var(--k-d)}#vHakkimizda .k12-k3 .k12-kl{color:var(--k-tx2)}#vHakkimizda .k12-k3 p{color:#2B3D4C}
/* 5 · Değerlerimiz */
#vHakkimizda .k12-val{background:var(--k-z)}
#vHakkimizda .k12-val-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
#vHakkimizda .k12-v{background:#fff;border-radius:22px;padding:30px 26px;text-align:center;box-shadow:0 6px 18px rgba(18,54,95,.05)}
#vHakkimizda .k12-vi{width:64px;height:64px;margin:0 auto 18px;border-radius:50%;background:#EAF2FB;color:var(--k-a);display:grid;place-items:center}
#vHakkimizda .k12-vi svg{width:28px;height:28px;stroke-width:1.7}
#vHakkimizda .k12-v h3{margin:0 0 8px;font:700 18px/1.3 var(--f-d);color:var(--k-d)}
#vHakkimizda .k12-v p{margin:0;font-size:14px;line-height:1.55;color:var(--k-tx2)}
/* 6 · adımlar: numaralı daire + kesikli çizgi */
#vHakkimizda .k12-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;position:relative}
#vHakkimizda .k12-steps::before{content:"";position:absolute;top:28px;inset-inline:12.5%;border-top:2px dashed #C9DBEE}
#vHakkimizda .k12-steps li{position:relative;text-align:center}
#vHakkimizda .k12-steps i{display:grid;place-items:center;width:56px;height:56px;margin:0 auto 18px;border-radius:50%;background:#fff;border:2px solid var(--k-a);color:var(--k-a);font:700 17px/1 var(--f-m);font-style:normal;position:relative;z-index:1}
#vHakkimizda .k12-steps h3{margin:0 0 8px;font:700 18px/1.3 var(--f-d);color:var(--k-d)}
#vHakkimizda .k12-steps p{margin:0;font-size:14px;line-height:1.55;color:var(--k-tx2)}
/* 7 · sertifika bandı */
#vHakkimizda .k12-cert{background:var(--k-d);color:#fff;padding-block:clamp(72px,7vw,88px)}
#vHakkimizda .k12-cert .k12-ey{color:#8FDCE0}
#vHakkimizda .k12-cert .k12-h2{color:#fff}
#vHakkimizda .k12-cert .k12-h2 em{color:var(--k-aq)}
#vHakkimizda .k12-cert-hd{display:flex;flex-wrap:wrap;gap:40px;align-items:flex-end;justify-content:space-between;margin-bottom:44px}
#vHakkimizda .k12-cert-hd>p{margin:0;max-width:420px;font-size:16px;line-height:1.65;color:#CFE0F2}
#vHakkimizda .k12-cert-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
#vHakkimizda .k12-ce{background:rgba(255,255,255,.06);border:1px solid rgba(143,220,224,.25);border-radius:22px;padding:24px;display:flex;gap:16px;align-items:center}
#vHakkimizda .k12-cr{flex:none;width:64px;height:64px;border-radius:50%;border:1.5px solid var(--k-aq);display:grid;place-items:center;font:800 13px/1 var(--f-b);color:#8FDCE0}
#vHakkimizda .k12-ce b{display:block;font-size:16px}
#vHakkimizda .k12-ce small{font-size:13px;color:#A9C3DD}
#vHakkimizda .k12-cert-n{margin:24px 0 0;font-size:13px;color:#A9C3DD}
/* 8 · logo ızgarası */
#vHakkimizda .k12-logos{display:grid!important;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
#vHakkimizda .k12-lg{height:96px;border-radius:18px;border:1px solid #E6EEF6;background:#fff;display:grid;place-items:center;padding:12px;box-sizing:border-box;font-size:14px;color:var(--k-tx2);text-align:center}
#vHakkimizda .k12-lg img{max-width:130px;max-height:48px;width:auto;height:auto;object-fit:contain}
/* 9 · SSS */
#vHakkimizda .k12-sss{padding-top:clamp(40px,5vw,64px)}
#vHakkimizda .k12-sss-in{display:flex;flex-wrap:wrap;gap:56px}
#vHakkimizda .k12-sss-t{flex:1 1 340px;min-width:0}
#vHakkimizda .k12-sss-t .k12-h2{margin-bottom:16px}
#vHakkimizda .k12-sss-l{flex:1.6 1 520px;min-width:0;display:flex;flex-direction:column;gap:12px}
#vHakkimizda .k12-q{border:1px solid #E6EEF6;border-radius:18px;padding:0 24px;background:#fff}
#vHakkimizda .k12-q summary{display:flex;justify-content:space-between;gap:16px;align-items:center;padding:22px 0;cursor:pointer;list-style:none}
#vHakkimizda .k12-q summary::-webkit-details-marker{display:none}
#vHakkimizda .k12-q summary b{font-size:17px;color:var(--k-d)}
#vHakkimizda .k12-qi{flex:none;width:32px;height:32px;border-radius:50%;background:#EAF2FB;color:var(--k-a);display:grid;place-items:center;position:relative}
#vHakkimizda .k12-qi::before,#vHakkimizda .k12-qi::after{content:"";position:absolute;width:12px;height:2px;border-radius:2px;background:currentColor}
#vHakkimizda .k12-qi::after{transform:rotate(90deg);transition:transform .2s}
#vHakkimizda .k12-q[open] .k12-qi{background:var(--k-a);color:#fff}
#vHakkimizda .k12-q[open] .k12-qi::after{transform:rotate(0)}
#vHakkimizda .k12-q p{margin:-6px 0 22px;font-size:15px;line-height:1.6;color:var(--k-tx2)}
#vHakkimizda .k12-q summary:focus-visible{outline:2px solid var(--k-a);outline-offset:4px;border-radius:8px}
/* 10 · CTA */
#vHakkimizda .k12-cta{padding-top:0}
#vHakkimizda .k12-cta-in{display:flex;flex-wrap:wrap;border-radius:28px;overflow:hidden;background:linear-gradient(120deg,var(--k-a),var(--k-d));padding-inline:0;width:calc(100% - 2*clamp(16px,4vw,56px))}
#vHakkimizda .k12-cta-t{flex:1 1 460px;padding:56px;color:#fff;box-sizing:border-box}
#vHakkimizda .k12-cta-t h2{margin:0 0 14px;font:800 36px/1.12 var(--f-d);letter-spacing:-.025em;color:#fff}
#vHakkimizda .k12-cta-t p{margin:0 0 26px;max-width:440px;font-size:16px;line-height:1.6;color:#CFE0F2}
#vHakkimizda .k12-cta-in>img{flex:1 1 420px;min-height:300px;width:0;object-fit:cover;object-position:75% 40%}
/* telefon ve tablet */
@media (max-width:900px){
 #vHakkimizda .k12-hero{padding-bottom:120px}
 #vHakkimizda .k12-hero-f img{width:100%;height:300px;border-radius:24px}
 html[dir=rtl] #vHakkimizda .k12-hero-f img{margin-inline-start:0;border-radius:24px}
 #vHakkimizda .k12-rz{width:92px;height:92px;inset-inline-start:-6px;top:-20px;box-shadow:0 0 0 7px #fff,0 14px 30px rgba(30,90,168,.3);font-size:11px}
 #vHakkimizda .k12-rz b{font-size:28px}
 #vHakkimizda .k12-feat{grid-template-columns:repeat(2,minmax(0,1fr))}
 #vHakkimizda .k12-f{padding:22px 18px;border-bottom:1px solid #EEF3F8}
 #vHakkimizda .k12-f:nth-child(2n){border-inline-end:0}
 #vHakkimizda .k12-f:nth-child(n+3){border-bottom:0}
 #vHakkimizda .k12-biz-f{height:auto;display:flex;flex-direction:column;gap:14px}
 #vHakkimizda .k12-im1,#vHakkimizda .k12-im2{position:static;width:100%;height:240px;border:0;box-shadow:none}
 #vHakkimizda .k12-ort{position:static;max-width:none}
 #vHakkimizda .k12-vmk-g,#vHakkimizda .k12-cert-g{grid-template-columns:1fr}
 #vHakkimizda .k12-val-g,#vHakkimizda .k12-steps{grid-template-columns:repeat(2,minmax(0,1fr))}
 #vHakkimizda .k12-steps::before{display:none}
 #vHakkimizda .k12-logos{grid-template-columns:repeat(2,minmax(0,1fr))}
 #vHakkimizda .k12-cta-t{padding:36px 28px}
 #vHakkimizda .k12-cta-in>img{flex-basis:100%;width:100%;min-height:220px}
}
@media (max-width:640px){
 #vHakkimizda .k12-val-g,#vHakkimizda .k12-steps{grid-template-columns:1fr}
 #vHakkimizda .k12-f b{font-size:15px}
 #vHakkimizda .k12-sss-in{gap:28px}
}
'''


def revize12(h):
    # diğer dillerde eksik yeni metinler TR'ye düşer (çeviri tema onayından sonra)
    h = _r12("IF.tr=k=>T[IF.lang][k]??T.en[k]??k;", "IF.tr=k=>T[IF.lang][k]??T.en[k]??T.tr[k]??k;", h)
    # sayfa: Kurumsal görünümü baştan (menü bağlantıları: #vizyon, #degerler, #kalite, #is-ortaklari aynı)
    a = h.index('<div class="view" id="vHakkimizda" hidden>')
    b = h.index('<div class="view"', a + 20)
    old = h[a:b]
    if 'id="hkH"' not in old or 'hk-end' not in old or 'hk-med' not in old:
        raise SystemExit('REVİZE 12: Kurumsal görünümü beklenen yapıda değil')
    h = h[:a] + _view() + '\n    ' + h[b:]
    # başlıkta video yok (koyu perde ve video kalkar)
    h = _r12("const PGVID={uretim:'uretim',hakkimizda:'kurumsal',bilim:'bilim'};", "const PGVID={uretim:'uretim',bilim:'bilim'};", h)
    # iş ortakları: kayan film yerine sabit ızgara
    h = _r12("function renderHK(){", _R12_JS.lstrip('\n'), h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 12: stil bloğu sayısı')
    return h.replace('</style>', _R12_CSS + '</style>')
