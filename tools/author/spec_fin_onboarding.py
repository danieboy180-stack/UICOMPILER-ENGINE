from gen import O
from helpers import *
SRC = "d3b8c644536c8ae8aada624e21b24179.jpg"  # file name inside --src-dir (default _inbox/)
S = dict(name="fin_onboarding", src=SRC, crop=(50, 129, 222, 497), theme="light", ocr="medium", status_bar="visible",
         missing=[], warnings=["Source screen is only about 172px wide, so boxes and colours are estimates at roughly 1-2px accuracy and the subtitle is low contrast."], objs=[
    O("sb", "other", (50, 132, 222, 150), type="status_bar", rt="header", sem=("StatusBar", "STATUS_BAR", "DISPLAY_CONTROL")),
    T("time", (74, 137, 91, 145), "9:41", "sb", w="bold", conf=0.85),
    O("isl", "other", (110, 132, 165, 149), "sb", type="dynamic_island", shape="pill", bg="auto", sem=("SystemCutout", "STATUS_BAR", "DISPLAY_CONTROL")),
    IC("sbi", (174, 137, 203, 145), "signal wifi battery", "sb", conf=0.8),
    IC("i0", (61, 160, 79, 177), "coin-dollar", conf=0.8),
    IC("i1", (114, 160, 140, 181), "qr-scan", conf=0.8),
    IC("i2", (179, 164, 218, 192), "credit-cards", conf=0.8),
    O("ill", "image", (56, 191, 192, 331), type="hero_illustration", cat="illustration", conf=0.85,
      ev={"shape": "Line-art figure pointing upward while holding an oversized wallet, over a darker green circle."}),
    IC("i3", (56, 274, 85, 299), "receipt", conf=0.75),
    IC("i4", (203, 320, 216, 335), "coin-dollar", conf=0.75),
    T("head", (61, 355, 194, 426), "Degital Banking Made for Digital Users", w="bold", ml=True, conf=0.85),
    O("arr", "badge", (142, 384, 177, 400), type="arrow_pill", shape="pill", bg="auto", conf=0.8,
      ev={"shape": "Dark pill with a white right arrow, sitting inline between the words of the headline."}),
    IC("arri", (151, 388, 168, 396), "arrow-right", "arr", conf=0.8),
    T("sub", (60, 437, 172, 447), "Spend, earn and track financial activity", conf=0.7),
    O("skip", "button", (60, 469, 74, 477), type="text_button", text="Skip", fg="auto", weight="bold", conf=0.8),
    O("lets", "button", (153, 469, 182, 477), type="text_button", text="Let's Start", fg="auto", weight="bold", conf=0.8),
    BTN("go", (187, 458, 214, 486), conf=0.85),
    IC("goi", (195, 467, 206, 478), "arrow-up-right", "go", conf=0.8),
])
