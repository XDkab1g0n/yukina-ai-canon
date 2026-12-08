# 《朔夜雪奈／ZERO NIGHT》AI 設定集總索引（`AI_INDEX.md`）

> **用途**：供 AI 代理與創作者快速定位現在篇正典。若使用單檔載入工作流，請改用自動編譯產物 `dist/canon-core.md`（輕量核心）或 `dist/canon-full.md`（全量標準版）。

---

## 一、現在篇全域憲法（每次創作／校對強制遵守）

1. **時間軸鎖定**：現在篇固定為 **2080 年代新東京，朔夜雪奈 18 歲、私立神山高中三年 C 班開學後五月起**。一切已逝人物（如兄長朔夜雪人）與過往組織事件（如喪鐘收容期）僅為現役角色記憶背景，絕不重演或調度至現役舞台。
2. **純自然人鐵律**：`@sakuya-yukina`（149cm／38kg）為 **100% 純自然人**，零義體、晶片、奈米機械或內置能源；所有科技系統（含樞紐與 `@navigator`）皆外置可拆可手動斷線。
3. **單一人格四面律**：學生、私人雪奈、銀色幽靈（S 級殺手）、零夜（八咫烏特工）皆為同一人格的自然切換，嚴禁寫成多重人格。
4. **自由與自主權律**：雪奈已正式赦免並解除歷史一切拘束，保有自由接單／拒單權；`@yamanashi-ruri` 已奪回自身程式與記憶最高權限，非軍方財產。
5. **保密與留白邊界**：跨陣營知情隔離嚴格依據 `@relationships`；`@world` 明確列為「刻意留白」之設定（重建年份、國際集團確切名、一般異能人口等）不得由 AI 擅自補完為既定事實。

---

## 二、場景讀檔路由表（按需載入最小上下文）

| 創作／分析場景 | 必讀基礎檔 | 建議加載角色／場所檔 |
|---|---|---|
| **神山高中日常／校園互動** | `@world`、`@relationships` | `@sakuya-yukina`、`@nekoyashiki-kanade`、`@yamanashi-ruri`、`@todo-jessica`、`@locations`（`@loc:kamiyama-high-school`） |
| **宅邸日常／甜點與核心伴侶** | `@relationships` | `@sakuya-yukina`、`@navigator`、`@nekoyashiki-kanade`、`@yamanashi-ruri`、`@todo-jessica`、`@sonoya-sayo`、`@hoshino-natsune`、`@locations`（`@loc:sakuya-residence`、`@loc:yumeka`） |
| **八咫烏官方作戰與鴉巢日常** | `@world`、`@yatagarasu`、`@relationships` | `@sakuya-yukina`、`@sakuya-yukina-loadout`、`@navigator`、`@todo-jessica`、`@yamanashi-ruri`、`@kamishiro-tsubaki`、`@kongo`、`@itto`、`@benkei`、`@ageha`、`@kagero`、`@kagutsuchi`、`@nue`、`@higanbana`、`@locations`（`@loc:ravens-nest`） |
| **銜尾蛇地下委託與神諭酒吧** | `@world`、`@ouroboros`、`@relationships` | `@sakuya-yukina`、`@sakuya-yukina-loadout`、`@nekoyashiki-kanade`、`@kuroiwa-maki`、`@kikyo-shizuru`、`@bartender`、`@iwamoto`、`@sato`、`@elizabeth-scorpion`、`@gray-mad-wolf`、`@isaac-snake-eye`、`@locations`（`@loc:oracle-bar`、`@loc:ouroboros-japan-headquarters`、`@loc:iwamoto-dojo`） |
| **地下音樂 Live／義體改裝** | `@world`、`@relationships` | `@sakuya-yukina`、`@sonoya-sayo`、`@hoshino-natsune`、`@yamanashi-ruri`、`@kikyo-shizuru`、`@locations`（`@loc:new-tokyo-underground-shopping-district`） |
| **跨國／軍方延伸劇情** | `@world`、`@yatagarasu`、`@ouroboros` | 依需求加載 `@saotome-sumi`、`@jinguji-ren` 及相關戰略角色 |

---

## 三、全正典實體速查總表（32 檔＋9 現役舞台）

### 基礎與全域規則（5 檔）

