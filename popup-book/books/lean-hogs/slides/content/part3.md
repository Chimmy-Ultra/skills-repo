## 第 7 章　合約和指數
本章要回答：瘦肉豬期貨是現金結算，最後結算到哪一個價格？

### 瘦肉豬期貨的合約規格
內文：瘦肉豬（Lean Hogs）期貨交易瘦肉價值的豬隻屠體，在 CME Globex 電子平台的代號是 HE。每口為 40,000 磅（大約 18 公噸）並以每磅美分報價，最小跳動每磅 0.00025 美元等於每口 10 美元。因為每口有 40,000 磅，所以價格每變動 1 美分，一口價值就變動 400 美元。合約月份為 2 月、4 月、5 月、6 月、7 月、8 月、10 月與 12 月，在該月第 10 個營業日中午 12:00 結束交易。現金結算（cash settlement）是到期以現金結清價差的方式，未平倉合約依最後 2 天期間的 CME 瘦肉豬指數結算。
圖：一張合約規格卡，列出代號 HE、每口 40,000 磅、報價單位每磅美分、最小跳動每磅 0.00025 美元（每口 10 美元）、價格每變動 1 美分每口變動 400 美元、現金結算。規格卡下面畫一排 12 個月份的格子，把 2 月、4 月、5 月、6 月、7 月、8 月、10 月、12 月這 8 個合約月份標上顏色。
術語：
- Lean Hogs｜/ˌliːn ˈhɑːɡz/｜名詞片語｜瘦肉豬
- cash settlement｜/ˈkæʃ ˌset.əl.mənt/｜名詞片語｜現金結算
來源：
- https://www.ams.usda.gov/sites/default/files/media/AnneKrema_CMELeanHogOverview.pdf｜"Contract Unit 40,000 pounds (~18 MT)"；"U.S. Cents per pound"；"$.00025 per pound ($10 per contract)"｜2021（CME Group 在 USDA AMS 的簡報）
- https://www.ams.usda.gov/sites/default/files/media/AnneKrema_CMELeanHogOverview.pdf｜"2 Monthly contracts of Feb, Apr, May, Jun, Jul, Aug, Oct, Dec"；"10th business day of the contract month, 12:00 p.m."｜2021
- https://www.cmegroup.com/markets/agriculture/livestock/lean-hogs.contractSpecs.html｜"CME Globex: HE"｜CME Group 現行合約規格
- https://www.cmegroup.com/content/dam/cmegroup/rulebook/CME/II/150/152/152.pdf｜"The unit of trading shall be 40,000 pounds of lean value hog carcasses."；"All contracts open as of the termination of trading shall be cash settled based upon the CME Lean Hog Index® for the two–day period ending on the day on which trading terminates."｜CME 規則手冊第 152 章

### 屠體重、瘦肉與合約改制
內文：屠體重（carcass weight）是豬屠宰後的軀幹重量，改制時按 0.74 的標準屠宰率換算，例如期貨每百磅 60 美元乘以 0.74，等於每百磅活體重 44.40 美元。瘦肉（lean）指屠體的瘦肉含量，合約以瘦肉率 51% 到 52% 的屠體為基準。這個合約的前身是活豬期貨，採用到期交付活豬的實物交割（physical delivery），賣方要把豬送到奧馬哈等地的牲畜場，實物交割的最後一個到期月份是 1996 年 12 月。因為屠宰並分切的肉品加工廠（packer）已經改用屠體的瘦肉含量來計價，所以合約改成以屠體計價的瘦肉豬合約，並從 1997 年 2 月到期的合約開始改用現金結算。
圖：一張示意圖，左邊是一頭活豬，右邊是屠體，中間的箭頭標出標準屠宰率 0.74。下面用兩根長條對照同一個價格的兩種寫法：瘦肉豬期貨每百磅屠體重 60 美元，換算成每百磅活體重是 44.40 美元。可以搭配 img/ch7-cuts 這張豬隻部位插畫。
術語：
- carcass weight｜/ˈkɑːr.kəs weɪt/｜名詞片語｜屠體重
- lean｜/liːn/｜名詞｜瘦肉
- physical delivery｜/ˌfɪz.ɪ.kəl dɪˈlɪv.ər.i/｜名詞片語｜實物交割
- packer｜/ˈpæk.ər/｜名詞｜肉品加工廠
來源：
- https://www.ansc.purdue.edu/swine/swineday/sday98/2.pdf｜"conversion was made to a lean hog contract using the standard yield of .74. For example, a lean hog futures at $60 * .74 equals $44.40 per live hundredweight. The lean contract is based upon a 51% to 52% lean carcass."｜1998（普渡大學 Swine Day 報告）
- https://www.ams.usda.gov/sites/default/files/media/AnneKrema_CMELeanHogOverview.pdf｜"Physical delivery (last expiration in December 1996)"；"Stockyard delivery at par in Peoria, Omaha, Sioux City, Sioux Falls"；"Cash settlement (first expiration in February 1997)"｜2021
- https://econwpa.ub.uni-muenchen.de/econ-wp/fin/papers/9609/9609003.html｜"the industry has developed carcass-based pricing systems in which the price paid for hogs is a function of lean meat content and not gross live weight."；"while both contracts have 40,000 pound trading units, the lean hog contract represents lean (carcass-based) hogs."｜1996-08（伊利諾大學 OFOR 論文 96-03）

