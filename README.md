# 1.28 吋圓形螢幕＋RP2040-Zero 套件

接七條線，讓圓形螢幕顯示文字，再做成有指針的小時鐘。

這是零件套件，需要自己接線。開發板是相容板，不是 Raspberry Pi 官方產品。

## 內容物

- 1.28 吋圓形螢幕模組 ×1（240 × 240 像素，驅動晶片 GC9A01）
- RP2040-Zero 開發板 ×1

依下單規格：

- **未焊排針**：螢幕附排針、未焊接；開發板不含排針
- **已焊排針**：螢幕和開發板的排針都已焊好

## 需要自備

- 可傳輸資料的 USB-C 線（只能充電的線不行）
- 母對母杜邦線 7 條
- 電腦：macOS、Windows 或 Linux
- 買未焊排針款：焊接工具，以及開發板用的 2.54 公釐排針

## 接線

先不要插 USB，照螢幕背面的文字接：

| 螢幕 | 開發板 |
|---|---|
| VCC | 3V3 |
| GND | GND |
| SCL | 2 |
| SDA | 3 |
| DC | 4 |
| CS | 5 |
| RST | 6 |

**VCC 接 3V3，不要接 5V。**

## 第一次上手

### 步驟 1：裝 CircuitPython

1. 到 <https://circuitpython.org/board/waveshare_rp2040_zero/> 下載最新穩定版（Stable）的 `.uf2` 檔。
2. 按住板子上的 **BOOT** 鍵，插上電腦後放開，會出現名為 `RPI-RP2` 的磁碟。
3. 把 `.uf2` 拖進去。磁碟會自動消失，接著出現 `CIRCUITPY` 磁碟。

### 步驟 2：放函式庫

1. 到 <https://circuitpython.org/libraries> 下載 Bundle。版本要和 CircuitPython 的第一個數字相同，例如 CircuitPython 11.0.1 就選 11.x。
2. 解壓縮，把 `lib` 裡的這兩項複製到 `CIRCUITPY` 的 `lib` 資料夾（沒有就自己建一個）：

```
adafruit_gc9a01a.mpy
adafruit_display_text（整個資料夾）
```

### 步驟 3：顯示第一行字

把 `examples/01_hello/code.py` 複製到 `CIRCUITPY` 最外層，取代原本的 `code.py`。

**螢幕出現 `Hello!`，下面有紅、綠、藍三個圓點就完成了。** 如果順序變成藍、綠、紅，把程式裡的 `SWAP_RED_BLUE` 改成 `True`。

### 步驟 4：換成時鐘

用 `examples/02_clock/code.py` 取代 `code.py`，再把 `START_TIME` 改成現在的時間，存檔後就會開始走。

## 範例

| 資料夾 | 效果 |
|---|---|
| `examples/01_hello` | 顯示文字和三個色點 |
| `examples/02_clock` | 有時針、分針、秒針的時鐘 |

## 常見問題

**螢幕全黑**

- 對照接線表檢查七條線，特別是 DC、CS、RST，並確認排針有焊牢。
- 確認檔名是 `code.py`，不是 `code.py.txt`。

**螢幕有亮但沒有畫面**

- 確認兩個函式庫都在 `CIRCUITPY/lib/` 裡，而且 Bundle 版本和 CircuitPython 相符。
- 檢查 SCL 和 SDA 有沒有接反。

**畫面有雜訊**

- 把線縮短，或把程式裡的 `baudrate` 調低，例如 `4_000_000`。

**畫面方向不對**

- 修改 `ROTATION`，可以填 0、90、180、270。

**時鐘斷電後時間不對**

- 開發板斷電後不會記住時間，每次插電都從 `START_TIME` 開始。

**接到別的腳位可以嗎？**

- 可以，修改程式最上面的腳位。SCL 和 SDA 要選支援 SPI SCK 和 SPI TX 的腳位，請對照賣場商品圖。
