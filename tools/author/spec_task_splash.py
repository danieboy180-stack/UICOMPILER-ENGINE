from gen import O
from helpers import *
SRC = "5120e55b134fa99f7bcf2ba4257ec0ef.jpg"  # file name inside --src-dir (default _inbox/)
S = dict(name="task_splash", src=SRC, crop=(67, 35, 246, 422), theme="dark", ocr="medium", status_bar="visible",
         missing=["The tilted white card continues a few pixels past the left edge of the phone screen"],
         warnings=["Source screen is only about 179px wide; boxes and sampled colours are estimates at roughly 1-2px accuracy.", "The white card and its text are tilted about 10 degrees; boxes are axis-aligned bounds."],
         z_order={"order": ["content"], "evidence": "The tilted white card overlaps the top-left of the lighter blue block and the lower-left corner of the translucent text card, so it sits above them."}, objs=[
    O("sb", "other", (67, 38, 246, 56), type="status_bar", rt="header", sem=("StatusBar", "STATUS_BAR", "DISPLAY_CONTROL")),
    T("time", (90, 43, 105, 51), "9:41", "sb", w="bold", conf=0.85),
    O("isl", "other", (128, 38, 185, 55), "sb", type="dynamic_island", shape="pill", bg="auto", sem=("SystemCutout", "STATUS_BAR", "DISPLAY_CONTROL")),
    IC("sbi", (197, 43, 233, 51), "signal wifi battery", "sb", conf=0.8),
    IC("logo", (106, 101, 126, 120), "logo-four-dots", conf=0.85),
    T("logot", (132, 105, 206, 118), "SmartTasker", conf=0.9),
    CARD("wc", (67, 165, 170, 286), conf=0.85, sem=("PromoCard", "SURFACE_CONTAINER", "CONTAINER_CONTROL")),
    IC("chk", (67, 190, 80, 209), "check-circle", "wc", bg="auto", conf=0.7, shape="circle"),
    T("jt", (70, 225, 152, 274), "Join the future of time and task management", "wc", w="bold", ml=True, conf=0.8),
    CARD("rc", (162, 166, 246, 271), conf=0.85, sem=("InfoCard", "SURFACE_CONTAINER", "CONTAINER_CONTROL")),
    IC("rci", (174, 177, 191, 195), "circle-outline", "rc", conf=0.7, shape="circle"),
    T("rct", (173, 207, 228, 262), "Create teams, delegate tasks, track time and pay for it individually.", "rc", ml=True, conf=0.8),
    CARD("lb", (67, 278, 130, 384), conf=0.8),
    CARD("lc", (134, 278, 241, 384), conf=0.9, sem=("CallToActionCard", "SURFACE_CONTAINER", "CONTAINER_CONTROL")),
    IC("arr", (147, 289, 155, 297), "arrow-up-right", "lc", conf=0.75),
    T("tryf", (145, 348, 185, 371), "Try it for Free", "lc", w="bold", ml=True, conf=0.85),
    CARD("bl", (72, 389, 178, 422), conf=0.75), CARD("br", (183, 389, 246, 422), conf=0.75),
    O("hind", "other", (125, 416, 188, 420), type="home_indicator", shape="pill", bg="auto"),
])