### CME 瘦肉豬指數的算法
內文：CME 瘦肉豬指數（CME Lean Hog Index）是結算用的現貨價格指標，取自 USDA 農業行銷局的 LM_HG201 日報。樣本為肉品加工廠向生產者買進的閹公豬和女豬，含議價（negotiated）、依豬隻或豬肉市場公式計價（swine or pork market formula）及議定公式（negotiated formula）三種方式。每一類先用頭數乘以平均屠體重，得到當天的總重量，再乘以平均淨價，得到當天的總價值。把連續 2 天的總價值加起來，除以這 2 天的總重量，就是指數。在 2026 年 11 月 27 日的日報裡，議價成交只占生產者賣出頭數的大約 1%，但是因為很多公式的基準價來自議價成交，所以議價交易仍然重要。
圖：左邊是一張算式流程圖：每一種成交方式的「頭數 × 平均屠體重」是總重量，再乘以平均淨價是總價值；連續 2 天的總價值相加，除以連續 2 天的總重量，得到指數。右邊是一張小的橫向長條圖，畫 2026 年 11 月 27 日 LM_HG201 日報裡生產者賣出的豬：總數 240,769 頭、依豬隻或豬肉市場公式計價 130,761 頭、議價成交 2,536 頭。
術語：
- CME Lean Hog Index｜/ˌsiː.emˈiː ˌliːn ˈhɑːɡ ˈɪn.deks/｜名詞片語｜CME 瘦肉豬指數
- negotiated｜/nɪˈɡoʊ.ʃi.eɪ.tɪd/｜形容詞｜議價
- swine or pork market formula｜/swaɪn ɔːr pɔːrk ˈmɑːr.kɪt ˈfɔːr.mjə.lə/｜名詞片語｜依豬隻或豬肉市場公式計價
- negotiated formula｜/nɪˈɡoʊ.ʃi.eɪ.tɪd ˈfɔːr.mjə.lə/｜名詞片語｜議定公式
來源：
- https://www.cmegroup.com/notices/ser/2016/09/SER-7740.pdf｜"The sample consists of all producer-sold negotiated, and swine or pork market formula and negotiated formula barrows and gilts purchased on a lean value direct basis by packers for which the head count, average net price and average carcass weight are reported in the “National Daily Direct Hog Prior Day Report-Slaughtered Swine” released by the USDA."｜2016-09（CME 公告 SER-7740）
- https://www.ams.usda.gov/sites/default/files/media/AnneKrema_CMELeanHogOverview.pdf｜"Weighted by Head Count and Average Carcass Weight"；"Averaged over 2 days"；"CME Lean Hog Index = Sum of Daily Total Value from the last 2 days ÷ Sum of Daily Total Weight from the last 2 days"｜2021
- https://www.cmegroup.com/openmarkets/commodities/2020/export-demand-has-fast-tracked-the-evolution-of-pork-markets.html｜"the Lean Hog Index is now almost entirely comprised of Formula trade. Negotiated hog trade is still important, however, because negotiated transactions provide the base price for much of the Formula trades."｜2020
- https://s3.amazonaws.com/barchart-news-store-prod/external_links/USDA/20261127-lsddhps.pdf｜"Producer Sold: NEG | OMF | SPMF | OPA | Total；Head Count 2,536 | 25,101 | 130,761 | 81,259 | 240,769"｜2026-11-27（USDA AMS《National Daily Hog and Pork Summary》）

