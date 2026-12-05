#!/usr/bin/env python3
"""
Downloads every photo the new Morning Mist website needs from your existing
Squarespace site into the "images" folder (keeping the exact folder layout).

HOW TO USE
  1. Put this file in the website folder (next to index.html).
  2. Open a terminal in that folder and run:   python3 download-images.py
  3. When it finishes, run:                    python3 check-images.py

 - Safe to run again: files already downloaded are skipped.
 - If some fail, just run it again (Squarespace sometimes rate-limits).
 - Do this BEFORE you cancel Squarespace. The photos are only there while
   your Squarespace site is live.
"""
import os, sys, time, ssl, argparse
from urllib.parse import quote
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor

BASE = "https://images.squarespace-cdn.com/content/v1/54900502e4b033a463be5b61/"

PATHS = [
    '1445016522125-Q7VQEDY2JWV91BVG9SY4/dew-drops.jpg',
    '1445025429093-9TRTAKYP4APL09VJJI6A/IMG_1108_1600x1067.JPG',
    '1445103617439-FA1K0V9W1OYWTFP6STFO/16092746791_cea3246e20_o.jpg',
    '1445617208282-3F0GKU7BFMMPX1TZLS16/tmm_focus-001.jpg',
    '1445617209923-OF4THRUZ5UFJC2NNLOL9/tmm_focus-002.jpg',
    '1445617217244-ORA25RGS42SX19K2Y9UH/tmm_focus-003.jpg',
    '1445617217920-7OZJB2QLNSBI0THAWBHC/tmm_focus-004.jpg',
    '1445617223654-YM9KX5KI47SKIAJ0SDS8/tmm_focus-006.jpg',
    '1445617225367-BB68E1GCGKKM0WETNTNP/tmm_focus-005.jpg',
    '1445617234273-AQ5VOE826NKSMHHBDOVV/tmm_focus-008.jpg',
    '1445617234423-IXED65PYB3MWLMHOO6AN/tmm_focus-007.jpg',
    '1445618467948-Y02M5CU8083NMYO6OBNE/image-asset.jpeg',
    '1445618526788-FQ8RK8K3BKAPC0EOBKV3/image-asset.jpeg',
    '1445618587565-2RVC63SKZA2TO91G0ZIT/tmm_general-003.jpg',
    '1445618705123-0D4ICCS0YXDV5I7OTG0W/image-asset.jpeg',
    '1445618834820-8ZQIIEL6J9WYLMLBU24D/image-asset.jpeg',
    '1445618894753-HS2YI952GE75OOX0FSCD/image-asset.jpeg',
    '1445618939363-A62LGNLY3XCVV0DBH93C/image-asset.jpeg',
    '1445619104323-VXV063EQT32BC4OL35XN/image-asset.jpeg',
    '1445619622806-AJHGTYWRXQUB8IID8QHP/image-asset.jpeg',
    '1445619992436-HLPYFOXXAKKIF4XT5ELI/tmm_rdrops-001.jpg',
    '1445619995064-MYC4S2658RA4SH8KTHT7/tmm_rdrops-003.jpg',
    '1445619995805-PJ9POSNT823VAIZ58QZS/tmm_rdrops-005.jpg',
    '1445619997731-91QQL0B5X1QQO2IDJXAG/tmm_rdrops-007.jpg',
    '1445620209815-O02KMDCDKS3BBV7JG0LO/image-asset.jpeg',
    '1445620298399-SK5R4FDCWDYF9NM80KZN/image-asset.jpeg',
    '1445620329707-BIQD13D61FKQVPVCI4O0/image-asset.jpeg',
    '1445621740684-G1P5D9IMV8P297IWK07J/tmm_ddrops-009.jpg',
    '1445621950877-6IADFFE0E9S6UITZMCKC/tmm_ddrops-001.jpg',
    '1445621952693-ZKXC5E2COI5U2ZWYY6QI/tmm_ddrops-005.jpg',
    '1445621953274-09MK1RRZLK0P7TLPASEU/tmm_ddrops-003.jpg',
    '1445621954456-IZX99UWN45EK0RPW03OU/tmm_ddrops-007.jpg',
    '1445622220430-TCOEER88WCL3FFFTW1NH/tmm_ddrops-011.jpg',
    '1445622220666-1XU3YZ3QNMVTF3GKP8WY/tmm_ddrops-013.jpg',
    '1445622333008-RY564LQAR473MF1XXVF7/image-asset.jpeg',
    '1445622440326-DPVAWPTI8SYHHQN6JPQ9/image-asset.jpeg',
    '1445622484686-W0Y1KJXLM661EEFWMXB9/image-asset.jpeg',
    '1445622537200-YZATUXYAN252D15907IY/image-asset.jpeg',
    '1445628437808-MTNDYM08F4Z2UL3LS9FG/tmm_views-014.jpg',
    '1445628738960-P6C7W5YZJ8K8FGEXXSOR/tmm_views-001.jpg',
    '1445628741466-97WQP1Z2SDBWDO5HATLG/tmm_views-003.jpg',
    '1445628743004-DZQ6S93RXA26621F8Q5L/tmm_views-005.jpg',
    '1445628745084-90Y3I2N330BZX5ZPH4S6/tmm_views-007.jpg',
    '1445628746170-WOJ0SGBHS5JBBCUMP68K/tmm_views-009.jpg',
    '1445628749504-FZ1IK0OIQSLW9ZRO6LL9/tmm_views-011.jpg',
    '1445628751871-HGTY6TUVAPRVP8O6FLWI/tmm_views-013.jpg',
    '1445628751890-78G2JNYJW0X3RVVSBJBA/tmm_views-015.jpg',
    '1445628756826-U4Y85L78TMUCPQDZ8WOM/tmm_views-017.jpg',
    '1445628757146-3YM32W0YE8T4OBM7TOQI/tmm_views-021.jpg',
    '1445629464208-JEZ5XMYQANI9AYYFKS39/image-asset.jpeg',
    '1445629669134-Y7QZBLGOKBY5TILWGJ9Y/image-asset.jpeg',
    '1445629713188-8HE1115006ZHNEM56OYV/image-asset.jpeg',
    '1445629765149-V3VTJT1YBJ2MFT432JSN/image-asset.jpeg',
    '1445629812960-CLVWV43CO3AA0Q1GEMK4/image-asset.jpeg',
    '1445629951961-G951QG1CVMCV6H22VNP2/image-asset.jpeg',
    '1445630775757-7VBLFA75CEYTY5Q50NMM/tmm_general-005.jpg',
    '1445631039898-XB8LVGJY3LCEV09DFTOM/tmm_views-004.jpg',
    '1445666148381-UX2HRU0SK4RPT1XDLD7L/image-asset.jpeg',
    '1445666218662-EMGJUZBGIPL03N2Y68TN/image-asset.jpeg',
    '1445666312647-W195Y0H644SPUC7W5FGP/image-asset.jpeg',
    '1445666986094-AOTJSAJMIEQSW5TVLNJ5/image-asset.jpeg',
    '1445667038534-CZKJ2WJKVHGQW1NX612F/image-asset.jpeg',
    '1445667163964-XYCV6ZJPFM5PD13R0S7C/tmm_focus-012.jpg',
    '1445667237540-BHIDX88OZPLWEB0NGPF0/image-asset.jpeg',
    '1445667978098-YESSNG14M98AZHKFEWPU/image-asset.jpeg',
    '1445668066362-EDM5SS0N89VLTDLKEQ9G/image-asset.jpeg',
    '1445686199629-UYLXP3OLMR79TCW2LR6F/image-asset.jpeg',
    '1445686245551-I0VA5K3DUEALOA6K3HI2/image-asset.jpeg',
    '1445686410215-IKGSOK83WECJARJ74GQV/image-asset.jpeg',
    '1445686559690-F2ZQ2G24OVUQMNY0HBDQ/image-asset.jpeg',
    '1445686733130-IZSFAX80S1A2MWH2N68S/image-asset.jpeg',
    '1445687075381-ZKC442W996K8VBHGT6KO/tmm_moonlight-001.jpg',
    '1446128471130-RK5HQNGHRDSQRHRVWNGH/TMM+Distances.jpg',
    '1446213201357-K6RH0U6Y857FNY57WZ8D/rain-drops.jpg',
    '1446221471134-1E1GDVPRONAWXFFEWEM9/EdakkalCaveCarving.jpg',
    '1446236149165-Y5U4HEVUXL5SDLGBJJC3/tmm_attractions-012.jpg',
    '1446236154716-D4RIH1Q6RGI8U7DGSOIM/tmm_attractions-011.jpg',
    '1446236158198-UUUY87H5TX46EFYAALAW/tmm_attractions-009.jpg',
    '1446236158519-EKF3ATLK2VS18MXH28A1/tmm_attractions-010.jpg',
    '1446236165877-6KI4LZLRB3V51AKPGOV3/tmm_attractions-007.jpg',
    '1446236170664-58TW8IL91A990A4EVFMB/tmm_attractions-008.jpg',
    '1446236176493-J1NVQE68HVJBNDNQL41M/tmm_attractions-004.jpg',
    '1446236179381-OW9K6KP769ZOIS9RCE8S/tmm_attractions-006.jpg',
    '1446236184194-7RYV3VL8JRRPWN1CJC6O/tmm_attractions-002.jpg',
    '1446236188971-B1NE3ZRB42TR0OZVBKI2/tmm_attractions-001.jpg',
    '1446236189516-NQN1WZ6UDLOPAVZELMZI/tmm_attractions-003.jpg',
    '1446238542934-GXXW3QTUARD5B1TN0UAQ/Edakkal-caves-Kerala-India-3.jpg',
    '1446238543780-K7VW8VCKF4D4LEOXRLFR/edakkal.jpg',
    '1446238544328-1AKR98TBVO74JE59UATO/b-edakkal-cave-steps.jpg',
    '1446238547233-DSEM48DCQLUOVMFX6S95/Edakkal+Caves.jpg',
    '1446273265912-SKCYSEJ8AWU679G586TC/tmm_attractions_soochipara-001.jpg',
    '1446273300096-QNVYXTY5J8KKXPMDOBEA/tmm_attractions_soochipara-003.jpg',
    '1446273300314-HB6FTNH8T84NBYUBURNW/tmm_attractions_soochipara-002.jpg',
    '1446273304449-CMADVGNOOW6IN2PFWAG5/tmm_attractions_soochipara-004.jpg',
    '1446273304596-IJEA4V35GQQIQ8NWLO2F/tmm_attractions_soochipara-005.jpg',
    '1446274570356-EV11PPUHYHZ5DBG5QG1O/tmm_attractions_kuruva-001.jpg',
    '1446274571440-GAKV3OO2EPNRD8LOUD8D/tmm_attractions_kuruva-003.jpg',
    '1446274572846-NLFS9C3PY1KJ9ZJOOSYF/tmm_attractions_kuruva-002.jpg',
    '1446274574326-OFJNXHMTKF43L1U2SQ3X/tmm_attractions_kuruva-004.jpg',
    '1446274576165-6X0STBA9BLGHG4JEL79F/tmm_attractions_kuruva-005.jpg',
    '1446279178583-QB41M994H2BJVJUKYDCU/tmm_attractions_chembra-002.jpg',
    '1446279178746-KYKTVG8NF9YMO0PERE3O/tmm_attractions_chembra-001.jpg',
    '1446279182594-A6W3RT85GC04Z7OFJSHJ/tmm_attractions_chembra-004.jpg',
    '1446279182699-RC1R3WHWJEY7LDDLZYEB/tmm_attractions_chembra-003.jpg',
    '1446611564386-B40JNBNFJ4ZEX9K9KCG2/tmm_attractions_brahmagiri-001.jpg',
    '1446611566451-WZH227ISZZ6WQJ8A2JZQ/tmm_attractions_brahmagiri-002.jpg',
    '1446611566518-TN63CC0SLF04OGG1DTZT/tmm_attractions_brahmagiri-003.jpg',
    '1446611569093-D2PO422VTZQ7QSKKEVH6/tmm_attractions_brahmagiri-005.jpg',
    '1446611570478-BJ1ZCWWL9IR7ORSE7JSW/tmm_attractions_brahmagiri-004.jpg',
    '1446611572934-VDGH8GGSWXYVH2ROPBT7/tmm_attractions_brahmagiri-006.jpg',
    '1446613192191-XUOH146UOFJS76N5IR2Y/TMM_website.png',
    '1446878340057-09979PVA9H15CGF13UHL/tmm_attractions_tholpetty-001.jpg',
    '1446878343290-WQMXYM8KPC4NB8J4V5QD/tmm_attractions_tholpetty-003.jpg',
    '1446878343729-57NM4HGW4GJQZ9A7QC2B/tmm_attractions_tholpetty-002.jpg',
    '1446878347225-R3VFCQSETNHPVAAZSZBH/tmm_attractions_muthanga-002.jpg',
    '1446878348034-XYQUGPK98IDN0X0PED60/tmm_attractions_tholpetty-004.jpg',
    '1446878352712-944ED1IQWF48YNGQ0C2K/tmm_attractions_muthanga-005.jpg',
    '1446878353083-8PPFPXEI2RF1I32EKVUA/tmm_attractions_muthanga-004.jpg',
    '1446878357056-D09C1DY0QBEFY930HQAX/tmm_attractions_muthanga-003.jpg',
    '1446878357488-PAME0YA9KFC8CXESXT78/tmm_attractions_muthanga-001.jpg',
    '1447045101759-N8JGASS27E5AQZHF9738/tmm_general-013.jpg',
    '1448969982214-CYRFHPTV2KDTKQ7I23K8/tmm_brochure_photos-002.jpg',
    '1450550894284-05GJJEPOHQ9U4ON0UX8Q/image-asset.jpeg',
    '1450551070509-J1NKZME0RDQ68Y1AOFPC/TMM+HNY+-+01.jpg',
    '1450553497905-U677IFY2Y3R893Q5G9BX/image-asset.jpeg',
    '1450553560389-N94XZIIKHJBWGN3N6DBG/image-asset.jpeg',
    '1462630709148-Y3CZRFW7QJ899A5MX62V/tmm_owaves-005.jpg',
    '1462630712271-3SVPJSGPMKCVP8MQY9V1/tmm_owaves-004.jpg',
    '1462630714453-81W0J15J86NO6LB6PUTA/tmm_owaves-006.jpg',
    '1462630716339-IVWGINPOXWPWSO3AIFN5/tmm_owaves-007.jpg',
    '1462631428381-JACXOJVWKA7XNMP88M3B/ocean-waves.jpg',
    '1541144344414-7RIWEIBZCGA23T0HA7C0/tmm_general-010.jpg',
    '1541145989702-8PZWAWE3KT9Q66JU99XB/tmm_general-005.jpg',
    '1705286165310-GQCPB42365QZZ127IQV4/TMM2024-9.jpg',
    '1705286257806-DGWMWDPQ5RSEP88TKWQI/TMM2024-26.jpg',
    '1705286988664-O6HKA5KXXCH3QX0GRAW6/tempImagegcQQAR.gif',
    '1705287279892-ND2MAOH0XLS3QYZ89FMA/tempImageBHrQcV.jpg',
]

