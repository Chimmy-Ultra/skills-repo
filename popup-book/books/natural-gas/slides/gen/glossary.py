"""Replace every slide's speaker notes with a term list: English, IPA (US), part of speech, Chinese.
Run after any generator that rewrites slides. Old notes are kept once in gen/notes_backup.json."""
import json, re, html, os

ROOT = '/home/claude/natgas-deck/project'
BK = '/home/claude/natgas-deck/gen/notes_backup.json'

# (display, regex, ipa, pos, zh, only_slides or None, skip_slides or None)
G = [
 ('natural gas', r'natural gas', '/ˌnætʃərəl ˈɡæs/', 'n.', '天然氣'),
 ('fossil fuel', r'fossil fuel', '/ˈfɑːsəl ˌfjuːəl/', 'n.', '化石燃料'),
 ('methane', r'methane', '/ˈmeθeɪn/', 'n.', '甲烷'),
 ('hydrocarbon', r'hydrocarbons?', '/ˌhaɪdrəˈkɑːrbən/', 'n.', '碳氫化合物；烴'),
 ('natural gas liquids (NGLs)', r'NGLs?|natural gas liquids', '/ˌen dʒiː ˈelz/', 'n.', '天然氣液（乙烷、丙烷、丁烷等較重的烷類）'),
 ('ethane', r'ethane', '/ˈeθeɪn/', 'n.', '乙烷'),
 ('propane', r'propane', '/ˈproʊpeɪn/', 'n.', '丙烷'),
 ('butane', r'butane', '/ˈbjuːteɪn/', 'n.', '丁烷'),
 ('pentane', r'pentanes?', '/ˈpenteɪn/', 'n.', '戊烷'),
 ('processing plant', r'processing plants?', '/ˈprɑːsesɪŋ ˌplænt/', 'n.', '天然氣處理廠'),
 ('impurity', r'impurit(?:y|ies)', '/ɪmˈpjʊrəti/', 'n.', '雜質'),
 ('dry gas', r'dry gas|dry natural gas', '/ˌdraɪ ˈɡæs/', 'n.', '乾氣（已分離掉 NGLs 的天然氣）'),
 ('pipeline-quality', r'pipeline-quality', '/ˈpaɪplaɪn ˌkwɑːləti/', 'adj.', '管線級的（可送進輸氣管線的）'),
 ('utility', r'utilit(?:y|ies)(?!-scale)', '/juːˈtɪləti/', 'n.', '公用事業公司（配氣公司）'),
 ('mercaptan', r'mercaptan', '/mərˈkæptæn/', 'n.', '硫醇（加進天然氣的臭味劑）'),
 ('odorant', r'odorant', '/ˈoʊdərənt/', 'n.', '加臭劑'),
 ('producer', r'producers?', '/prəˈduːsər/', 'n.', '生產商'),
 ('diatom', r'diatoms?', '/ˈdaɪətɑːm/', 'n.', '矽藻'),
 ('algae', r'algae', '/ˈældʒiː/', 'n.', '藻類（複數）'),
 ('silt', r'silt', '/sɪlt/', 'n.', '粉砂；淤泥'),
 ('seep', r'seep(?:s|ed|ing)?', '/siːp/', 'v.', '滲出；慢慢滲漏'),
 ('fine-grained', r'fine-grained', '/ˌfaɪnˈɡreɪnd/', 'adj.', '細顆粒的'),
 ('trap', r'trap', '/træp/', 'n.', '圈閉（把油氣困住的地質構造）', ['c1-origin']),
 ('conventional gas', r'conventional gas', '/kənˈvenʃənəl ˈɡæs/', 'n.', '傳統天然氣'),
 ('shale', r'shale', '/ʃeɪl/', 'n.', '頁岩'),
 ('tight gas', r'tight gas', '/ˈtaɪt ˌɡæs/', 'n.', '緻密氣'),
 ('tight rock', r'tight rock', '/ˈtaɪt ˌrɑːk/', 'n.', '緻密岩層（孔隙很小的岩石）'),
 ('associated gas', r'associated gas', '/əˈsoʊʃieɪtɪd ˈɡæs/', 'n.', '伴生氣（和原油一起產出的天然氣）'),
 ('coal seam', r'coal seams?', '/ˈkoʊl ˌsiːm/', 'n.', '煤層'),
 ('coalbed methane', r'coalbed methane', '/ˌkoʊlbed ˈmeθeɪn/', 'n.', '煤層氣'),
 ('cap rock', r'cap rock', '/ˈkæp ˌrɑːk/', 'n.', '蓋層（封住油氣的岩層）'),
 ('source rock', r'source rock', '/ˈsɔːrs ˌrɑːk/', 'n.', '源岩（生成油氣的岩層）'),
 ('groundwater', r'groundwater', '/ˈɡraʊndwɔːtər/', 'n.', '地下水'),
 ('horizontal well', r'horizontal(?:ly)? (?:well|drilling)|drilling horizontally', '/ˌhɔːrəˈzɑːntəl ˈwel/', 'n.', '水平井'),
 ('fracture', r'fractur(?:e|ed|es)\b', '/ˈfræktʃər/', 'v. / n.', '壓裂；裂縫'),
 ('hydraulic fracturing', r'hydraulic fracturing', '/haɪˈdrɔːlɪk ˈfræktʃərɪŋ/', 'n.', '水力壓裂'),
 ('rig', r'rigs?\b', '/rɪɡ/', 'n.', '鑽機'),
 ('casing', r'casing', '/ˈkeɪsɪŋ/', 'n.', '套管'),
 ('cement', r'cement(?:ed)?', '/sɪˈment/', 'v. / n.', '用水泥固定；水泥'),
 ('lateral', r'lateral', '/ˈlætərəl/', 'n.', '水平段（井在頁岩層裡橫走的部分）'),
 ('heel', r'heel', '/hiːl/', 'n.', '跟部（水平段的起點）'),
 ('toe', r'toe', '/toʊ/', 'n.', '趾部（水平段的末端）'),
 ('perforate', r'perforat(?:e|es|ed)\b', '/ˈpɜːrfəreɪt/', 'v.', '射孔（在套管上打孔）'),
 ('perforating gun', r'perforating gun', '/ˈpɜːrfəreɪtɪŋ ˌɡʌn/', 'n.', '射孔槍'),
 ('stage', r'stages?', '/steɪdʒ/', 'n.', '段（分段壓裂中的一段）', ['c1-origin', 'c1-well']),
 ('additive', r'additives?', '/ˈædətɪv/', 'n.', '添加劑'),
 ('wellhead', r'wellhead', '/ˈwelhed/', 'n.', '井口'),
 ('valve', r'valves?', '/vælv/', 'n.', '閥'),
 ('gathering line', r'gathering lines?', '/ˈɡæðərɪŋ ˌlaɪn/', 'n.', '集氣管線'),
 ('transmission pipeline', r'transmission pipelines?', '/trænsˈmɪʃən ˈpaɪplaɪn/', 'n.', '長途輸氣管線'),
 ('compressor station', r'compressor stations?|compressors?', '/kəmˈpresər ˌsteɪʃən/', 'n.', '壓縮站'),
 ('hydrogen sulfide', r'hydrogen sulfide', '/ˌhaɪdrədʒən ˈsʌlfaɪd/', 'n.', '硫化氫'),
 ('nitrogen', r'nitrogen', '/ˈnaɪtrədʒən/', 'n.', '氮氣'),
 ('LNG (liquefied natural gas)', r'LNG', '/ˌel en ˈdʒiː/', 'n.', '液化天然氣'),
 ('liquefaction', r'liquef\w*', '/ˌlɪkwɪˈfækʃən/', 'n.', '液化'),
 ('city gate', r'city gate', '/ˈsɪti ˌɡeɪt/', 'n.', '城市門站（長途管線把氣交給地方配氣公司的地點）'),
 ('mains', r'mains', '/meɪnz/', 'n.', '配氣幹管'),
 ('distribution', r'distribution', '/ˌdɪstrɪˈbjuːʃən/', 'n.', '配氣（把氣送到用戶）'),
 ('burner', r'burner', '/ˈbɜːrnər/', 'n.', '燃燒器；爐頭'),
 ('meter', r'meter(?:ed)?\b', '/ˈmiːtər/', 'v. / n.', '計量；計量表'),
 ('British thermal unit (Btu)', r'Btu\b|British thermal units?', '/ˌbrɪtɪʃ ˈθɜːrməl ˌjuːnɪt/', 'n.', '英熱單位'),
 ('MMBtu', r'MMBtu', '/ˌem em ˌbiː tiː ˈjuː/', 'n.', '百萬英熱單位'),
 ('therm', r'therm\b', '/θɜːrm/', 'n.', '撒姆（10 萬 Btu）'),
 ('Mcf', r'Mcf', '/ˌem siː ˈef/', 'n.', '千立方英尺'),
 ('Bcf', r'Bcf', '/ˌbiː siː ˈef/', 'n.', '十億立方英尺；Bcf/d 是每天十億立方英尺'),
 ('cubic foot', r'cubic f(?:oo|ee)t', '/ˈkjuːbɪk ˈfʊt/', 'n.', '立方英尺'),
 ('crude oil', r'crude oil', '/ˌkruːd ˈɔɪl/', 'n.', '原油'),
 ('weld', r'weld\w*', '/weld/', 'v.', '焊接'),
 ('carrier', r'carrier', '/ˈkæriər/', 'n.', '運輸船（LNG carrier 是液化天然氣船）'),
 ('Henry Hub', r'Henry Hub', '/ˈhenri ˌhʌb/', 'n.', '亨利樞紐（美國天然氣期貨的交割地）'),
 ('hub', r'hubs?\b', '/hʌb/', 'n.', '樞紐；交易中心', ['c1-henryhub', 'c2-associated', 'c6-basis']),
 ('junction', r'junction', '/ˈdʒʌŋkʃən/', 'n.', '交會點'),
 ('interstate', r'interstate', '/ˌɪntərˈsteɪt/', 'adj.', '跨州的'),
 ('intrastate', r'intrastate', '/ˌɪntrəˈsteɪt/', 'adj.', '州內的'),
 ('shipper', r'shippers?', '/ˈʃɪpər/', 'n.', '託運商（租用管線運氣的公司）'),
 ('delivery point', r'delivery point', '/dɪˈlɪvəri ˌpɔɪnt/', 'n.', '交割地點'),
 ('header', r'header', '/ˈhedər/', 'n.', '集管（多條管線匯接的主管）'),
 ('schematic', r'schematic', '/skiːˈmætɪk/', 'adj. / n.', '示意的；示意圖'),
 ('futures', r'futures', '/ˈfjuːtʃərz/', 'n.', '期貨'),
 ('NYMEX', r'NYMEX', '/ˈnaɪmeks/', 'n.', '紐約商業交易所'),
 ('basis', r'basis', '/ˈbeɪsɪs/', 'n.', '基差（當地價格減 Henry Hub 價格）'),
 ('benchmark', r'benchmark', '/ˈbentʃmɑːrk/', 'n.', '基準價格'),
 ('settlement', r'settlements?', '/ˈsetəlmənt/', 'n.', '結算；結算價'),
 ('delivery month', r'delivery month', '/dɪˈlɪvəri ˌmʌnθ/', 'n.', '交割月'),
 ('tick', r'tick', '/tɪk/', 'n.', '最小跳動單位'),
 ('last trading day', r'last trading day', '/ˌlæst ˈtreɪdɪŋ ˌdeɪ/', 'n.', '最後交易日'),
 ('roll', r'roll(?:s|ing|ed)?\b', '/roʊl/', 'v.', '轉倉（平掉快到期的合約、換到下一個月）'),
 ('spot price', r'spot(?: price)?', '/ˈspɑːt ˌpraɪs/', 'n.', '現貨價'),
 ('formation', r'formations?', '/fɔːrˈmeɪʃən/', 'n.', '地層'),
 ('Appalachia', r'Appalachia', '/ˌæpəˈleɪtʃə/', 'n.', '阿帕拉契地區'),
 ('Marcellus', r'Marcellus', '/mɑːrˈseləs/', 'n.', '馬塞勒斯頁岩'),
 ('Utica', r'Utica', '/ˈjuːtɪkə/', 'n.', '尤提卡頁岩'),
 ('Permian', r'Permian', '/ˈpɜːrmiən/', 'n.', '二疊紀盆地（西德州與新墨西哥州）'),
 ('Haynesville', r'Haynesville', '/ˈheɪnzvɪl/', 'n.', '海恩斯維爾頁岩'),
 ('Eagle Ford', r'Eagle Ford', '/ˈiːɡəl ˌfɔːrd/', 'n.', '鷹灘頁岩'),
 ('basin', r'basin', '/ˈbeɪsən/', 'n.', '盆地'),
 ('by-product', r'by-product', '/ˈbaɪ ˌprɑːdʌkt/', 'n.', '副產品'),
 ('geologic', r'geologic', '/ˌdʒiːəˈlɑːdʒɪk/', 'adj.', '地質的'),
 ('terminal', r'terminals?', '/ˈtɜːrmɪnəl/', 'n.', '（LNG）出口站；接收站'),
 ('Waha', r'Waha', '/ˈwɑːhɑː/', 'n.', '瓦哈（西德州的天然氣交易樞紐）'),
 ('rig count', r'rig count', '/ˈrɪɡ ˌkaʊnt/', 'n.', '鑽機數'),
 ('gas-directed', r'(?:gas|oil)-directed', '/ˈɡæs dəˌrektɪd/', 'adj.', '以天然氣為目標的（oil-directed 是以原油為目標的）'),
 ('ammonia', r'ammonia', '/əˈmoʊniə/', 'n.', '氨'),
 ('fertilizer', r'fertilizer', '/ˈfɜːrtəlaɪzər/', 'n.', '肥料'),
 ('degree day', r'degree days?', '/dɪˈɡriː ˌdeɪ/', 'n.', '度日'),
 ('heating degree day (HDD)', r'heating degree days?|HDD', '/ˈhiːtɪŋ dɪˈɡriː ˌdeɪ/', 'n.', '採暖度日'),
 ('cooling degree day (CDD)', r'cooling degree days?|CDD', '/ˈkuːlɪŋ dɪˈɡriː ˌdeɪ/', 'n.', '製冷度日'),
 ('weighted', r'weighted|weight by', '/ˈweɪtɪd/', 'adj.', '加權的'),
 ('withdrawal', r'withdraw\w*', '/wɪðˈdrɔːəl/', 'n.', '提取量（從儲氣庫抽出的氣）；withdraw /wɪðˈdrɔː/ v. 抽出'),
 ('injection', r'inject\w*', '/ɪnˈdʒekʃən/', 'n.', '注氣；inject /ɪnˈdʒekt/ v. 注入'),
 ('utility-scale', r'utility-scale', '/juːˈtɪləti ˌskeɪl/', 'adj.', '公用事業規模的（大型電廠）'),
 ('grid operator', r'grid operators?', '/ˈɡrɪd ˌɑːpəreɪtər/', 'n.', '電網調度機構'),
 ('coal-fired', r'coal-fired', '/ˈkoʊl ˌfaɪərd/', 'adj.', '燃煤的'),
 ('generation', r'generation', '/ˌdʒenəˈreɪʃən/', 'n.', '發電量'),
 ('switching', r'switching', '/ˈswɪtʃɪŋ/', 'n.', '燃料轉換（電廠在燃氣和燃煤之間切換）'),
 ('cargo', r'cargo(?:es)?', '/ˈkɑːrɡoʊ/', 'n.', '一船貨'),
 ('outage', r'outages?', '/ˈaʊtɪdʒ/', 'n.', '停機；停擺'),
 ('underground storage', r'underground storage', '/ˌʌndərɡraʊnd ˈstɔːrɪdʒ/', 'n.', '地下儲氣'),
 ('depleted field', r'depleted fields?', '/dɪˈpliːtɪd ˌfiːld/', 'n.', '枯竭油氣田'),
 ('reservoir', r'reservoirs?', '/ˈrezərvwɑːr/', 'n.', '儲層'),
 ('aquifer', r'aquifers?', '/ˈækwɪfər/', 'n.', '含水層'),
 ('porous', r'porous', '/ˈpɔːrəs/', 'adj.', '多孔的'),
 ('salt cavern', r'salt caverns?|caverns?', '/ˈsɔːlt ˌkævərn/', 'n.', '鹽穴'),
 ('deposit', r'deposits?', '/dɪˈpɑːzɪt/', 'n.', '礦床；沉積層'),
 ('cushion gas', r'cushion gas', '/ˈkʊʃən ˌɡæs/', 'n.', '墊底氣（留在儲氣庫裡維持壓力、不能抽出的氣）'),
 ('base gas', r'base gas', '/ˈbeɪs ˌɡæs/', 'n.', '基礎氣（墊底氣的別名）'),
 ('working gas', r'working gas', '/ˈwɜːrkɪŋ ˌɡæs/', 'n.', '工作氣（可以抽出來用的氣）'),
 ('deliverability', r'deliverability', '/dɪˌlɪvərəˈbɪləti/', 'n.', '供氣能力'),
 ('Lower 48', r'Lower 48', '/ˌloʊər ˌfɔːrti ˈeɪt/', 'n.', '美國本土 48 州'),
 ('net', r'net (?:withdrawal|change|long|short|futures)', '/net/', 'adj.', '淨的'),
 ('survey', r'surveys?', '/ˈsɜːrveɪ/', 'n.', '調查'),
 ('five-year average', r'five-year average|5-year average|5-yr avg', '/ˈfaɪv jɪr ˈævərɪdʒ/', 'n.', '五年平均'),
 ('surplus', r'surplus', '/ˈsɜːrpləs/', 'n.', '盈餘（高於平均）'),
 ('deficit', r'deficit', '/ˈdefɪsɪt/', 'n.', '不足（低於平均）'),
 ('correlation', r'correlation', '/ˌkɔːrəˈleɪʃən/', 'n.', '相關係數'),
 ('refill', r'refill\w*', '/ˌriːˈfɪl/', 'v. / n.', '回補'),
 ('futures curve', r'futures curve|the curve', '/ˈfjuːtʃərz ˌkɜːrv/', 'n.', '期貨曲線'),
 ('premium', r'premium', '/ˈpriːmiəm/', 'n.', '溢價', None, ['c9-ways']),
 ('premium', r'premium', '/ˈpriːmiəm/', 'n.', '權利金（買選擇權付的錢）', ['c9-ways']),
 ('spread', r'spreads?', '/spred/', 'n.', '價差', None, ['c7-daily-svg']),
 ('calendar spread', r'calendar spread', '/ˈkæləndər ˌspred/', 'n.', '跨月價差'),
 ('widowmaker', r'widowmaker', '/ˈwɪdoʊmeɪkər/', 'n.', '寡婦製造者（3 月減 4 月價差的外號）'),
 ('expiry', r'expir\w*', '/ɪkˈspaɪəri/', 'n.', '到期；expire /ɪkˈspaɪər/ v. 到期'),
 ('long', r'longs?\b', '/lɔːŋ/', 'n. / adj.', '多頭；做多', ['c5-carry-svg', 'c5-roll', 'c9-ways', 'c9-players', 'c9-cot']),
 ('short', r'shorts?\b', '/ʃɔːrt/', 'n. / adj.', '空頭；做空', ['c5-carry-svg', 'c5-hj', 'c5-roll', 'c9-ways', 'c9-players', 'c9-cot']),
 ('leg', r'legs?\b', '/leɡ/', 'n.', '（價差交易的）一邊', ['c5-carry-svg']),
 ('gross', r'gross', '/ɡroʊs/', 'adj.', '毛的（還沒扣成本）'),
 ('interest', r'interest', '/ˈɪntrəst/', 'n.', '利息', ['c5-carry', 'c5-carry-svg']),
 ('volatility', r'volatility', '/ˌvɑːləˈtɪləti/', 'n.', '波動率'),
 ('volatile', r'volatile', '/ˈvɑːlətəl/', 'adj.', '波動大的'),
 ('annualized', r'annualized', '/ˈænjuəlaɪzd/', 'adj.', '年化的'),
 ('front month', r'front month|front-month', '/ˌfrʌnt ˈmʌnθ/', 'n.', '近月合約'),
 ('Samuelson effect', r'Samuelson effect', '/ˈsæmjuəlsən ɪˌfekt/', 'n.', '薩繆爾森效應（越近的月份波動越大）'),
 ('anchor', r'anchor\w*', '/ˈæŋkər/', 'v.', '錨定；固定住'),
 ('position', r'positions?', '/pəˈzɪʃən/', 'n.', '部位', ['c5-roll', 'c8-amaranth', 'c9-players', 'c9-cot', 'c9-week', 'c9-end']),
 ('positioning', r'positioning', '/pəˈzɪʃənɪŋ/', 'n.', '市場部位的分布'),
 ('physical', r'physical', '/ˈfɪzɪkəl/', 'adj.', '實物的（真的買賣天然氣，不是只做期貨）'),
 ('bidweek', r'bidweek', '/ˈbɪdwiːk/', 'n.', '投標週（月底敲定下個月實物交易的幾天）'),
 ('business day', r'business days?', '/ˈbɪznəs ˌdeɪ/', 'n.', '營業日'),
 ('index', r'index', '/ˈɪndeks/', 'n. / v.', '指數；掛鉤（index to 是以某價格為計價基準）'),
 ('TTF', r'TTF', '/ˌtiː tiː ˈef/', 'n.', '荷蘭天然氣交易中心（歐洲基準價格）'),
 ('fixed fee', r'fixed (?:liquefaction )?fee', '/ˌfɪkst ˈfiː/', 'n.', '固定費'),
 ('variable cost', r'variable cost', '/ˈveriəbəl ˈkɔːst/', 'n.', '變動成本'),
 ('margin', r'margin', '/ˈmɑːrdʒɪn/', 'n.', '利潤空間'),
 ('capacity', r'capacity', '/kəˈpæsəti/', 'n.', '產能；容量'),
 ('jetty', r'jetty', '/ˈdʒeti/', 'n.', '碼頭'),
 ('disruption', r'disruptions?', '/dɪsˈrʌpʃən/', 'n.', '中斷'),
 ('Strait of Hormuz', r'Strait of Hormuz', '/ˌstreɪt əv hɔːrˈmuːz/', 'n.', '荷莫茲海峽'),
 ('Ras Laffan', r'Ras Laffan', '/ˌrɑːs ləˈfɑːn/', 'n.', '拉斯拉凡（卡達的 LNG 基地）'),
 ('Persian Gulf', r'Persian Gulf', '/ˌpɜːrʒən ˈɡʌlf/', 'n.', '波斯灣'),
 ('NOAA', r'NOAA', '/ˈnoʊə/', 'n.', '美國國家海洋暨大氣總署'),
 ('Global Forecast System (GFS)', r'Global Forecast System|GFS', '/ˌdʒiː ef ˈes/', 'n.', '全球預報系統（美國的天氣模式）'),
 ('Climate Prediction Center', r'Climate Prediction Center', '/ˈklaɪmət prɪˈdɪkʃən ˌsentər/', 'n.', '氣候預測中心'),
 ('outlook', r'outlooks?', '/ˈaʊtlʊk/', 'n.', '展望（較長期的預報）'),
 ('model run', r'model runs?', '/ˈmɑːdəl ˌrʌn/', 'n.', '模式的一次運算（一次新的預報）'),
 ('returns', r'returns', '/rɪˈtɜːrnz/', 'n.', '報酬率'),
 ('option', r'options?', '/ˈɑːpʃən/', 'n.', '選擇權'),
 ('imply', r'impl(?:y|ies|ied)', '/ɪmˈplaɪ/', 'v.', '隱含（implied volatility 是隱含波動率）'),
 ('standard deviation (σ)', r'standard deviation', '/ˈstændərd ˌdiːviˈeɪʃən/', 'n.', '標準差'),
 ('bell curve', r'bell curve|bell\b', '/ˈbel ˌkɜːrv/', 'n.', '鐘形曲線（常態分布）'),
 ('variance', r'variances?', '/ˈveriəns/', 'n.', '變異數'),
 ('tail', r'tails?\b', '/teɪl/', 'n.', '尾部（fat tails 是肥尾）'),
 ('skewness', r'skewness', '/ˈskjuːnəs/', 'n.', '偏態'),
 ('option seller', r'option sellers?|sellers', '/ˈɑːpʃən ˌselər/', 'n.', '選擇權賣方'),
 ('hedge fund', r'hedge fund', '/ˈhedʒ ˌfʌnd/', 'n.', '避險基金'),
 ('ICE', r'ICE\b', '/aɪs/', 'n.', '洲際交易所'),
 ('squeeze', r'squeeze', '/skwiːz/', 'n.', '軋空（空頭被迫回補，價格急漲）'),
 ('call option', r'call options?|\bcall\b', '/ˈkɔːl ˌɑːpʃən/', 'n.', '買權', ['c8-2018', 'c9-ways']),
 ('catastrophic', r'catastrophic', '/ˌkætəˈstrɑːfɪk/', 'adj.', '災難性的'),
 ('freeze-off', r'freeze-offs?', '/ˈfriːz ˌɔːf/', 'n.', '井口凍結停產'),
 ('nominal', r'nominal', '/ˈnɑːmɪnəl/', 'adj.', '名目的（沒有扣除通膨）'),
 ('outright', r'outright', '/ˈaʊtraɪt/', 'adj.', '單邊的（直接買或賣，不是價差）'),
 ('CFTC', r'CFTC', '/ˌsiː ef tiː ˈsiː/', 'n.', '美國商品期貨交易委員會'),
 ('hedge', r'hedge(?! fund)', '/hedʒ/', 'v.', '避險'),
 ('swap dealer', r'swap dealers?', '/ˈswɑːp ˌdiːlər/', 'n.', '交換交易商（多半是銀行）'),
 ('swap', r'swaps\b', '/swɑːp/', 'n.', '交換合約'),
 ('managed money', r'managed money', '/ˌmænɪdʒd ˈmʌni/', 'n.', '管理資金（基金類的交易者）'),
 ('trading advisor', r'trading advisors?', '/ˈtreɪdɪŋ ədˌvaɪzər/', 'n.', '交易顧問（CTA）'),
 ('commodity pool', r'commodity pools?', '/kəˈmɑːdəti ˌpuːl/', 'n.', '商品投資池'),
 ('reportable', r'reportables?', '/rɪˈpɔːrtəbəl/', 'n.', '須申報部位的大戶'),
 ('merchant', r'merchants?', '/ˈmɜːrtʃənt/', 'n.', '貿易商'),
 ('processor', r'processors', '/ˈprɑːsesər/', 'n.', '加工商（處理廠業者）'),
 ('Commitments of Traders (COT)', r'Commitments of Traders', '/kəˈmɪtmənts əv ˈtreɪdərz/', 'n.', '交易者持倉報告'),
 ('disaggregated', r'Disaggregated', '/dɪsˈæɡrɪɡeɪtɪd/', 'adj.', '細分的（把交易者分成更細的類別）'),
 ('feedgas', r'feedgas', '/ˈfiːdɡæs/', 'n.', '進料氣（送進 LNG 廠的天然氣）'),
]
OVR = {('c1-henryhub', 'settlement'): ('/ˈsetəlmənt/', 'n.', '聚落；小村莊')}