## 第 8 章　報告
本章要回答：《生豬存欄報告》、每天的屠宰量和豬肉批發價，各自透露什麼？

### 《生豬存欄報告》的結構與讀法
內文：《生豬存欄報告》（Hogs and Pigs report）由 USDA 國家農業統計局一年發布 4 次，統計各類存欄、體重分組、分娩頭數與分娩意向。2026 年 9 月 1 日全美存欄 7,430 萬頭、比前一年少 2%，分為種豬 587 萬頭與待上市的肉豬（market hog）6,840 萬頭。報告將肉豬依體重分組，因為體重顯示豬離養成可宰還有多久，所以能判斷近期的屠宰供給。分娩意向則透露遠期供給，例如養豬戶打算在 2026 年 12 月到 2027 年 2 月讓 280 萬頭母豬分娩，比前一年同期多 2%。
圖：畫一張直條圖呈現 2026 年 9 月 1 日全美肉豬依體重分組的頭數，橫軸為體重組別（未滿 50 磅、50 到 119 磅、120 到 179 磅、180 磅以上），縱軸為肉豬存欄頭數（千頭），依序繪出 21,866、19,976、14,142 與 12,443 千頭。
術語：
- Hogs and Pigs report｜/hɑːɡz ænd pɪɡz rɪˈpɔːrt/｜名詞片語｜生豬存欄報告
- market hog｜/ˈmɑːr.kɪt hɑːɡ/｜名詞片語｜肉豬
來源：
- https://esmis.nal.usda.gov/publication/hogs-and-pigs｜"This full-text report, issued four times yearly, presents data on the U.S. pig crop for 16 major states and the U.S., including inventory number by class, weight group, farrowings, and farrowing intentions."｜USDA 出版品說明
- https://esmis.nal.usda.gov/sites/default/release-files/796073/hgpg0926.txt｜"United States inventory of all hogs and pigs on September 1, 2026 was 74.3 million head. This was down 2 percent from September 1, 2025"；"Breeding inventory, at 5.87 million head, was down 1 percent from last year"；"Market hog inventory, at 68.4 million head, was down 2 percent from last year"｜2026-09-24
- https://esmis.nal.usda.gov/sites/default/release-files/796073/hgpg0926.txt｜"United States hog producers intend to have 2.85 million sows farrow during the September-November 2026 quarter, down 2 percent from the actual farrowings during the same period one year earlier"；"Intended farrowings for December 2026-February 2027, at 2.80 million sows, are up 2 percent from the same period one year earlier"｜2026-09-24
- https://esmis.nal.usda.gov/sites/default/release-files/796073/hgpg0926.txt｜"Under 50 pounds 21,866；50-119 pounds 19,976；120-179 pounds 14,142；180 pounds and over 12,443"｜2026-09-24
- https://www.cmegroup.com/education/events/econoday/675942｜"The report includes weight breakdowns, which is helpful in determining the how close hogs are to finishing and ready for slaughter."｜CME Group 經濟行事曆說明

