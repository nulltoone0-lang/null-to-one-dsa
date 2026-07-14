# =====================================================================
# Null to One — Binary Search Deep-Dive (Complete Script)
# Contains both the Animation Scene and the Thumbnail Scene.
# =====================================================================
# Render Animation: manim -pqh binary_search_complete.py BinarySearchNullToOne
# Render Thumbnail: manim -pqh -s binary_search_complete.py BinarySearchThumbnail
# =====================================================================

import os
from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService

# ---- Global Color Palette ----
BG_BLACK = "#000000"
BRAND_TEAL = "#00F2FE"
BRAND_CORAL = "#FF3366"
MATCH_GREEN = "#39FF14"
FOCUS_YELLOW = "#FFEA00"
DISCARDED_GRAY = "#1A1A1A"
FONT_WHITE = "#FFFFFF"
FONT_MUTED = "#A0A0A0"

LOGO_PATH = "logo.png"

# =====================================================================
# HELPERS
# =====================================================================
def fit_width(mobject, max_width):
    if mobject.width > max_width:
        mobject.set_width(max_width)
    return mobject


def fit_height(mobject, max_height):
    if mobject.height > max_height:
        mobject.set_height(max_height)
    return mobject


def code_lines(lines, font_size=20, color_map=None):
    color_map = color_map or {}
    group = VGroup()
    for line in lines:
        content = line if line != "" else " "
        color = FONT_WHITE
        for keyword, c in color_map.items():
            if line.strip().startswith(keyword):
                color = c
                break
        text = Text(content, font="Consolas", font_size=font_size, color=color)
        group.add(text)
    group.arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    return group


def make_array_cells(values, box_size=0.85, y_shift=0):
    cells = VGroup()
    n = len(values)
    for i, v in enumerate(values):
        box = Square(side_length=box_size, stroke_color=FONT_WHITE, stroke_width=2,
                     fill_color=BG_BLACK, fill_opacity=1)
        val_label = Text(str(v), font_size=22, color=FONT_WHITE)
        idx_label = Text(str(i), font_size=14, color=FONT_MUTED)
        val_label.move_to(box.get_center())
        idx_label.next_to(box, DOWN, buff=0.08)
        cell = VGroup(box, val_label, idx_label)
        cell.shift(RIGHT * (i - (n - 1) / 2) * (box_size + 0.15) + UP * y_shift)
        cells.add(cell)
    return cells