def visible(h):
    h = re.sub(r'<aside.*?</aside>', '', h, flags=re.S)
    h = re.sub(r'<svg.*?</svg>', '', h, flags=re.S)
    h = re.sub(r'class="foot"><p>[^<]*', 'class="foot"><p>', h)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', h))
    return re.sub(r'\s+', ' ', t)


def terms(sid, text):
    hits = []
    for e in G:
        d, rx, ipa, pos, zh = e[:5]
        only = e[5] if len(e) > 5 else None
        skip = e[6] if len(e) > 6 else None
        if only and sid not in only: continue
        if skip and sid in skip: continue
        flags = 0 if rx in ('ICE\\b', 'LNG', 'TTF', 'GFS') else re.I
        m = re.search(r'(?<![\w-])(?:' + rx + r')', text, flags)
        if m:
            ipa, pos, zh = OVR.get((sid, d), (ipa, pos, zh))
            hits.append((m.start(), d, ipa, pos, zh))
    hits.sort()
    seen, out = set(), []
    for _, d, ipa, pos, zh in hits:
        if d in seen: continue
        seen.add(d); out.append(f'{d}  {ipa}  {pos}  {zh}')
    return out


def main():
    order = json.load(open(f'{ROOT}/deck.json'))['order']
    bk = json.load(open(BK)) if os.path.exists(BK) else {}
    for sid in order:
        p = f'{ROOT}/slides/{sid}.html'
        h = open(p).read()
        m = re.search(r'<aside>(.*?)</aside>', h, flags=re.S)
        if m and sid not in bk and not m.group(1).startswith('專有名詞'):
            bk[sid] = m.group(1)
        lines = terms(sid, visible(h))
        note = '專有名詞<br>' + '<br>'.join(html.escape(x, quote=False) for x in lines) if lines else ''
        new = f'<aside>{note}</aside>' if note else ''
        if m:
            h = h[:m.start()] + new + h[m.end():]
        elif new:
            h = h.replace('</section>', new + '</section>')
        assert len(note) < 4000, sid
        open(p, 'w').write(h)
    json.dump(bk, open(BK, 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