### 每日屠宰量與豬肉分切價值
內文：USDA 農業行銷局每天公布聯邦檢驗下的估計屠宰頭數，例如 2026 年 11 月 16 日至 20 日週一到週五每天屠宰 476,000 到 499,000 頭，週六屠宰 147,000 頭。豬肉分切價值（pork cutout）登在 LM_PK602 日報，用分切肉均價與平均得率估出 215 磅、瘦肉率 55% 到 56% 標準屠體的價值。六個主要部位中，以里肌占 25.17%、後腿占 24.59% 與腹脇占 16.28% 比重最高。每座屠宰廠都會算自己的分切價值，因為這個數字代表一頭豬分切之後能賣多少錢，所以它是工廠願意付多少錢買豬最重要的決定因素。
圖：畫一張水平長條圖呈現六個主要部位占標準豬隻屠體的比例，縱軸為分切部位（里肌、後腿、腹脇、前腿下段、肩胛、肋排），橫軸為占屠體比例（%），依序繪出 25.17%、24.59%、16.28%、11.37%、10.16% 與 4.81%。
術語：
- pork cutout｜/pɔːrk ˈkʌt.aʊt/｜名詞片語｜豬肉分切價值
來源：
- https://s3.amazonaws.com/barchart-news-store-prod/external_links/USDA/20261123-lswwklyblue.pdf｜"WEEKLY LIVESTOCK SLAUGHTER UNDER FEDERAL INSPECTION … HOGS … MONDAY (Est) 11/16 486,000；TUESDAY 499,000；WEDNESDAY 495,000；THURSDAY 487,000；FRIDAY 476,000；SATURDAY 147,000"｜2026-11-21 當週（USDA AMS《Weekly National Carlot Meat Report》）
- https://www.ams.usda.gov/sites/default/files/media/LMRPorkCutoutHandout.pdf｜"USDA's Estimated Pork Carcass Cutout (PCC) is the estimated value of a standardized pork carcass … based upon industry-average cut yields and average market prices of sub-primal pork cuts."；"currently 55-56% lean, 215 pounds"｜2026-01（USDA AMS《User's Guide to USDA's Pork Carcass Cutout》）
- https://www.ams.usda.gov/sites/default/files/media/LMRPorkCutoutHandout.pdf｜"Loin 25.17%；Butt 10.16%；Picnic 11.37%；Sparerib 4.81%；Ham 24.59%；Belly 16.28%"｜2026-01
- https://www.ams.usda.gov/sites/default/files/media/LMRPorkCutoutHandout.pdf｜"A plant's cutout value is confidential, proprietary information and is the single most important determinant of the price the plant will pay for hogs."｜2026-01
- https://www.ams.usda.gov/sites/default/files/media/LMRPorkCutoutHandout.pdf｜"as it appears in USDA's National Daily Pork Report (LM_PK602)"｜2026-01

### 《冷藏庫存報告》與部位季節性
內文：《冷藏庫存報告》（Cold Storage report）由 USDA 國家農業統計局每月發布，統計美國冷凍庫裡的肉品存量，例如 2026 年 10 月 31 日的豬肉庫存是 4.061 億磅，比前一年多 8%，比 9 月底少 5%。每逢秋天和冬末，豬肉常常是淨流入冷凍庫。因為聖誕節和復活節前火腿需求強，所以做火腿用的冷凍後腿庫存從 2025 年 12 月底的 6,730 萬磅增加到 2026 年 8 月底的 1.61 億磅，10 月底再降到 1.283 億磅。做培根用的冷凍腹脇肉庫存則從 2026 年 7 月底的 3,640 萬磅降到 9 月底的 1,970 萬磅，10 月底是 2,090 萬磅。
圖：畫一張分組直條圖對照兩種主要部位的月底冷凍庫存變化，橫軸為統計時間（2025 年 12 月底、2026 年 7 月底、8 月底、9 月底、10 月底），縱軸為月底庫存量（百萬磅），分別繪出冷凍後腿（67.3、156.0、161.0、160.6、128.3）與冷凍腹脇肉（36.9、36.4、23.7、19.7、20.9）。
術語：
- Cold Storage report｜/koʊld ˈstɔːr.ɪdʒ rɪˈpɔːrt/｜名詞片語｜冷藏庫存報告
來源：
- https://brownfieldagnews.com/news/demand-the-difference-in-cold-storage-update/｜"pork rising 8% to 406.106 million pounds"｜2026-11（引用 USDA NASS《Cold Storage》）
- https://www.extension.iastate.edu/AGDm/livestock/html/b2-14.html｜"There is often net movement of pork into cold storage during the fall and late winter"；"Demand for hams, for example, tends to be strong prior to the Christmas and Easter holidays"｜2020-02
- https://esmis.nal.usda.gov/sites/default/release-files/795741/cost0126.pdf｜"Total hams … 67,264"｜2026-01
- https://www.nass.usda.gov/Publications/Todays_Reports/reports/cost0926.pdf｜"Total hams … 156,041 | 161,041"｜2026-09
- https://www.nationalhogfarmer.com/market-news/red-meat-inventory-up-3-from-2025｜"ham 160.6 million pounds"｜2026-10-23
- https://meatingplace.com/frozen-pork-beef-inventories-rise-as-poultry-stocks-decline/｜"Frozen ham inventories increased 26% year over year to 128.3 million pounds, despite declining 20% from September."｜2026-11
- https://esmis.nal.usda.gov/sites/default/release-files/795741/cost0126.pdf｜"Bellies … 36,896"｜2026-01
- https://www.nass.usda.gov/Publications/Todays_Reports/reports/cost0926.pdf｜"Bellies … 36,380 | 23,684"｜2026-09
- https://www.nationalhogfarmer.com/market-news/red-meat-inventory-up-3-from-2025｜"19.7 million pounds of pork bellies were in stock"｜2026-10-23
- https://meatingplace.com/frozen-pork-beef-inventories-rise-as-poultry-stocks-decline/｜"Pork belly inventories reached 20.9 million pounds"｜2026-11

