"""Screen versioned open tables. IDs fixed after Europe PMC search."""

from pathlib import Path
from urllib.request import urlopen
import re, unicodedata, xml.etree.ElementTree as et
from collections import Counter
from hashlib import sha256


def clean(s):
    return " ".join(unicodedata.normalize("NFKC", s).split())


def label(s):
    return re.sub(r"[–—‐−+/&~-]", "+", s.lower().replace("stage", "").replace(" ", ""))


def screen(t):
    for k, tab in enumerate(t.iter("table-wrap"), 1):
        rows = [[clean("".join(c.itertext())) for c in r] for r in tab.iter("tr")]
        st = [j for j, r in enumerate(rows) if r and "tnm stage" in r[0].lower()]
        nd = [
            j
            for j, r in enumerate(rows)
            if r and "lymph node metastasis" in r[0].lower()
        ]
        if len(st) != 1 or len(nd) != 1:
            continue
        s, n = st[0], nd[0]
        if max(s, n) + 2 >= len(rows):
            continue
        block = [rows[j] for j in (s + 1, s + 2, n + 1, n + 2)]
        if min(map(len, block)) < 2:
            continue
        a, b, c, d = [label(r[0]) for r in block]
        if (a, b) != ("i+ii", "iii+iv"):
            continue
        pos = {"yes", "positive", "present", "presence"}
        neg = {"no", "negative", "absent", "absence"}
        if c in neg and d in pos:
            block[2:] = block[2:][::-1]
        elif not (c in pos and d in neg):
            continue
        cols = []
        for idx, col in enumerate(list(zip(*block))[1:], 1):
            if not all(re.fullmatch(r"\d+\s*(?:\([\d. %]+\))?", v) for v in col):
                continue
            lo, hi, y, no = [int(re.match(r"\d+", v).group()) for v in col]
            if lo + hi == y + no and lo + hi > 0:
                cols.append((idx, lo + hi, hi, y))
        if cols:
            yield k, tab.get("id", "-"), cols


def strict(t):
    for k, tid, cols in screen(t):
        if len(cols) != 3 or [x[0] for x in cols] != [1, 2, 3]:
            continue
        (_, total, h, n), (_, a, ha, na), (_, b, hb, nb) = cols
        if (total, h, n) != (a + b, ha + hb, na + nb):
            continue
        yield tid, total, h, n, a, ha, na, b, hb, nb, max(0, n - h), max(
            0, na - ha
        ) + max(0, nb - hb)


def run():
    stats = {}
    counts = Counter()
    for id, h in snapshot:
        name = id + ".1.xml"
        raw = (
            Path(name).read_bytes()
            if Path(name).exists()
            else urlopen(
                f"https://pmc-oa-opendata.s3.amazonaws.com/{id}.1/{name}", timeout=60
            ).read()
        )
        if sha256(raw).hexdigest() != h:
            raise ValueError(id)
        t = et.fromstring(raw)
        if list(screen(t)):
            counts["candidate papers"] += 1
        counts["candidate tables"] += len(list(screen(t)))
        for row in strict(t):
            print(id, *row)
            flag = 2 if row[-2] else int(row[-1] > 0)
            counts[["pass", "hidden", "pooled"][flag]] += 1
            stats[id] = max(stats.get(id, 0), flag)
    print(len(snapshot), counts, len(stats), Counter(stats.values()))