| ID | 名稱 | 路徑 | 核心內容 |
|---|---|---|---|
| `@world` | 新東京與超常武裝社會 | `canon/world.md` | 2080 年代世界觀、科技與人工生命法制、戰力五類樣貌、三元格局與共學制度 |
| `@locations` | 新東京現役舞台與據點名錄 | `canon/locations.md` | 9 大現役舞台之位置、感官質地、暗流結構與管理規則 |
| `@relationships` | 跨角色關係與知情權矩陣 | `canon/relationships.md` | 秘密身分知情權隔離、正典暱稱表、四大團體化學反應 |
| `@yatagarasu` | 八咫烏 | `canon/organizations/yatagarasu.md` | 防衛省第零機動特遣隊架構、零夜自由契約、保密邊界與 11 人索引 |
| `@ouroboros` | 銜尾蛇 | `canon/organizations/ouroboros.md` | 跨國殺手仲介體系、七步託管契約、中立規矩、銀色幽靈特殊地位 |

### 核心主角群（8 檔）

| ID | 名稱／別名 | 路徑 | 一句定位 |
|---|---|---|---|
| `@sakuya-yukina` | 朔夜雪奈（銀色幽靈／零夜） | `canon/characters/sakuya-yukina.md` | 149cm/38kg 純自然人極速戰鬥員，慵懶嗜甜毒舌且四面合一的 18 歲少女 |
| `@sakuya-yukina-loadout` | 朔夜雪奈專屬武裝與夜巡者 | `canon/characters/sakuya-yukina-loadout.md` | 樞紐權限、雙槍雙匕智慧線、幽靈／零夜兩套裝備與三模式夜巡者 |
| `@navigator` | 導航員（Navigator AI） | `canon/characters/navigator.md` | 駐留樞紐的獨立女性戰術 AI，乾式幽默且愛稱「主人」的頂嘴夥伴 |
| `@nekoyashiki-kanade` | 貓屋敷奏（黑貓） | `canon/characters/nekoyashiki-kanade.md` | 神山 1-B／銜尾蛇獨立 S 級操偶師殺手，無聲影縛與賢妻系護食守護者 |
| `@yamanashi-ruri` | 月見里琉璃（鏡） | `canon/characters/yamanashi-ruri.md` | 神山 3-C／八咫烏完全自主仿生人，六觸手多工與迷戀玻璃光影的非人美學 |
| `@todo-jessica` | 藤堂潔西卡（雷鳥） | `canon/characters/todo-jessica.md` | 神山 3-C／八咫烏生物電磁殲滅者，172cm 豪爽軍門大小姐與正面勁敵 |
| `@sonoya-sayo` | 園谷小夜（S.O.N.Y.A.） | `canon/characters/sonoya-sayo.md` | 16 歲天才硬派電音 DJ 兼「迴聲密室」小老闆，零距聲學共振與 B.O.S.S. |
| `@hoshino-natsune` | 星野夏音（流星／METEOR） | `canon/characters/hoshino-natsune.md` | 18 歲模組化義體技師型自由傭兵，重度幽靈粉兼死守開源維修權的火力女孩 |

### 八咫烏團隊與官方聯絡（9 檔）

| ID | 名稱／別名 | 路徑 | 一句定位 |
|---|---|---|---|
| `@kongo` | 金剛（隊長） | `canon/characters/kongo.md` | 2.5m 暗鋼義體隊長，護短愛老機車、替雪奈咖啡擺好牛奶方糖 |
| `@itto` | 一刀（無明之劍） | `canon/characters/itto.md` | 覆眼白布盲眼老劍豪，心眼配 0.01 秒居合與極度講究茶道的好勝宗師 |
| `@benkei` | 弁慶 | `canon/characters/benkei.md` | 3m 三眼猩紅漆黑重裝自律 AI，老派英式管家腔配待機紅茶模擬 |
| `@ageha` | 揚羽（千面蝶） | `canon/characters/ageha.md` | 黑金振袖液態金屬奈米改造體，複眼數據瞳與鋼絲扇的優雅情報總管 |
| `@kagero` | 陽炎 | `canon/characters/kagero.md` | 半透明風衣量子光學隱形偵察家，愛看老電影、掌握全隊最多八卦 |
| `@kagutsuchi` | 迦具土（蒼焰暴徒） | `canon/characters/kagutsuchi.md` | 紅夾克燒傷疤暴走族火系異能者，狂迷重金屬與熱工藝，在一刀前秒乖 |
| `@nue` | 鵺（活體嵌合獸） | `canon/characters/nue.md` | 黑拘束衣防毒面具沉默再生嵌合體，戰場活體災害與雨後觀蝸牛學者 |
| `@higanbana` | 彼岸花（綠室醫師） | `canon/characters/higanbana.md` | 紅框眼鏡白大褂腹黑植物系隊醫，養巨型捕蠅草「小町」與愛追問研究題 |
| `@kamishiro-tsubaki` | 神代椿（上級聯絡官） | `canon/characters/kamishiro-tsubaki.md` | 32 歲黑西裝零實戰冷面聯絡官，桌角常藏雪奈布丁卻走不出一樓大廳 |