# =====================================================================
# SCENE 1: THE FULL VIDEO ANIMATION
# =====================================================================
class BinarySearchNullToOne(VoiceoverScene):
    def construct(self):
        self.set_speech_service(GTTSService())
        self.section_intro_hook()
        self.section_core_concept()
        self.section_execution_trace()
        self.section_outro()

    def section_intro_hook(self):
        has_logo = os.path.exists(LOGO_PATH)
        if has_logo:
            logo_img = ImageMobject(LOGO_PATH)
            logo_img.set(height=1.9)
            glow_ring = Circle(radius=logo_img.height / 2 + 0.15, color=BRAND_TEAL, stroke_width=4)
            logo_group = Group(glow_ring, logo_img)
        else:
            glow_ring = Circle(radius=1.1, color=BRAND_TEAL, stroke_width=4)
            placeholder = Text("N21", font_size=44, color=BRAND_TEAL, weight=BOLD)
            logo_group = VGroup(glow_ring, placeholder)

        welcome_text = Text("Welcome to Null to One", font_size=34, color=BRAND_TEAL, weight=BOLD)
        badge_text = Text("Recommended: Watch at 2x Speed ⚡", font_size=20, color=FOCUS_YELLOW)
        badge_bg = RoundedRectangle(
            corner_radius=0.15, width=badge_text.width + 0.6, height=badge_text.height + 0.4,
            stroke_color=FOCUS_YELLOW, stroke_width=2, fill_color=BG_BLACK, fill_opacity=0.7,
        )
        badge_bg.move_to(badge_text)
        badge = VGroup(badge_bg, badge_text)
        badge.to_edge(UP, buff=0.3)

        centerpiece = Group(logo_group, welcome_text)
        centerpiece.arrange(DOWN, buff=0.4)
        max_centerpiece_height = config.frame_height - badge.height - 1.6
        fit_height(centerpiece, max_centerpiece_height)
        fit_width(centerpiece, config.frame_width - 1.5)
        centerpiece.move_to(ORIGIN).shift(DOWN * 0.2)
        logo_group, welcome_text = centerpiece[0], centerpiece[1]

        with self.voiceover(
            text="Welcome to Null to One. For the best, most efficient learning "
                 "experience, I highly recommend watching this at two-X speed. "
                 "Today, we're building a flawless mental model of Binary Search, "
                 "tracing its execution line by line, so you never have to "
                 "memorize it again."
        ) as tracker:
            self.play(FadeIn(logo_group, scale=1.15), run_time=tracker.duration * 0.2)
            self.play(Write(welcome_text), FadeIn(badge, shift=DOWN * 0.2), run_time=tracker.duration * 0.25)
            for _ in range(2):
                self.play(glow_ring.animate.scale(1.08), run_time=tracker.duration * 0.12)
                self.play(glow_ring.animate.scale(1 / 1.08), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.14)

        watermark_target = logo_group.copy()
        watermark_target.set(width=1.0 if has_logo else 1.3)
        watermark_target.to_corner(DR, buff=0.25)

        self.play(
            Transform(logo_group, watermark_target),
            FadeOut(welcome_text), FadeOut(badge),
            run_time=1.0,
        )
        logo_group.set_z_index(10)
        self.play_linear_vs_binary_hook()

    def play_linear_vs_binary_hook(self):
        n = 100
        target_index = 91

        def make_row(y):
            row = VGroup()
            for i in range(n):
                bar = Rectangle(width=0.09, height=0.45, stroke_width=0,
                                 fill_color=BRAND_TEAL, fill_opacity=0.5)
                bar.shift(RIGHT * (i - (n - 1) / 2) * 0.11 + UP * y)
                row.add(bar)
            return row

        linear_row = make_row(0.9)
        binary_row = make_row(-0.4)
        fit_width(linear_row, config.frame_width - 1)
        fit_width(binary_row, config.frame_width - 1)

        linear_label = Text("Linear Search", font_size=20, color=FONT_MUTED)
        linear_label.next_to(linear_row, LEFT, buff=0.4)
        binary_label = Text("Binary Search", font_size=20, color=BRAND_TEAL)
        binary_label.next_to(binary_row, LEFT, buff=0.4)

        self.play(FadeIn(linear_row), FadeIn(binary_row), FadeIn(linear_label), FadeIn(binary_label), run_time=0.5)

        low, high = 0, n - 1
        binary_positions = []
        while low <= high:
            mid = (low + high) // 2
            binary_positions.append(mid)
            if mid == target_index:
                break
            elif mid < target_index:
                low = mid + 1
            else:
                high = mid - 1

        binary_marker = Triangle(color=MATCH_GREEN, fill_opacity=1).scale(0.15).rotate(PI)
        binary_marker.next_to(binary_row[binary_positions[0]], UP, buff=0.05)
        self.play(FadeIn(binary_marker), run_time=0.2)
        for pos in binary_positions[1:]:
            self.play(
                binary_marker.animate.next_to(binary_row[pos], UP, buff=0.05),
                binary_row[pos].animate.set_fill(FOCUS_YELLOW, opacity=0.9),
                run_time=0.35,
            )
        self.play(binary_row[target_index].animate.set_fill(MATCH_GREEN, opacity=1), run_time=0.3)
        found_text = Text(f"Found in {len(binary_positions)} steps!", font_size=20, color=MATCH_GREEN)
        found_text.next_to(binary_row, DOWN, buff=0.3)
        self.play(FadeIn(found_text, shift=UP * 0.1), run_time=0.3)

        linear_marker = Triangle(color=BRAND_CORAL, fill_opacity=1).scale(0.15).rotate(PI)
        linear_marker.next_to(linear_row[0], UP, buff=0.05)
        self.play(FadeIn(linear_marker), run_time=0.2)
        self.play(
            linear_marker.animate.next_to(linear_row[target_index], UP, buff=0.05),
            run_time=2.2,
            rate_func=linear,
        )
        self.play(linear_row[target_index].animate.set_fill(MATCH_GREEN, opacity=1), run_time=0.3)

        self.wait(0.4)
        self.play(
            FadeOut(linear_row), FadeOut(binary_row), FadeOut(linear_label), FadeOut(binary_label),
            FadeOut(binary_marker), FadeOut(linear_marker), FadeOut(found_text),
        )

    def section_core_concept(self):
        with self.voiceover(
            text="Linear search checks elements one by one — that's O of N "
                 "time. But if our data is sorted, we can do much better with "
                 "Binary Search. By checking the exact middle element, we throw "
                 "away half of our remaining options with every single "
                 "comparison. Let's trace it live, searching for the target "
                 "value 23."
        ) as tracker:
            linear_big = Text("Linear Search:  O(N)", font_size=32, color=BRAND_CORAL)
            binary_big = Text("Binary Search:  O(log N)", font_size=32, color=BRAND_TEAL)
            VGroup(linear_big, binary_big).arrange(DOWN, buff=0.6)
            self.play(Write(linear_big), run_time=tracker.duration * 0.35)
            self.play(Write(binary_big), run_time=tracker.duration * 0.35)
            self.wait(tracker.duration * 0.3)

        self.play(FadeOut(linear_big), FadeOut(binary_big))

    def section_execution_trace(self):
        arr = [2, 7, 11, 14, 16, 23, 38, 45, 50]
        target = 23

        cells = make_array_cells(arr, y_shift=1.2)
        cells.scale(0.9).to_edge(LEFT, buff=0.6).shift(UP * 0.5)

        keyword_colors = {"def": BRAND_TEAL, "while": BRAND_CORAL, "if": BRAND_CORAL,
                          "elif": BRAND_CORAL, "else": BRAND_CORAL, "return": FOCUS_YELLOW}
        code = code_lines([
            "def binary_search(arr, target):",
            "    low = 0",
            "    high = len(arr) - 1",
            "    while low <= high:",
            "        mid = (low + high) // 2",
            "        if arr[mid] == target:",
            "            return mid",
            "        elif arr[mid] < target:",
            "            low = mid + 1",
            "        else:",
            "            high = mid - 1",
            "    return -1",
        ], font_size=18, color_map=keyword_colors)
        fit_height(code, 5.0)
        fit_width(code, 6.0)
        code.to_edge(RIGHT, buff=0.5).shift(UP * 1.0)

        code_bg = RoundedRectangle(
            corner_radius=0.15, width=code.width + 0.5, height=code.height + 0.5,
            stroke_color=BRAND_TEAL, stroke_width=2, fill_color=BG_BLACK, fill_opacity=0.9,
        )
        code_bg.move_to(code)
        code_bg.set_z_index(-1)

        def make_dashboard(low_v, high_v, mid_v, arrmid_v):
            txt = f"low = {low_v}  |  high = {high_v}  |  mid = {mid_v}  |  arr[mid] = {arrmid_v}"
            d = Text(txt, font_size=20, color=FOCUS_YELLOW)
            fit_width(d, config.frame_width - 1)
            d.to_edge(DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
            return d

        dashboard = make_dashboard("-", "-", "-", "-")

        self.play(FadeIn(code_bg), Write(code), run_time=1.0)
        self.play(Create(cells), run_time=1.0)
        self.play(Write(dashboard), run_time=0.5)

        def arrow_for(idx, color, y_off):
            a = Triangle(color=color, fill_opacity=1).scale(0.16).rotate(PI)
            a.next_to(cells[idx], UP, buff=0.1 + y_off)
            return a

        low_arrow = arrow_for(0, BRAND_TEAL, 0.0)
        low_lbl = Text("low", font_size=14, color=BRAND_TEAL).next_to(low_arrow, UP, buff=0.05)
        high_arrow = arrow_for(len(arr) - 1, BRAND_CORAL, 0.35)
        high_lbl = Text("high", font_size=14, color=BRAND_CORAL).next_to(high_arrow, UP, buff=0.05)

        code_highlight = SurroundingRectangle(code[1], color=FOCUS_YELLOW, buff=0.06)

        with self.voiceover(text="First, low starts at index zero.") as tracker:
            self.play(FadeIn(low_arrow), FadeIn(low_lbl), Create(code_highlight), run_time=tracker.duration)

        new_hl = SurroundingRectangle(code[2], color=FOCUS_YELLOW, buff=0.06)
        with self.voiceover(text=f"And high starts at the last index, {len(arr) - 1}.") as tracker:
            self.play(FadeIn(high_arrow), FadeIn(high_lbl), run_time=tracker.duration * 0.5)
            self.play(ReplacementTransform(code_highlight, new_hl), run_time=tracker.duration * 0.5)
        code_highlight = new_hl

        low, high = 0, len(arr) - 1
        mid_arrow = None
        mid_lbl = None
        discard_overlays = VGroup()
        result_text = VGroup()

        while low <= high:
            loop_hl = SurroundingRectangle(code[3], color=FOCUS_YELLOW, buff=0.06)
            with self.voiceover(text=f"Loop check: is {low} less than or equal to {high}? Yes, continue.") as tracker:
                self.play(ReplacementTransform(code_highlight, loop_hl), run_time=tracker.duration)
            code_highlight = loop_hl

            mid = (low + high) // 2
            mid_hl = SurroundingRectangle(code[4], color=FOCUS_YELLOW, buff=0.06)
            new_mid_arrow = arrow_for(mid, FOCUS_YELLOW, 0.0)
            new_mid_lbl = Text("mid", font_size=14, color=FOCUS_YELLOW).next_to(new_mid_arrow, UP, buff=0.05)

            with self.voiceover(text=f"Midpoint: low plus high, over two, is index {mid}.") as tracker:
                self.play(ReplacementTransform(code_highlight, mid_hl), run_time=tracker.duration * 0.3)
                if mid_arrow is None:
                    self.play(FadeIn(new_mid_arrow), FadeIn(new_mid_lbl), run_time=tracker.duration * 0.4)
                else:
                    self.play(FadeOut(mid_arrow), FadeOut(mid_lbl), run_time=tracker.duration * 0.2)
                    self.play(FadeIn(new_mid_arrow), FadeIn(new_mid_lbl), run_time=tracker.duration * 0.2)
                self.play(cells[mid][0].animate.set_fill(FOCUS_YELLOW, opacity=0.35), run_time=tracker.duration * 0.3)
            code_highlight = mid_hl
            mid_arrow, mid_lbl = new_mid_arrow, new_mid_lbl

            new_dash = make_dashboard(low, high, mid, arr[mid])
            self.play(ReplacementTransform(dashboard, new_dash), run_time=0.4)
            dashboard = new_dash

            compare_hl = SurroundingRectangle(code[5], color=FOCUS_YELLOW, buff=0.06)
            with self.voiceover(text=f"Compare: is arr of mid, {arr[mid]}, equal to the target, {target}?") as tracker:
                self.play(ReplacementTransform(code_highlight, compare_hl), run_time=tracker.duration)
            code_highlight = compare_hl

            if arr[mid] == target:
                match_hl = SurroundingRectangle(code[6], color=MATCH_GREEN, buff=0.06)
                with self.voiceover(text=f"Match! Index {mid} holds the value {target}. Search complete.") as tracker:
                    self.play(ReplacementTransform(code_highlight, match_hl), run_time=tracker.duration * 0.3)
                    self.play(
                        cells[mid][0].animate.set_fill(MATCH_GREEN, opacity=0.8).scale(1.2),
                        cells[mid][1].animate.scale(1.2),
                        run_time=tracker.duration * 0.5,
                    )
                    result_text = Text(f"Returned index: {mid}", font_size=26, color=MATCH_GREEN)
                    result_text.next_to(cells, DOWN, buff=1.2)
                    self.play(Write(result_text), run_time=tracker.duration * 0.2)
                code_highlight = match_hl
                break

            elif arr[mid] < target:
                discard_box = Rectangle(
                    width=(mid - low + 1) * 1.0, height=1.2,
                    fill_color=DISCARDED_GRAY, fill_opacity=0.7, stroke_width=0,
                )
                discard_box.move_to(VGroup(*cells[low:mid + 1]))
                branch_hl = SurroundingRectangle(code[7], color=FOCUS_YELLOW, buff=0.06)
                with self.voiceover(
                    text=f"{arr[mid]} is less than {target}, so we discard everything at or "
                         f"before index {mid}, and move low forward."
                ) as tracker:
                    self.play(ReplacementTransform(code_highlight, branch_hl), run_time=tracker.duration * 0.3)
                    self.play(FadeIn(discard_box), run_time=tracker.duration * 0.4)
                    discard_overlays.add(discard_box)
                code_highlight = branch_hl

                new_low = mid + 1
                low_hl = SurroundingRectangle(code[8], color=FOCUS_YELLOW, buff=0.06)
                new_low_arrow = arrow_for(new_low, BRAND_TEAL, 0.0)
                with self.voiceover(text=f"Low is now {new_low}.") as tracker:
                    self.play(ReplacementTransform(code_highlight, low_hl), run_time=tracker.duration * 0.4)
                    self.play(ReplacementTransform(low_arrow, new_low_arrow), run_time=tracker.duration * 0.6)
                code_highlight = low_hl
                low_arrow = new_low_arrow
                low_lbl.next_to(low_arrow, UP, buff=0.05)
                low = new_low

            else:
                discard_box = Rectangle(
                    width=(high - mid + 1) * 1.0, height=1.2,
                    fill_color=DISCARDED_GRAY, fill_opacity=0.7, stroke_width=0,
                )
                discard_box.move_to(VGroup(*cells[mid:high + 1]))
                branch_hl = SurroundingRectangle(code[9], color=FOCUS_YELLOW, buff=0.06)
                with self.voiceover(
                    text=f"{arr[mid]} is greater than {target}, so we discard everything at "
                         f"or after index {mid}, and move high backward."
                ) as tracker:
                    self.play(ReplacementTransform(code_highlight, branch_hl), run_time=tracker.duration * 0.3)
                    self.play(FadeIn(discard_box), run_time=tracker.duration * 0.4)
                    discard_overlays.add(discard_box)
                code_highlight = branch_hl

                new_high = mid - 1
                high_hl = SurroundingRectangle(code[10], color=FOCUS_YELLOW, buff=0.06)
                new_high_arrow = arrow_for(new_high, BRAND_CORAL, 0.35)
                with self.voiceover(text=f"High is now {new_high}.") as tracker:
                    self.play(ReplacementTransform(code_highlight, high_hl), run_time=tracker.duration * 0.4)
                    self.play(ReplacementTransform(high_arrow, new_high_arrow), run_time=tracker.duration * 0.6)
                code_highlight = high_hl
                high_arrow = new_high_arrow
                high_lbl.next_to(high_arrow, UP, buff=0.05)
                high = new_high

        self.wait(1.0)
        self.play(
            FadeOut(cells), FadeOut(code), FadeOut(code_bg), FadeOut(dashboard),
            FadeOut(low_arrow), FadeOut(low_lbl), FadeOut(high_arrow), FadeOut(high_lbl),
            FadeOut(mid_arrow), FadeOut(mid_lbl), FadeOut(discard_overlays),
            FadeOut(code_highlight), FadeOut(result_text),
        )

    def section_outro(self):
        with self.voiceover(
            text="Because we divide the search space by two at every step, even "
                 "an array of one billion elements takes no more than thirty "
                 "comparisons to find any target. That's the power of "
                 "logarithmic time complexity. Subscribe to Null to One for more "
                 "crystal-clear computer science breakdowns."
        ) as tracker:
            complexity = Text("O(log N)", font_size=44, color=BRAND_TEAL, weight=BOLD)
            sub_line = Text("1,000,000,000 elements → ≤ 30 comparisons", font_size=24, color=FONT_WHITE)
            sub_line.next_to(complexity, DOWN, buff=0.5)
            cta = Text("Subscribe to Null to One →", font_size=26, color=FOCUS_YELLOW)
            cta.next_to(sub_line, DOWN, buff=0.7)

            self.play(Write(complexity), run_time=tracker.duration * 0.3)
            self.play(Write(sub_line), run_time=tracker.duration * 0.3)
            self.play(FadeIn(cta, shift=UP * 0.2), run_time=tracker.duration * 0.4)

        self.wait(1.5)


# =====================================================================
# SCENE 2: THE STANDALONE THUMBNAIL GENERATOR
# =====================================================================
class BinarySearchThumbnail(Scene):
    def construct(self):
        self.camera.background_color = BG_BLACK

        # Watermark/Logo
        has_logo = os.path.exists(LOGO_PATH)
        if has_logo:
            logo = ImageMobject(LOGO_PATH).set(height=0.8)
            logo.to_corner(UR, buff=0.4)
            self.add(logo)
        else:
            brand_tag = Text("Null to One", font="Consolas", font_size=20, color=BRAND_TEAL, weight=BOLD)
            brand_tag.to_corner(UR, buff=0.4)
            self.add(brand_tag)

        # Typography hooks (Left side)
        title_top = Text("BINARY", font="Arial", font_size=74, color=FONT_WHITE, weight=BOLD)
        title_bot = Text("SEARCH", font="Arial", font_size=74, color=BRAND_TEAL, weight=BOLD)
        title_group = VGroup(title_top, title_bot).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        
        complexity_badge_text = Text("O(log N)", font="Consolas", font_size=42, color=FOCUS_YELLOW, weight=BOLD)
        complexity_badge_bg = RoundedRectangle(
            corner_radius=0.15,
            width=complexity_badge_text.width + 0.6,
            height=complexity_badge_text.height + 0.4,
            stroke_color=FOCUS_YELLOW,
            stroke_width=3,
            fill_color=BG_BLACK,
            fill_opacity=0.9
        )
        complexity_badge = VGroup(complexity_badge_bg, complexity_badge_text)
        scale_text = Text("1 BILLION → 30 STEPS", font="Consolas", font_size=24, color=FONT_MUTED, weight=BOLD)
        
        left_side = VGroup(title_group, complexity_badge, scale_text).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        left_side.to_edge(LEFT, buff=0.8).shift(UP * 0.2)
        self.add(left_side)

        # Stylized Visual (Right side)
        box_size = 1.1
        values = ["12", "16", "23", "38", "45"]
        array_visual = VGroup()
        
        for i, val in enumerate(values):
            box = Square(side_length=box_size, stroke_color=FONT_WHITE, stroke_width=3, fill_color=BG_BLACK, fill_opacity=1)
            label = Text(val, font="Arial", font_size=28, color=FONT_WHITE, weight=BOLD)
            label.move_to(box.get_center())
            cell = VGroup(box, label)
            cell.shift(RIGHT * i * (box_size + 0.2))
            array_visual.add(cell)
            
        array_visual.scale(0.95).to_edge(RIGHT, buff=0.8).shift(DOWN * 0.5)
        
        # Highlight match (index 2 / "23")
        match_cell = array_visual[2]
        match_cell[0].set_stroke(color=MATCH_GREEN, width=6)
        match_cell[0].set_fill(MATCH_GREEN, opacity=0.25)
        match_cell[1].set_color(MATCH_GREEN)
        
        glow = Square(side_length=box_size + 0.3, stroke_color=MATCH_GREEN, stroke_width=2, stroke_opacity=0.5)
        glow.move_to(match_cell.get_center())
        self.add(glow)

        # Crimson overlay on left two discard options
        discard_width = (box_size + 0.2) * 2 - 0.1
        discard_overlay = Rectangle(
            width=discard_width,
            height=box_size + 0.2,
            fill_color=BRAND_CORAL,
            fill_opacity=0.35,
            stroke_color=BRAND_CORAL,
            stroke_width=3
        )
        left_elements_center = VGroup(array_visual[0], array_visual[1]).get_center()
        discard_overlay.move_to(left_elements_center)
        
        x_line_1 = Line(discard_overlay.get_corner(UL), discard_overlay.get_corner(DR), color=BRAND_CORAL, stroke_width=5)
        x_line_2 = Line(discard_overlay.get_corner(DL), discard_overlay.get_corner(UR), color=BRAND_CORAL, stroke_width=5)
        discard_group = VGroup(discard_overlay, x_line_1, x_line_2)
        
        # Yellow target pointer
        mid_arrow = Triangle(color=FOCUS_YELLOW, fill_opacity=1).scale(0.2).rotate(PI)
        mid_arrow.next_to(match_cell, UP, buff=0.2)
        mid_lbl = Text("TARGET", font="Consolas", font_size=18, color=FOCUS_YELLOW, weight=BOLD).next_to(mid_arrow, UP, buff=0.1)
        
        self.add(array_visual, discard_group, mid_arrow, mid_lbl)
