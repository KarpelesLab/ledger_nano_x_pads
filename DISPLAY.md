# Ledger Nano X display module: connector and interface

How to drive the Nano X's OLED display module from a board of your own. Everything here is stated from the
display's point of view; the Nano X board only serves as the reference design it was traced from.

Each fact is marked with where it comes from:

- **[DS]** a manufacturer datasheet (Hirose BM20, Solomon Systech SSD1312 Rev 1.0)
- **[SDK]** Ledger's `ledger-secure-sdk`
- **[traced]** traced or measured on a Nano X board (see the rest of this repo)
- **[captured]** read from logic-analyser captures of the SPI bus (test pads 31, 34, 35, 36) while a Nano X
  boots, decoded with [visgrok](https://github.com/KarpelesLab/visgrok)
- **[likely]** inferred from what the pin connects to on the Nano X, not measured

## Summary

| | |
|---|---|
| Panel | 128 x 64 monochrome passive-matrix OLED [DS] |
| Controller | Solomon Systech SSD1312 [SDK]: the MCU reports `SEPROXYHAL_TAG_SESSION_START_EVENT_FEATURE_SCREEN_SSD1312` in `include/seproxyhal_protocol.h` |
| Interface | 4-wire SPI (SCLK, MOSI, CS#, D/C#) plus RES#, write only [traced] |
| Logic supply (VDD) | 3.3 V on the Nano X [traced]; SSD1312 accepts 1.65 to 3.5 V [DS] |
| Panel supply (VCC) | supplied from outside, 7.5 to 16.5 V [DS]; the Nano X makes it with a TI TLV61046A boost converter [traced] and runs it at **8.75 V** [traced: test pad 38; 8.76 V with the display on] |
| Connector on the display flex | Hirose BM20B(0.8)-16DP-0.4V(51) header [traced: mates with the receptacle below] |
| Connector on your board | Hirose **BM20B(0.8)-16DS-0.4V(51)** receptacle, **LCSC / JLCPCB C3650517** [DS] |
| Glass | 32 x 14 mm, 1.25 mm thick [traced], see [Mechanical](#mechanical) |

## Mechanical

Measured with calipers on a Nano X display module [traced]. Directions are as in the photo below: looking at the
front (the polariser side), with the flex on the right. Width runs along the glass's long side, height along its
short side.

| Part | Dimension |
|---|---|
| Glass assembly | 32 mm wide, 14 mm high, 1.25 mm thick in all (polariser, front glass, OLED, back glass) |
| Front glass | 0.5 mm thick; the back glass looks slightly thinner, and the polariser is a thin film |
| Polariser | 28.6 mm wide, 14 mm high (the full glass height), flush with the left edge |
| Flex | 11.45 mm wide, 6.25 mm long including the metal plate and the connector; flush with the top edge of the glass |
| Metal plate on the flex | 9.15 x 4.5 mm |

The polariser leaves a 3.4 mm strip of glass uncovered along the right edge. The flex leaves the glass from that
edge, aligned with its top, so the 2.55 mm left over is at the bottom. The strip is covered in black tape where the
flex bonds to the glass. With the tape off, a microscope shows what it hid [traced]:

- the controller die, chip-on-glass: a narrow strip along the edge, seen through the glass, with the panel's row
  and column lines fanning into it from the left;
- the flex bonded to the glass beside it, with about 30 fingers;
- the pixel matrix at the edge of the polariser, visible under magnification as a fine grid.

![Under the tape: controller die, flex bond and the edge of the pixel matrix](img/display/glass_bond.jpg)

The grid repeats every 0.20 mm across the width and every 0.18 mm across the height. That is a rough measure from
the photo, scaled from the 4.5 mm width of the metal plate in the same shot, so within about 10%. If the grid is
the pixel pitch, the 128 x 64 pixels take about 26 x 11 mm, which fits under the 28.6 x 14 mm polariser
[likely]. Lighting the panel (all pixels on, command A5h) would confirm the active area and where it sits.

On the flex, the metal plate faces front, flush with the flex's bottom edge, which centres it on the glass's
height; above it, a tab of the same metal spans the rest of the flex's width and holds a round hole. The Hirose
header is on the other side of the plate, facing back, centred with it. So the connector is centred on the
display's height; on the Nano X the board's connector is centred on the board's width (to within 0.15 mm), so
the display sits centred on the board. The plate stiffens the flex behind the connector.

The flex is silkscreened with contact numbers around the header: 1 and 2 at one end, 15 and 16 at the other, odd
numbers in one row and even in the other. Beyond the end contacts, each row also has a tail of the header's
grounded metal fittings, which looks like one more contact. The even contacts meet the board's row B, and the
15/16 end meets the board's pin 1 end (see [Orientation](#orientation)).

![The header on the back of the flex, with its contact numbers](img/display/flex_connector.jpg)

The flex is also printed with a code that differs from one module to the next, so it does not identify the panel
model.

![Display module, front](img/display/front.jpg)

Front of the module: polariser on the left, the uncovered strip and flex bond on the right, then the metal plate on
the flex. The glass's 32 mm width is measured in [img/display/front_caliper.jpg](img/display/front_caliper.jpg).

The [3D viewer](https://karpeleslab.github.io/ledger_nano_x_pads/kicad/viewer3d.html) shows the module in place
over the back of the board, built from these sizes (`kicad/display.py`). Its position is approximate: the header
sits on the board's BTB connector, which centres the display on the board's width; only the glass's height off
the board, 1.5 mm, is assumed.

Not measured yet:

- where the active area sits under the polariser, and the pixel pitch, measured with the panel lit;
- thicknesses of the flex, plate and header, and how the flex folds in the Nano X.

## Connector

Hirose BM20 series, 0.4 mm pitch, 2 rows, 0.8 mm mated height [DS].

| | Receptacle (your board) | Header (display flex) |
|---|---|---|
| Part number | BM20B(0.8)-16DS-0.4V(51) | BM20B(0.8)-16DP-0.4V(51) |
| Hirose number | 0684-9041-0 51 | |
| LCSC | C3650517 | C424533 |
| Body | 5.68 x 2.30 mm, 0.8 mm high | |

Rated 0.3 A per contact, 30 V AC/DC. **The connector is not polarized** [DS]: the flex plugs in either way round,
and turned by 180 degrees it puts the panel supply on CS#. See [Orientation](#orientation).

### Footprint (receptacle)

Hirose's recommended PCB layout for the H = 0.8 mm, 16-contact receptacle [DS]. Top view, in mm from the connector
centre; X is across the two rows, Y is along the connector.

| Pads | Pad size (X x Y) | Pad centres |
|---|---|---|
| Signal, 16 | 0.42 x 0.23 | X = -1.09 (row A) and +1.09 (row B); Y = -1.4, -1.0, -0.6, -0.2, +0.2, +0.6, +1.0, +1.4 |
| Hold-down, 4 | 0.75 x 0.30 | X = +/-0.925; Y = +/-2.61 |

Derived from the datasheet dimensions: signal pads span 2.60 mm outer to 1.76 mm inner (pitch 0.4, first to last
contact B = 2.8); hold-down pads are 0.30 wide, span the same 2.60 mm with a 1.10 mm gap, and sit C = 5.22 apart.
Pad tolerances are +/-0.02.

Stencil, 100 um thick [DS]: signal apertures 0.30 x 0.23, spanning 2.6 mm outer to 2.0 mm inner (the outer
0.30 mm of each pad); hold-down apertures 0.30 wide over the same 2.6 mm span with the 1.10 mm gap.

The Nano X board's pads, measured from photos, match this layout to within about 0.05 mm [traced]. Tie the
hold-down pads to GND, as on the Nano X [traced].

## Pinout

Contacts are named by row and position, which is unambiguous on any board: **row A** and **row B**, positions
**1 to 8** counted from the end where A1 is MOSI. The pin numbers 1 to 16 are only this repo's convention (odd =
row A, even = row B) and have **not** been checked against Hirose's own numbering, so lay out by position, not by
number.

Top view of the **receptacle on your board** (same view as the footprint table: row A at X -1.09, position 1 at
Y -1.4). The Flex columns give the number printed on the display's flex next to the contact that would mate with
it (see [Orientation](#orientation)).

| Y (mm) | Row A | Flex | Signal | Row B | Flex | Signal |
|---|---|---|---|---|---|---|
| -1.4 | A1 (pin 1) | 15 | MOSI (SDIN) | B1 (pin 2) | 16 | GND |
| -1.0 | A2 (pin 3) | 13 | VDD, 3.3 V | B2 (pin 4) | 14 | SCLK |
| -0.6 | A3 (pin 5) | 11 | D/C# | B3 (pin 6) | 12 | RES# |
| -0.2 | A4 (pin 7) | 9 | GND | B4 (pin 8) | 10 | CS# |
| +0.2 | A5 (pin 9) | 7 | VCOMH | B5 (pin 10) | 8 | IREF |
| +0.6 | A6 (pin 11) | 5 | VDD, 3.3 V | B6 (pin 12) | 6 | VCC, panel supply (high voltage) |
| +1.0 | A7 (pin 13) | 3 | not connected | B7 (pin 14) | 4 | not connected |
| +1.4 | A8 (pin 15) | 1 | not connected | B8 (pin 16) | 2 | not connected |
| | hold-downs | | GND | | | |

RES# is identified by elimination [traced]: it is the only display signal left, it goes to the main MCU (PA4)
rather than the secure element that drives the SPI lines, and R23 pulls it low, so the display stays in reset until
the MCU starts it. Its timing has not been captured.

VCOMH and IREF are confirmed by measurement with the display plugged in and on [traced]:

- VCOMH goes only to a capacitor to ground (C31). It reads 7.92 V at test pad 37, and 0 V with the display
  unplugged, so the controller on the flex drives it.
- IREF goes only to a resistor to ground (R33). It reads 6.69 V at test pad 39, and 0 V with the display
  unplugged. 6.69 V is VCC - 2.07 V with VCC at 8.76 V, and the SSD1312 holds its IREF pin at VCC - 2 V [DS].

"Not connected" means nothing on the Nano X board reaches those pads; the flex may still use them.

The **header on the display flex** mates face down: its even contacts meet row B, and its 15/16 end meets the A1/B1
end; see [Orientation](#orientation).

## Orientation

Because the connector is not polarized, check which way your flex goes before powering it.

The flex is printed with its own contact numbers around the header: 1 and 2 at one end, 15 and 16 at the other,
odd in one row and even in the other (see [Mechanical](#mechanical)). On the Nano X, the flex's even contacts mate
with the receptacle row nearer the end of the board [traced], which is row B: even meets even.

Along the rows, the numbering runs the other way. Each numbering reads the same way seen from its own contact side
(1 and 2 at the top, odd on the left), and mating face to face mirrors one against the other; with the rows kept,
the mirror runs along them. So flex contact n meets board pin 16 - n (odd n) or 18 - n (even n), as in the Flex
columns of the [pinout](#pinout): the flex's 15/16 end goes to the board's A1/B1 end.

Measured on the flex [traced], this checks out:

- the flex's **14** is OLED CLK, which meets the board's B2 (SCLK);
- the flex's **16** is ground, which meets the board's B1 (GND);
- the flex's **2** is also ground, and meets the board's unconnected B8.

The other way along the row would put the flex's 14 on the unconnected B7, and swapping the rows would put its
grounded 2 or 16 on MOSI.

Probing the 0.4 mm contacts directly is unreliable. The header's metal fittings sit in line with its rows, at each
end, and look like contacts: seen from the back, each row shows 10 tails, a grounded fitting, the 8 contacts, then
another grounded fitting [traced]. Taking fittings for contacts gave continuity readings that contradicted the
working board. Measure from the board's test pads with the display plugged in instead; with the
display plugged, OLED CLK (test pad 34) reads about 180 kohm to ground, and about 1 Mohm with it unplugged
[traced], so the flex does not short it.

The SSD1312 has two grounds, VSS and the analog ground VLSS, which its datasheet asks to be joined on the PCB rather
than on the glass [DS]. The two GND contacts may be those two, and the board joins them; join both GND contacts and
both 3.3 V contacts on your own board, as the Nano X does.

## Circuit for your board

Following the SSD1312 datasheet's application example for external VCC [DS], and the Nano X [traced]:

| Pin | Connect to | Value |
|---|---|---|
| VDD (A2, A6) | 3.3 V | join both on your board, as the Nano X does; decouple at the connector, the datasheet example uses 1 uF |
| GND (B1, A4, hold-downs) | ground | join both on your board, as the Nano X does |
| VCC (B6) | output of a boost converter (the Nano X uses a TI TLV61046A) | 7.5 to 16.5 V; the Nano X uses 8.75 V, the datasheet example 12 V with 2.2 uF to ground |
| VCOMH (A5) | capacitor to ground | 2.2 uF, as in the datasheet example and, likely, the Nano X |
| IREF (B5) | resistor to ground | R = (VCC - 2 V) / IREF, for 10 +/- 2 uA. The Nano X uses 560 kohm (12 uA at its 8.76 V); 680 kohm gives 10 uA, 1 Mohm at 12 V |
| MOSI, SCLK, CS#, D/C#, RES# | MCU SPI and GPIOs | 3.3 V logic (VDD level) |
| A7, A8, B7, B8 | leave open | |

The Nano X's VCC measures 8.75 V at test pad 38 with the display unplugged, and 8.76 V with the display on, so the
boost holds it under load. The TLV61046A sets its output with a divider to its FB pin, VCC = 0.795 V x (1 + R25/R26)
[DS]. Lifted off the board, R25 reads 0.995 Mohm and R26 99.66 kohm [traced], so 1 Mohm and 100 kohm: that gives 8.73 V,
within 0.3% of the measured 8.75 V. To set your own VCC, change R25.

R33 reads 564 kohm in place, from test pad 39 to ground with the display unplugged [traced], so likely a 560 kohm
part. With IREF at 6.69 V, the reference current is 6.69 V / 564 kohm = **11.9 uA**, at the top of the datasheet's
10 +/- 2 uA.

C31, the VCOMH capacitor, reads 1.8 uF in place with the display unplugged [traced]. Ceramic capacitors of this
size usually come in 1, 2.2 and 4.7 uF, so it is likely a 2.2 uF part reading 18% low, within the usual +/-20%
tolerance [likely], which is the datasheet example's value.

IREF sets the segment current: ISEG = (contrast / 255) x 48 x IREF, so 10 uA gives the maximum 480 uA at contrast
255 [DS]. Keep the IREF resistor tied to VCC's actual value.

## Driving it

Interface [DS]: 4-wire SPI, mode 0 (data sampled on the rising edge of SCLK), MSB first; D/C# low for a command
byte, high for display data. SCLK cycle at least 50 ns, so up to 20 MHz. The controller cannot be read back over
SPI.

The Nano X does exactly that [captured]: mode 0, MSB first, D/C# low for commands. Within a byte SCLK runs at about
2.5 MHz (400 ns per bit), CS# goes high between bytes, and a byte takes about 4.5 us with the gaps, so a full
screen (8 pages of 128 bytes) takes about 5 ms.

Power up, with external VCC [DS]:

1. Turn VDD on.
2. Wait at least 20 ms, then pull RES# low for at least 3 us and release it.
3. Turn VCC on.
4. Send the initialization commands, then AFh (display on). The panel lights after about 100 ms.

Power down: send AEh (display off), turn VCC off, then turn VDD off (typically 100 ms later). VDD must never go off
before VCC, and neither supply may be pulled to ground: leave VCC floating when off [DS].

### What Ledger's firmware sends

At boot, with SE OS 2.5.1 [captured, same bytes in three captures]. The command meanings are from the SSD1312
command table [DS]:

```
AE                      display off
20 02                   page addressing mode (reset value)
00 10 B0                column 0, page 0
81 40                   contrast 40h
C0                      COM scan normal, COM0 to COM63 (reset value)
A1                      segment remap: column 127 on SEG0
A6                      normal display, 1 = pixel on (reset value)
A8 3F                   64 MUX (reset value)
D3 00                   display offset 0 (reset value)
D9 1F                   pre-charge: phase 1 = 30 DCLK, phase 2 = 2 DCLK
DA 10                   alternative SEG pin configuration, no left/right remap (reset value)
DB 40                   VCOMH level, see below
8D 14                   charge pump setting, see below
A4                      display follows RAM (reset value)
21 00 7F, 22 00 07      line and page ranges; ignored in page addressing mode
40                      display start line 0 (reset value)
```

Then, before every screen update, it sends a short header and the 8 pages, each as `Bn` (page n) followed by 128
data bytes:

```
DB xx  D5 x0  81 4x  A6 C0 A1  B0
```

AFh (display on) follows the first update, a blank screen, 5.4 ms after AEh. Across the captures the header's
values change from one update to the next, apparently at random: the VCOMH byte is 40h or 60h, the oscillator
frequency setting (D5h, A[7:4]) anything from 0 to 7 with the divide ratio left at 1, and the contrast 40h to 43h
[captured]. A board of your own can just use fixed values.

What that settles for this panel:

- **Orientation: A1h with C0h**, 64 MUX, offset 0, DAh 10h. Ledger's screens are drawn into RAM upright (column 0
  on the left, page 0 at the top, bit 0 the top pixel of a byte), so with these settings the image comes out the
  right way round on the Nano X. The only setting that differs from the reset values is the segment remap (A1h).
- **Contrast** stays around 40h, a quarter of the range: with IREF at 11.9 uA that is about 145 uA per segment
  (formula above), out of 570 uA at full contrast.
- **Charge pump:** Ledger sends 8Dh 14h, the SSD1306's "charge pump on" value. On the SSD1312 the enable values
  are 12h, 52h, 72h and 92h, and 14h does not match any of them, though the datasheet's text and bit table disagree
  on which bit enables the pump [DS]. In any case the screen works with VCC from outside, and the measured 8.75 V
  is none of the pump's settings (7.5, 8, 9 or 10 V). On your own board, leave 8Dh out, or send 8Dh 10h, which the
  datasheet gives as "disable charge pump".
- **VCOMH:** DBh takes A[5:4] [DS]; 40h has those bits at 00b (about 0.65 x VCC) and 60h at 10b (about 0.77 x
  VCC), with bit 6 set as well, which the table does not define. Test pad 37 reads **7.92 V** with the display on
  [traced], 0.90 x VCC (VCC reads 8.76 V with the display on). That is above the table's highest
  level (0.83 x VCC), so bit 6 is not ignored: it seems to raise VCOMH. Since the header alternates between 40h
  and 60h, a meter cannot tell which of the two gave 7.92 V. Use Ledger's 40h to match the Nano X.
- **IREF:** Ledger never sends ADh, so the controller stays on the reset default, external IREF, which matches R33
  on the board.
- The capture does not include RES# (test pad 33), so its timing is not known. The first command comes 2.1 s after
  the 3.3 V rail comes up (seen as CS# rising through its pull-up).

The MCU bootloader (SE 2.0.2, "Bootloader Mode" screen) sends a different sequence [captured]:
`AE 00 10 B0 81 FF A0 A2 A4 A6 A8 3F C0 D3 00 D5 8F D9 21 DB 40 AD 00`, a header of `D5 8F 81 FF A6 C0 A0 B0`
before each update, then AFh. It uses A0h instead of A1h, yet its screen is also drawn upright in RAM. With
everything else the same, one of the two would appear mirrored on this panel. Its A2h is not an SSD1312 command
and its ADh 00h is outside the table's pattern: the bootloader likely still carries code for the screen of older
Nano X units, with another controller or panel [likely]. Follow the SE OS sequence above.

Initialization notes [DS]:

- Do **not** enable the internal charge pump: VCC comes from outside, and the flex does not bring out the charge
  pump capacitor pins.
- External IREF is the reset default (command ADh, A[4] = 0); keep it, since the flex brings IREF out to a resistor.

## Sources

- Hirose BM20 series catalog (receptacle drawing, recommended PCB layout and stencil, pages 3 and 4):
  https://www.mouser.com/datasheet/3/731/1/BM20_Catalog_D47513_en.pdf
- LCSC C3650517 (receptacle): https://lcsc.com/product-detail/Board-to-Board-and-Backplane-Connector_HRS-Hirose-BM20B-0-8-16DS-0-4V-51_C3650517.html
- LCSC C424533 (header): https://lcsc.com/product-detail/Board-to-Board-and-Backplane-Connector_HRS-Hirose-BM20B-0-8-16DP-0-4V-51_C424533.html
- Solomon Systech SSD1312 datasheet, Rev 1.0 (Jan 2019): sections 6.8 to 6.10 (IREF, power sequence), 9 (SPI
  timing), 10 (application example), command table
- Ledger `ledger-secure-sdk`, `include/seproxyhal_protocol.h`:
  https://github.com/LedgerHQ/ledger-secure-sdk/blob/master/include/seproxyhal_protocol.h
- Logic-analyser captures of a Nano X booting (SE OS 2.5.1, and the MCU bootloader with SE 2.0.2), recorded and
  decoded with visgrok: https://github.com/KarpelesLab/visgrok
- This repo: the `BTB` entry in `components.js`, the OLED nets in `traces.js`, test pads 31 and 33 to 39 in `pads.js`