### 銜尾蛇圈與支援群（10 檔）

| ID | 名稱／別名 | 路徑 | 一句定位 |
|---|---|---|---|
| `@kuroiwa-maki` | 黑岩真希（真希姊／Madam） | `canon/characters/kuroiwa-maki.md` | 29 歲關西腔仲介窗口，狠砍委託價、偷貼布丁補貼且跨線保密守門人 |
| `@kikyo-shizuru` | 桔梗靜流（靜流姊） | `canon/characters/kikyo-shizuru.md` | 30 歲舊城區地下外科密醫，銀杏木牌熱茶配讓雪奈耳紅的壞心眼調侃 |
| `@iwamoto` | 巖本（無冕之王／師父） | `canon/characters/iwamoto.md` | 60 歲古流宗師與總教官，不動如山預判拳法與滿懷愧疚的沉默養父 |
| `@sato` | 鬼婆佐藤（婆婆） | `canon/characters/sato.md` | 七旬培訓中心主管，冷硬維持組織淘汰卻真心拿布丁疼雪奈如孫女 |
| `@bartender` | 調酒師（神諭主人） | `canon/characters/bartender.md` | 燕尾服銀髮退役傳奇殺手，靠絕對威望維持神諭絕對休戰中立秩序 |
| `@elizabeth-scorpion` | 伊莉莎白（毒蠍） | `canon/characters/elizabeth-scorpion.md` | 酒紅高訂御姐 S 級，精於催眠誘導與毒殺、極愛言語捉弄後輩雙星 |
| `@gray-mad-wolf` | 格雷（狂狼） | `canon/characters/gray-mad-wolf.md` | 逾兩公尺重火力加特林巨漢 S 級，會為不良螺絲吵半天、敬畏被雪奈教訓 |
| `@isaac-snake-eye` | 艾薩克（蛇眼） | `canon/characters/isaac-snake-eye.md` | 190cm 金瞳義眼理事會風險評估 S 級，極端尊重「誠實的未知」 |
| `@saotome-sumi` | 早乙女澄（教授） | `canon/characters/saotome-sumi.md` | 仍在世的人工心智女研究者，琉璃之創造者暨尊重女兒選擇的監護長輩 |
| `@jinguji-ren` | 神宮寺蓮（戰鬼大叔） | `canon/characters/jinguji-ren.md` | 未滿三十的防衛省行動前輩，迷戀雪奈戰技且頑固堅持叫她舊代號「00」 |

### 現役 9 大場所錨點（收錄於 `canon/locations.md`）

| Location ID | 場所名稱 | 一句核心氛圍 |
|---|---|---|
| `@loc:sakuya-residence` | 朔夜宅邸（00 號安全屋） | 世田谷極簡清水別墅；地上滿地零食槍械乾物王國 × 地下百坪冷白戰術聖殿 |
| `@loc:kamiyama-high-school` | 私立神山高中 | 世田谷菁英水手服女校；智瞳 AI 教學 × 舊館防空洞與販賣機暗流 |
| `@loc:ravens-nest` | 鴉巢／黑盒 | 防衛省地下 150 公尺；昭和復古木板與十一怪物極端私人領地拼貼之家 |
| `@loc:oracle-bar` | 神諭酒吧（Oracle） | 新宿歌舞伎町後巷 DNA 驗證休戰酒吧；雪茄威士忌與絕對中立仲裁 |
| `@loc:yumeka` | 甘味處·夢菓（Yumeka） | 老商店街 70 歲夢路婆婆小甜品店；不問傷痕與專供雪奈的雙倍糖「砂糖的救贖」 |
| `@loc:ouroboros-japan-headquarters` | 銜尾蛇日本本部 | 新東京商務中樞；高級會所石材水景與討價還價的技師殺手日常 |
| `@loc:ouroboros-assassin-training-center` | 銜尾蛇殺手培訓中心 | 佐藤與巖本掌理之培訓施設；殘酷淘汰底色下之教學、食堂與探望空間 |
| `@loc:new-tokyo-underground-shopping-district` | 新東京地下商街 | 高架磁浮橋下灰色零件與義體維修市場（無神諭休戰特權） |
| `@loc:iwamoto-dojo` | 巖本道場 | 私人古流木板道場與榻榻米和室；雪奈徹底卸下武裝的溫暖老家 |