def fetch(args):
    p, out, base, ctx = args
    dest = os.path.join(out, p)
    if os.path.isfile(dest) and os.path.getsize(dest) > 0:
        return p, "skip", ""
    url = base + quote(p, safe="/+-_.~")
    err = ""
    for attempt in range(4):
        try:
            req = Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
                                        "Referer": "https://www.themorningmist.com/", "Accept": "image/*,*/*"})
            with urlopen(req, timeout=60, context=ctx) as r:
                data = r.read()
            if not data: raise IOError("empty response")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            tmp = dest + ".part"
            open(tmp, "wb").write(data); os.replace(tmp, dest)
            return p, "ok", ""
        except Exception as e:
            err = str(e)
            time.sleep(1.5 * (attempt + 1))
    return p, "fail", err

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "images"))
    ap.add_argument("--base", default=BASE)
    ap.add_argument("--insecure", action="store_true", help="skip SSL certificate checks (only if you get certificate errors)")
    a = ap.parse_args()
    ctx = ssl._create_unverified_context() if a.insecure else None
    print("Downloading %d photos into %s ..." % (len(PATHS), a.out))
    ok = skip = 0; failed = []
    with ThreadPoolExecutor(max_workers=5) as ex:
        for i, (p, st, err) in enumerate(ex.map(fetch, [(p, a.out, a.base, ctx) for p in PATHS]), 1):
            if st == "ok": ok += 1
            elif st == "skip": skip += 1
            else: failed.append((p, err))
            if i % 10 == 0 or i == len(PATHS): print("  %d / %d" % (i, len(PATHS)))
    print("\nDownloaded: %d | already had: %d | failed: %d" % (ok, skip, len(failed)))
    for p, e in failed: print("  FAILED:", p, "-", e)
    if failed:
        print("\nRun the script again to retry the failed ones.")
        if any("CERTIFICATE" in e.upper() for _, e in failed):
            print("Certificate errors? Try:  python3 download-images.py --insecure")
        sys.exit(1)
    print("All photos are in place.")

if __name__ == "__main__":
    main()