# Fixed PMCID and SHA-256 list for the version-1 input XMLs.
snapshot = [
    ("PMC10067291", "cced39a51201a320a71430db6689f3bcf1e8d3c39ae974276f4084cea5f2ec60"),
    ("PMC10219390", "1c94513af2c9211ca0e74c8f18187b2f1790d135679af48c943cef14b139d3bf"),
    ("PMC10442647", "77457fcd41a14f84aa3d07b6aa1bab01a07adb044786aae84f1ea4ebdbb020e2"),
    ("PMC10534795", "24601b999f72c28a05f98f6b07a999c968484984bd3db0f47d19fc05c53d1a6c"),
    ("PMC10640837", "e7a2402439f116af872d28d79578b1448016e33d3fe94b3e0f19ad12ae8c8158"),
    ("PMC10647187", "26c2c685a31d580f2649e5a51b1b5839dc3e930d88a401ad6122b16215e40e31"),
    ("PMC10713434", "3af2034960f7bc0450332d17fad4699946887717acab90cdaa81724d7e4b6d17"),
    ("PMC10959247", "915492e703ad4700d508ea0ea36db9210c918237951bfe604f367cbaa2ab301b"),
    ("PMC10964575", "7394cefb70c7aea72d6bc9fab1d2dea7a3f4b7e6d2c165fb3b5b8e5e0f1dd5ae"),
    ("PMC10984923", "0b127c983cfb113d7377c4d339c53b0d6b887dff12c90178804bc9dbd08899e8"),
    ("PMC11022693", "f209f1553aa689be09edfa7d872831b7fd9ef3b2c6433e16f007302de4e0b7b6"),
    ("PMC11048329", "79de016a88ca179fc1e506d755ba2e040734c2d4579c155ff89e9665edd87bc3"),
    ("PMC11102615", "50d3b600df7c4e1bbe4f815f8b68f4a352e2dc54f9a4006dc4bdb520201d2b95"),
    ("PMC11145829", "e1ec3f5cb21ca964b1e36182c5a3fa4f4790270d0a9f8b92201620b7f0e6a4c0"),
    ("PMC11370965", "f05ff3a78aabc5398ddf392a58b9dcae195db30104da6c8c3b37df189b189ff8"),
    ("PMC11378458", "bc8e24ee4b4b19d0d872c457c272b59878dc6bf49f7c3bc54863efdbab019807"),
    ("PMC11378508", "a5402b4b4cf1c3bc0fa4ab676df26974ea715d6a776d60ae847cb6dbf28092a9"),
    ("PMC11481669", "79bbc64971e440509c9e9674f4b9c9739e8b53fd22bd7481e13e9c447eb28ee5"),
    ("PMC11574014", "ecb6a707cfb242e2b44db443d8545535c5088b4d2967654cc78e6cc63db18cfc"),
    ("PMC11612700", "3dae8819ad775805edf01384ce2b0e27c443770395590576d7fd74defbbe1fe8"),
    ("PMC11639131", "ffebb2f08a61de93e52a9ebaa3f06c0f2aa0b1e53bc933dad4d4af735b5e18fc"),
    ("PMC11964868", "6ffaceb1021e62d7ed709a8826f2d143073a53b7cf8b90a9e16539cff283a768"),
    ("PMC12022555", "e7195bb89708191a45b5cc6cca26787f092556c0a0365857a78fa2f634c8042c"),
    ("PMC12169990", "46a2089c99d3c366c00e912cf5b9b21f13d644e013c3bec973473ba6a4b38adf"),
    ("PMC12269271", "17fedb1dfc7249c121e6786c02f0231792df4f89fd9283aa7aee129bbed467eb"),
    ("PMC12287413", "89a6f374badfeb89a7d0a5b0845d378348a6f0fd1cab4f5af85ce6e7dbc0dcce"),
    ("PMC12306544", "41132e801cb1a69d0567d68728a72431b68f455d907952c5b9e45bebd8e702ec"),
    ("PMC12360567", "c1502245bf65462b85f4d02890835c0846b77a4bebc4b1b0b028ad0a15cc18ff"),
    ("PMC12376455", "98fc2f7f6c206ccb5854a44ae48896f694c353851079ba44927b3e13b6577dcf"),
    ("PMC12487014", "5176e91895c74eaacd39eea0464e01060539ba61aff5bde282358ff78269d855"),
    ("PMC12528347", "08d3acfa09e9e34ff8445ad88eda431a0a0eaa696bb64b578ab9fe1bd97d1d8b"),
    ("PMC12541920", "65676b51507db54821fbdc58816a37238d565cd14ec3ab4a16293a2ede7a923d"),
    ("PMC12699142", "42c01263b5cf4c67f8ea2de1fad25f1896730c40fde24af55402bcacc6b051c8"),
    ("PMC12754161", "55577904895cc7904fd14635c7a7c52be2f41cacdf17293e09324a37de3d1e38"),
    ("PMC4324590", "98018ab9d16b36aca591d4dbbb7f0cb2fe14ca8dcc5f947aeaeb36594e3cb3e7"),
    ("PMC4358902", "df717af35a93efd3e1b5f113a235ca28c7c747812321478e295fea149f387d9c"),
    ("PMC4482244", "4d62da9932128cc9a44ecbfb531065d1a54b8359832ddf06f38e4ceb5bd4b999"),
    ("PMC4613329", "716b44e1e897219ef26cf872baa2f7c3e7e423814b1497009477c0f02b478bae"),
    ("PMC4695175", "615a7da6f963bb5eda4fe57b85ebb6d151e9596f0ff4ad7d982bbce1da565be4"),
    ("PMC4779190", "11da9d575cbd8c568eca989aaadb72703a380f39ce468a5535d157220e681b44"),
    ("PMC4906799", "c73fae092de7b0dc53119013cea5714c0f8d5c691244d7632c042fa91d987030"),
    ("PMC4936233", "e9193cadfffb39e41e1d44c2cd8a22cba942db5a7475033fce6a014d7bbcff2d"),
    ("PMC4951284", "db6da4c9fea5fc55ff43f9143994cecdc4bf35a3db4c44e52eaf2a8c58b28640"),
    ("PMC5058711", "d6aa2643f0a3c3b1cb5b95151c60e7cd0e6c442ef467131b83a51dfea3b7317c"),
    ("PMC5216752", "831590c9480896e84478bcfadbfee0f78b2cf50353e44d02800711421b528091"),
    ("PMC5240199", "fc7b005e21e9a97f2543ad7fbb592a13e8592b1ed3bc1d264c588aff7b226dcd"),
    ("PMC5260065", "3010b85891a1a1ebdfacbbf4dc317ccc76f1608f15f3e66ec874f85155309652"),
    ("PMC5264038", "22ad3889d31e4cb4338259611ca221c16a90406484009e05fd7a25ef9b06d893"),
    ("PMC5312581", "c89a315ea350941c391d8cc0cb2876d5ce51015052dcc1216ac47ece0186d8a9"),
    ("PMC5342524", "2aa941c91d345449913fd11dd7b45ff254804285496232261f817f669aed8f52"),
    ("PMC5348433", "376cee3c76785769a21dc104fa3afa023a062d1efc986132f4ad7915d10d4240"),
    ("PMC5356860", "3f552ea298f39c8c403ed698dbddeaba34abd5096b5aec6f88aa5a82180321c5"),
    ("PMC5381168", "35fe618a2dd3b321c84a229ca956d23884f7de9ac8d4bce148be9ffede1aff9e"),
    ("PMC5395742", "f2519c13a0d07021a9838e315a4c3fe1b24282b6cdf5c57bed4cdabec1ecbcbf"),
    ("PMC5435329", "96ae33404aef20d8f9761506beaf9d36413230fefaa26ceabd1032b5057fc4d1"),
    ("PMC5485998", "e1ccb66d19d5e15324ffad0cd4d717f475d85dd346ca3d069197acfe8e579d6e"),
    ("PMC5498629", "bb05367a5a26dca7e1a23b91a54a062f50fa57777fda696afa24d54bf890b5cb"),
    ("PMC5530031", "ca3092e445eeb1efe44c508e161cade58e88349bcfb3be140b4fcb4932cd03f6"),
    ("PMC5550490", "70ee0524411d914ddbd8119590c05052857a41f3ec2f29a5c4ae0f5bc363b006"),
    ("PMC5561967", "e534b7c23a8ece0208196ebd47f29226a8eaefbe57091276c44e2f5a3958f4f8"),
    ("PMC5654145", "a7f566b84a0cf4178edd4eb0baa5b5074aaa5abbea01d0af8d74a88ec998539c"),
    ("PMC5687647", "5b03eb3bb32c6b7ca1697d8e07506cec518b8f9cef1ec7cf4b9e284aca5a48da"),
    ("PMC5732801", "0bf2d36759dcf922eb4cebf3e7fba8d38ba35a7858d8ded9ec3dd3556abc4836"),
    ("PMC5733245", "c8c98770c263d2a7c5d6aa212fbe206977742daf520416090a43a905616acbd6"),
    ("PMC5743727", "4cc29f8b9f1e446a71170097178e3e4ee37923da9d9e7ca23f43a7370a2e2646"),
    ("PMC5746109", "af826b9dcb8d0bfcb0549e3b1803756774ba50e56f12058d6cffc75d789e04c6"),
    ("PMC5787784", "70a1d3361f3347b1f94a9ff742c09f263b63a906c83e33f33f60cff498d3d05e"),
    ("PMC6017223", "82ac0e7f5c01b9bdbb7dbcf93143e715b91adc456e9d6c2a8b3c57044d352acd"),
    ("PMC6019942", "d04d936af203359279b9cd4dacf343186d79f03edd1e9a76ed866e470fa22652"),
    ("PMC6027701", "91e7ad91e5055e1a566db17fce1c11e0e22a862efe0288cf90f2bd8a48ee31c7"),
    ("PMC6036717", "a72c7a833436d636db5df5254ccbdda2d9d8776a2ab030887bcd21f4b35e81a6"),
    ("PMC6036878", "be0caf981f60a3e19f576e0493a6a4213430dbf058ab0a1688514de0fe1040ac"),
    ("PMC6096190", "0c25b676286c619c0cf75b9013c9f022ab22dfa55c619bfc5d1743c69c32443d"),
    ("PMC6153531", "99d71e985c16f5bfe46650b63d14ef0f4d787b20ca80592b56c556cb171fed5e"),
    ("PMC6159804", "9c52c9f16844e790cd9fe017c3da7b636df9c5ec11f9bcd1fae787cb2e8de9cf"),
    ("PMC6171011", "50ec3c3fddf19853fca3c30cf7172794e23601998539d25769a786798285a101"),
    ("PMC6219251", "68ca9b6085236677d53c8e33f0d0aa4af922be0f4346c91951a994bfa1298e78"),
    ("PMC6243833", "88b399e2a1ef74d127e10eb18237b871c28aa1b7d54e46407ed4fbf2cea54ec1"),
    ("PMC6260128", "1fa22c38ca6fa791fb70c7fe350128ab5df777d4dfbe09b03fdc161eeeecece7"),
    ("PMC6287006", "d236d912ca744a98901e4c3206b78028ce7f15191eea872adf9374e1f23545b3"),
    ("PMC6330974", "9400c924861178da202aa8a709ae78de87bdeebc937df2dbca804e7902572659"),
    ("PMC6434206", "b467997e90e1b42b9b2ad9234c42ade9e2698202240560a605c9af3feabb98b3"),
    ("PMC6445241", "6dc968eeaa6eafa9893c48825e3322a06e19cb26b3c3400d664336bf788fed31"),
    ("PMC6465376", "38ad1735cdbc605cced85800361d1621b33118306624393d2c45e27d19af6aa6"),
    ("PMC6487381", "1024deee937ab369b7262bdd925c68a1bf297c1e41b6eaaaa8b528fee063a955"),
    ("PMC6489568", "c9424ca5f145e50a2545d511241b4bb200c69bea65d63a3628ebde53007d039b"),
    ("PMC6507442", "8c8e7381c0a55a51e52c6012c1ce370c61fee79c8264eec477f4a537c1e42965"),
    ("PMC6507519", "b331771b8ca6706bff8855d3371556afed5ebbce1c1d31b0a4d4e6011c36b21c"),
    ("PMC6603277", "e87035aab84447365a5201d9b97f813bc62fb012dd5e6631ae00bb41962fe057"),
    ("PMC6620382", "3ff6945c15d06fca41f2f791ddd4fab48accb122c50a943b47e61854b7b2c866"),
    ("PMC6718252", "79122e5a1d7d4b509252c9b28d0c547c3521f6596358116fe939c61540c8d4c9"),
    ("PMC6732999", "70977f2a474a4029593265d6e7b75919ac947f1c46dfacd18030cd1848ffcc29"),
    ("PMC6767558", "3a46dbff9983ccb869d61c0500bd196963d1a48637976942a25060a251ee38a2"),
    ("PMC6781488", "702fb75425bf2847beb590527416450a3edf9fef997addc8dcc687dff2783e3d"),
    ("PMC6827517", "d53c028fbec0108527df3553fb13b5948aabfe4c680ca6811dd38f7357ab9020"),
    ("PMC6843873", "35af28c3770576028cc258fff24b578ec74b9ae197dcb25cbf9c74c0b71b181d"),
    ("PMC6902849", "349201a41794860e00fc96cfe45aab428b05b89606034eccab4164a16af212f9"),
    ("PMC6913283", "1e86bc5f24c12790aec675eba78a4c644db694c00ce66e4b0113b89ef49c7a67"),
    ("PMC6927239", "be4153273c2aa0282f595bc10ba764571d7a552145905d8a9c8ae2e4e3453b0a"),
    ("PMC6927972", "e2fb08d84e02309eab3b40f2e186b0df3941b7ccc9cec30c73c582f2c735a8b7"),
    ("PMC6938724", "edea573d4bbfd388d74a93eb3fdcd9bac68790da01614e64a861aea6350f4db9"),
    ("PMC6986148", "d65e2442a462aa0a1cd80486c19516fd74c2c5174de18f207887a7e931acd14d"),
    ("PMC6988476", "1fa21db473d3d7139d3ef57eee9d131fa91b7f4e3fd1e9df315cd3ecb8982b1c"),
    ("PMC7023808", "701a158856efaf520097d4bb794891c4054030950dada19f2b67b030eb99b920"),
    ("PMC7049328", "5a4de0ae858671997fc094fe94c51a867e0aac490bccf988f06eb15cbf6f7eb0"),
    ("PMC7053619", "757460e510e1a43690c3dadd38f9d7897339a3be29cc2ee9525eaca503e214d1"),
    ("PMC7064789", "852dcb622d754e53b31a797c168a7f3bae2ff176ceb7b510d9c1b66200e69d39"),
    ("PMC7077605", "66420c1e5dd54d9e1d9f152f5591c8e2c75a062467eca3b11fe0f1c2877ec151"),
    ("PMC7097945", "3d0c67fb321ea60bf92f487990467a748c99f2e4a38a0b5d3eb970ca28029e69"),
    ("PMC7186720", "57b5453c34a18e7a6375d826cac4705975fec4951e1591bccfa7de6ea498a4f1"),
    ("PMC7202315", "99ba4fdc9a9c77215d67454ecdc9f4d586344661693dfcfd595a08c2b4fae64b"),
    ("PMC7218457", "9f851cf1b2de7c394c17783e646aacb3ce0e3f86029fea3c2582d6bae67a79fc"),
    ("PMC7221442", "c23dc1d379e27891641f579b7720d10eb903e2e4c5b150d0966387e7f5363a2a"),
    ("PMC7261383", "b27e9592abcbfe33a49387e0f6c3b0a3ad7824b6f4372b0cb28cdf806c5bc9b8"),
    ("PMC7307335", "077ced9053ee82f80b63c0d2761a4d7f8f3ee5040e8517baa6f30438157c02c0"),
    ("PMC7308148", "44eaa89a448250ac41eb29ca3bf062c24a66bd1163abb81c071953858f4f406c"),
    ("PMC7326074", "c803f2d69fa384e1af3deba6858c6c2d30e863a9dd19a28bdc03671b7c7c3df4"),
    ("PMC7343494", "e8d6a1a177fd81098a39d0e6b142e13e503bac1f19ceb4424ef9c66c7268adb0"),
    ("PMC7343517", "21e3d8c661131667ae656ac4244ebd92e43985a70c98d2d5ffdd96da439ca9e1"),
    ("PMC7426996", "817bea48296685c365ab07ff5126339bf561788075b3c8d3602e47815e596130"),
    ("PMC7457704", "86855ee2177688b0bf4119c6405bd7a9f363d1121a2cc7845a3ec6b24c38bc9e"),
    ("PMC7552539", "d575f32dba0647e7410f2af49a6791e08b3d5e4245da358d4d61043a9146565c"),
    ("PMC7553665", "ee8c1c1bd7a56c181eefda2c4da6297203a453adeedd73c1eda5d9c6f66035b8"),
    ("PMC7591988", "2acd64b578e110da383e170638d31cebc4a6600879cf8cd63f0bf4df272feb20"),
    ("PMC7601345", "d8387f7cbf2526927419c4db219b330871c8497edc4aed989942b751cf83839e"),
    ("PMC7646096", "95a12f49690e68ad0c70ac968957e4c4d927acd679f0eccbd6f6da06f48b0a22"),
    ("PMC7646102", "65b99288cca67069f8508c05d775ea0b8db772d30ea730275f5ebff92f3b977f"),
    ("PMC7680191", "171a980ed3814102022454aeea04c0d3b6b31614f34c285bc453e66e5cdbd6ef"),
    ("PMC7700003", "a0884a05a5e66a80528d1186820e3ce3832089ea3ce52d16bf5c276a043bfc6b"),
    ("PMC7724499", "7dd6fcb024e16de867f7823057e2c06f97d8b1ebf45b14c5750a0f0bd36dcc3f"),
    ("PMC7837577", "17189a5b2df646064dda3299a0cfa086de5e4fbb97b2b60b586ea6907415b239"),
    ("PMC7850577", "e94923e894a26004870dd37fe1c4a0e4cd0954d1a87971f729307947d5d16bd0"),
    ("PMC7982552", "6020581b345aad0214a77c0d2f1524697d0845601c5f6fe9a1f78206154acf92"),
    ("PMC8003318", "4fb8f699b0ef24be68c58dfd09fe2a32a477d06ac95a097010f1f3e1d479eaae"),
    ("PMC8035785", "7a03af21426c29d0403582d3ef2ef8854d8a26a9d8ffba53945a98969be58547"),
    ("PMC8097102", "a97f77bc52cac411252dbc88b6812f1228929c7d6a7f8e5fbce54bc79d262778"),
    ("PMC8170199", "8d50de73c56481174dd92b37fe44b899eeff0e64f9fd4338c90185f73d1fb1cd"),
    ("PMC8190090", "6c55686bc306f688e293c15febd7f78a35c6b59246cd7ee5e24bfb465fca9962"),
    ("PMC8233859", "8572cc694b60908a7282cf7f034001d5c41ac233ced27efe809359ec8edc3606"),
    ("PMC8290353", "0b46baf9923f9469118d81c4d1a9ab89c23757ae0b7526c424218e05f3d76ec6"),
    ("PMC8362518", "07af159e96565cedfa2e6325bbbe2fbf659fbec2d2de5513afb5edf9a6501297"),
    ("PMC8370585", "6586e245287b5cdddb6121ff0422589c4676e953f3c9107e335cf30db8734905"),
    ("PMC8525097", "53645fc321cf7e56aa7c37346bbad774eba6612cfa89bb93c4fff2fa929e4a14"),
    ("PMC8534193", "d575c40ad6de297f33ecd584250390f583a4b181c56861253d44f2542fc43f67"),
    ("PMC8602699", "22daac236a30e6cf223a0467263681128ad50b34d5dd559a4ba14c3491c2e975"),
    ("PMC8610931", "47a2fda2f3479fd1a52b6c6983b15d3d4d6cbebd5379ba5bfabf53d4425e207d"),
    ("PMC8612862", "9c9777da55234fc8f3ba27e4befd5bde4a2848c36d72137b45a574240f6514c0"),
    ("PMC8728313", "0381ffe57f2a95b771b3763cd0dbe9fae828868064647774a40b4755be41cc5b"),
    ("PMC8793146", "ec82c2950700f70dc4b9bc2661d1082bfa875be43d26d76787e0ca1d04784638"),
    ("PMC8805941", "ee82876250ffd84134193cfba6d91ba13d25bb85653e6df703a9978d7cc99c79"),
    ("PMC8806480", "2ab9be55add0742c970a040ca2c5e83e34b0d4be79bd1aa45fe0bdbd50a908ea"),
    ("PMC8806836", "2650d0bf782e6bcedbf3e519a18514d849a2d909a87a68b409e64712ba5af1e7"),
    ("PMC8901582", "c466d96baa1d2d39fc2ca81bc41b5fe156b0e4f838b4da84e0ca5f4bef483548"),
    ("PMC8908941", "380b5d4fccebd1e32efbd172a6e5f73c186a1f309154164013c306ccfab34c4d"),
    ("PMC8965133", "df6144dc7b25814e49204a9f3098e8af6687d013f6351726664c5dad8a0d9b03"),
    ("PMC8974013", "72cf63e0ad9dee96a61af800e3830a5f141121b50deb7a85ecc8617582540478"),
    ("PMC9008838", "7d37845b69a3184483ab2b8da45b2e36f3897e599f7e0693909b343bae628751"),
    ("PMC9207376", "08cb55dea736e8b217cd5461c53a77517df707cfa3f9e707b894255c02383765"),
    ("PMC9262158", "24ff1fc311d8159420af39539a44e4e495f65c47035e51e93dbee1e5575c27da"),
    ("PMC9315215", "ff3e677c5913f772c6dc5a0cb3bc3c449f50836a1e993b9ecdb40c1720a66e5e"),
    ("PMC9494907", "89736007eee6fb5cb3c55d7a3efafeb860adce15223f9687c99487158abad46a"),
    ("PMC9590653", "b0107f7610664190948e2f69969a8c4ed58330ea0da578bf411c244d855228ad"),
    ("PMC9658439", "bbf27fc045ac3bba8502f88b0832d4fcfa2ee66507b5a549430ebdda038fe9e4"),
    ("PMC9688127", "dd6e28d2f857441e9e29d7f1e55d0aaf1d13d8abaf6fb5853450e4321b152307"),
    ("PMC9701853", "0d2444db24a0786e817a16f866bc2207fcc671d18d86bc6f09ecbbe6ea4cb475"),
    ("PMC9721038", "b95203c92c71d480a26e37afe449cad59d155d973123fc2075e9d44555e306a0"),
    ("PMC9795369", "1d1bd6e0999d1367b24e397adf7068ac748d4a64a3898d3806fb049870cd9b30"),
    ("PMC9837176", "ada0b2906c95e4f2622959c65b979d548f33d55f44bc673ef67e61deaec154ba"),
    ("PMC9891294", "a1264085d9de9b1310fcc3c8c09b4edddcb86d56b8d90801071480243a77cd0f"),
]
if __name__ == "__main__":
    run()