## 第 9 章　養豬利潤
本章要回答：豬價減掉玉米和豆粕的成本以後，這個利潤怎麼決定養豬戶要擴產還是縮產？

### 豬玉米比的算法與限制
內文：豬玉米比（hog-corn ratio）是價值等於 100 磅活豬的玉米英斗數，算法為每百磅活豬價格除以每英斗玉米價格。舉例來說，如果活豬每百磅 60 美元、玉米每英斗 4 美元，算出的豬玉米比就是 15。當豬玉米比高於平均時，養豬戶傾向讓更多母豬配種並生產更多的豬。不過因為這個比率只反映玉米這一項投入的價格，沒有反映其他投入的價格變化，所以無法單獨代表完整的養豬利潤。
圖：畫一張堆疊直條圖說明豬玉米比等於 15 的等值關係，橫軸為比較項目（100 磅活豬、等值的玉米總量），縱軸為市場價值（美元），左側繪出單一長條標示 100 磅活豬價值 60 美元，右側將每英斗 4 美元的玉米堆疊 15 格至 60 美元。
術語：
- hog-corn ratio｜/ˌhɑːɡ ˈkɔːrn ˈreɪ.ʃi.oʊ/｜名詞片語｜豬玉米比
來源：
- https://swine.extension.org/?p=792｜"the number of bushels of corn that it takes to equal the value of 100 pounds of live hog. Specifically, it is the price of hogs ($ per cwt.) divided by the price of corn ($ per bushel)."｜Pork Information Gateway《Understanding Hog Production and Price Cycles》
- https://swine.extension.org/?p=792｜"When the hog-corn ratio is higher than average, producers tend to respond by breeding more sows and producing more hogs."｜Pork Information Gateway《Understanding Hog Production and Price Cycles》
- https://swine.extension.org/?p=792｜"Since the ratio reflects only the price of one input (corn), it fails to reflect the price changes in other inputs"｜Pork Information Gateway《Understanding Hog Production and Price Cycles》

### 愛荷華州立大學的養豬報酬估計
內文：一貫作業（farrow-to-finish）是從母豬分娩一路養到肉豬出售的模式，愛荷華州立大學每月以 270 磅肉豬估算報酬，作為獲利趨勢的基準。2026 年 1 至 10 月每頭總成本為 166.68 到 176.76 美元，其中飼料成本為 84.14 到 93.01 美元，約占總成本一半。損益兩平價格（breakeven price）是打平成本所需的售價，7 月每百磅屠體售價達 96.27 美元，使每頭含糞肥收入獲利 27.21 美元。10 月因為損益兩平價格升至 87.29 美元、售價跌到 73.45 美元，所以每頭轉為虧損 21.88 美元。
圖：畫一張直條圖呈現 2026 年 1 月到 10 月愛荷華州立大學估算的一貫作業每頭豬損益（含糞肥收入），橫軸為出售月份（1 月至 10 月），縱軸為每頭損益（美元），依序繪出 7.56、15.95、21.76、21.24、21.00、20.79、27.21、20.63、1.71 與 −21.88 美元。
術語：
- farrow-to-finish｜/ˌfær.oʊ.təˈfɪn.ɪʃ/｜形容詞｜一貫作業
- breakeven price｜/ˈbreɪkˌiː.vən praɪs/｜名詞片語｜損益兩平價格
來源：
- https://estimatedreturns.econ.iastate.edu/files/inline-files/farrow_to_finish_pdf.pdf｜"Total, $/hd 84.14 … 93.01"；"Total Costs, $/hd 166.68 167.66 169.64 171.02 173.01 175.60 175.44 176.37 175.70 176.76"｜2026 年 1 月到 10 月
- https://estimatedreturns.econ.iastate.edu/files/inline-files/farrow_to_finish_pdf.pdf｜"Breakeven price, $/carcass cwt 82.31 82.80 83.77 84.45 85.44 86.71 86.64 87.10 86.77 87.29"；"Selling price, $/carcass cwt 82.95 87.55 91.07 90.91 91.74 93.06 96.27 94.03 84.85 73.45"｜2026 年 1 月到 10 月
- https://estimatedreturns.econ.iastate.edu/files/inline-files/farrow_to_finish_pdf.pdf｜"Total profit (loss), $/hd 7.56 15.95 21.76 21.24 21.00 20.79 27.21 20.63 1.71 -21.88"｜2026 年 1 月到 10 月
- https://www.ers.usda.gov/media/29753/ldp-m-388.pdf｜"from April 2024 to August 2026, farrow to finish hog operations represented by the Iowa farrow-to-finish model have been profitable."；"provides a benchmark for profitability trends, but it does not represent any one operation, system, or firm."｜2026-10（USDA ERS，LDP-M-388）

### 從養豬利潤到擴產與縮產決策
內文：1998 至 2024 共 27 年間，養豬產值每年都高於日常營運成本（operating costs），19 年高於營運加持有成本，僅 13 年高於全部成本。擴張通常會持續到供給變多、價格跌到多數養豬戶無利可圖為止，這時一部分養豬戶會減產或退出。因為他們淘汰母豬、少留女豬，所以屠宰量會暫時增加。愛荷華州立大學的模型雖然從 2024 年 4 月到 2026 年 8 月連續獲利，2026 年 9 月 1 日的種豬存欄仍然比前一年少 1%。USDA 經濟研究局列出可能限制擴張的因素，包括利率的不確定性、政策風險，以及從加拿大進口豬隻來肥育的成本相對較低。
圖：畫一張直條圖呈現 1998 到 2024 年共 27 年間養豬產值高於各層成本標準的年數，橫軸為成本範圍（營運成本、營運成本加持有成本、全部成本），縱軸為達標年數（年），依序繪出 27 年、19 年與 13 年。
術語：
- operating costs｜/ˈɑː.pə.reɪ.tɪŋ kɔːsts/｜名詞片語｜營運成本
來源：
- https://ers.usda.gov/media/29248/err-361-report-summary.pdf｜"During the 27 years from 1998 to 2024, the gross value of production associated with 100 pounds of hog weight gain exceeded operating costs in all years, operating and ownership costs in 19 years, and total costs in 13 years."｜2026-06（USDA ERS 報告 ERR-361）
- https://swine.extension.org/?p=792｜"Expansion typically continues until larger supplies cause prices to drop to unprofitable levels for most producers. Some producers respond by either cutting back on their production or by leaving the hog business. Liquidation of sows and smaller gilt retention add to slaughter supplies as the expansion phase of the cycle ends."｜Pork Information Gateway
- https://www.ers.usda.gov/media/29753/ldp-m-388.pdf｜"from April 2024 to August 2026, farrow to finish hog operations represented by the Iowa farrow-to-finish model have been profitable."；"provides a benchmark for profitability trends, but it does not represent any one operation, system, or firm."｜2026-10（USDA ERS，LDP-M-388）
- https://esmis.nal.usda.gov/sites/default/release-files/796073/hgpg0926.txt｜"Breeding inventory, at 5.87 million head, was down 1 percent from last year"｜2026-09-24
- https://www.ers.usda.gov/media/29753/ldp-m-388.pdf｜"Factors that could limit industry expansion include, and are not limited to, interest rate uncertainty, policy risks, and the relatively (lower) cost of importing Canadian animals for finishing."｜2026-10
